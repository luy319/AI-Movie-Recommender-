# recommender.py

import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity


# 1. LOAD DATA

movies = pd.read_csv("data/movies.csv")
ratings = pd.read_csv("data/ratings.csv")


# 2. PREPARE DATA

df = pd.merge(ratings, movies, on="movieId")
df = df.drop(columns=["timestamp"])

# Keep movies that have at least 10 ratings
movie_counts = df["title"].value_counts()
popular_movies = movie_counts[movie_counts >= 10].index
df_cleaned = df[df["title"].isin(popular_movies)]


# 3. USER-MOVIE MATRIX

user_movie_matrix = df_cleaned.pivot_table(
    index="userId",
    columns="title",
    values="rating"
).fillna(0)

movie_user_matrix = user_movie_matrix.T


# 4. COSINE SIMILARITY

movie_similarity = cosine_similarity(movie_user_matrix)

movie_similarity_df = pd.DataFrame(
    movie_similarity,
    index=user_movie_matrix.columns,
    columns=user_movie_matrix.columns
)


# 5. UPDATE USER PREFERENCE
#
# IMPORTANT: this no longer keeps its own internal dict.
# The caller (Streamlit page) owns the dict — usually
# st.session_state.preference_scores — and passes it in.
# That way each browser session has its own isolated scores,
# and there's only ONE copy of the data (no drift between
# "what the model uses" and "what the UI shows").

def update_preference(preference_scores, movie_title, liked):
    """
    Update the preference score for a movie inside the
    caller-provided preference_scores dict, and return it.

    liked = True  -> score +1
    liked = False -> score -1

    Score is clamped between -3 and +3.
    """

    current_score = preference_scores.get(movie_title, 0)
    current_score += 1 if liked else -1
    preference_scores[movie_title] = max(-3, min(3, current_score))

    return preference_scores


# 6. RECOMMENDATION FUNCTION

def recommendation(
    movie_title,
    n=10,
    preference_scores=None,
    shown_movies=None,
    exploration_rate=0.80
):
    """
    Generates movie recommendations using cosine similarity,
    exploitation/exploration, and user preference feedback.

    preference_scores and shown_movies should be passed in from
    the caller's session state so they're per-user, not global.
    """

    if preference_scores is None:
        preference_scores = {}
    if shown_movies is None:
        shown_movies = set()

    # CHECK MOVIE
    if movie_title not in movie_similarity_df.index:
        return "MOVIE NOT FOUND."

    # CHECK NUMBER OF RECOMMENDATIONS
    # (matches the Streamlit slider's actual range of 2-10)
    if n < 2 or n > 10:
        return (
            "INVALID: Please choose between "
            "2 and 10 recommendations."
        )

    # CONTROL EXPLORATION RATE
    exploration_rate = max(0.10, min(0.90, exploration_rate))

    # GET COSINE SIMILARITY
    similar_scores = movie_similarity_df[movie_title]
    sorted_scores = similar_scores.sort_values(ascending=False)
    sorted_scores = sorted_scores.drop(movie_title)

    # REMOVE MOVIES ALREADY SHOWN
    available_movies = sorted_scores[
        ~sorted_scores.index.isin(shown_movies)
    ]

    # If there aren't enough unseen movies, allow repeats again.
    if len(available_movies) < n:
        available_movies = sorted_scores

    # EXPLOITATION / EXPLORATION SPLIT
    n_explore = max(1, int(n * exploration_rate))
    n_exploit = n - n_explore

    exploitation = (
        available_movies.head(n_exploit).to_frame(name="similarity")
    )
    exploitation["strategy"] = "Exploitation"

    # BACKFILL EXPLOITATION IF THE POOL CAME UP SHORT
    #
    # As shown_movies grows over a session, available_movies can
    # shrink below n_exploit even though exploration still pulls
    # its full share separately. Without this, exploitation
    # silently loses items while exploration doesn't, and the
    # ratio drifts toward "more exploration than exploitation."
    # Top up from the FULL similarity ranking (ignoring the
    # shown-movies filter) so exploitation always gets its share.
    if len(exploitation) < n_exploit:

        backfill_needed = n_exploit - len(exploitation)

        backfill_candidates = sorted_scores[
            ~sorted_scores.index.isin(exploitation.index)
        ].head(backfill_needed)

        backfill_df = backfill_candidates.to_frame(name="similarity")
        backfill_df["strategy"] = "Exploitation"

        exploitation = pd.concat([exploitation, backfill_df])

    exploration_pool = available_movies.iloc[
        n_exploit:min(len(available_movies), n_exploit + 50)
    ]

    if len(exploration_pool) > 0:
        number_to_sample = min(n_explore, len(exploration_pool))
        exploration = exploration_pool.sample(
            n=number_to_sample, replace=False
        )
    else:
        exploration = pd.Series(dtype=float)

    exploration = exploration.to_frame(name="similarity")
    exploration["strategy"] = "Exploration"

    # COMBINE (drop any accidental duplicate titles, keep first)
    recommendations = pd.concat([exploitation, exploration])
    recommendations = recommendations[
        ~recommendations.index.duplicated(keep="first")
    ]

    # APPLY USER PREFERENCE
    recommendations["preference_score"] = recommendations.index.map(
        lambda movie: preference_scores.get(movie, 0)
    )

    recommendations["final_score"] = (
        recommendations["similarity"]
        + recommendations["preference_score"] * 0.05
    )

    recommendations = recommendations.sort_values(
        by="final_score", ascending=False
    )

    # RECORD SHOWN MOVIES (mutates the caller's set in place)
    for movie in recommendations.index:
        shown_movies.add(movie)

    return recommendations.head(n)