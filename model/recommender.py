# recommender.py

import random
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity



# 1. LOAD DATA


movies = pd.read_csv("data/movies.csv")
ratings = pd.read_csv("data/ratings.csv")



# 2. PREPARE DATA


# Merge ratings with movie information
df = pd.merge(
    ratings,
    movies,
    on="movieId"
)

# Remove timestamp because it is not needed
df = df.drop(columns=["timestamp"])


# Keep movies that have at least 10 ratings
movie_counts = df["title"].value_counts()

popular_movies = movie_counts[
    movie_counts >= 10
].index

df_cleaned = df[
    df["title"].isin(popular_movies)
]

# 3. CREATE USER-MOVIE MATRIX


user_movie_matrix = df_cleaned.pivot_table(
    index="userId",
    columns="title",
    values="rating"
).fillna(0)


# Transpose so that movies become rows
movie_user_matrix = user_movie_matrix.T


# 4. CALCULATE COSINE SIMILARITY


movie_similarity = cosine_similarity(
    movie_user_matrix
)

movie_similarity_df = pd.DataFrame(
    movie_similarity,
    index=user_movie_matrix.columns,
    columns=user_movie_matrix.columns
)


# 5. USER PREFERENCES



preference_scores = {}


# 6. MOVIES ALREADY SHOWN


# Keeps track of movies already shown to the current user.
#
# This prevents the system from repeatedly showing:
#
# Action -> John Wick
# Action -> John Wick
# Action -> John Wick
#


shown_movies = set()



# 7. UPDATE USER PREFERENCE


def update_preference(movie_title, liked):
    """
    Update the user's preference for a movie.

    liked = True:
        User liked the movie.

    liked = False:
        User disliked the movie.

    Preference scores are limited between -3 and +3.
    """

    current_score = preference_scores.get(
        movie_title,
        0
    )

    if liked:
        current_score += 1
    else:
        current_score -= 1

    preference_scores[movie_title] = max(
        -3,
        min(3, current_score)
    )



# 8. RESET USER SESSION


def reset_preferences():
    """
    Reset the current user's preferences and
    previously shown movies.

    Useful when a completely new customer starts.
    """

    global preference_scores
    global shown_movies

    preference_scores = {}
    shown_movies = set()



# 9. RECOMMENDATION FUNCTION


def recommendation(
    movie_title,
    n=10,
    exploration_rate=0.20
):
    """
    Generates movie recommendations using:

    - Cosine similarity
    - Exploitation
    - Exploration
    - User preference feedback
    - Previously shown movie filtering

    Default:

        80% exploitation
        20% exploration

    The exploration rate is controlled between
    10% and 40%.

    This prevents the system from eventually becoming
    100% exploration.
    """

   
    # CHECK MOVIE
   

    if movie_title not in movie_similarity_df.index:

        return "MOVIE NOT FOUND."


  
    # CHECK NUMBER OF RECOMMENDATIONS
   

    if n < 5 or n > 20:

        return (
            "INVALID: Please choose between "
            "5 and 20 recommendations."
        )


 
    # CONTROL EXPLORATION RATE
   

    # Never allow exploration to become too small
    # or too large.

    exploration_rate = max(
        0.10,
        min(0.40, exploration_rate)
    )


  
    # GET COSINE SIMILARITY
  
    similar_scores = movie_similarity_df[
        movie_title
    ]

    sorted_scores = similar_scores.sort_values(
        ascending=False
    )


    # Remove the movie the user selected

    sorted_scores = sorted_scores.drop(
        movie_title
    )


   
    # REMOVE MOVIES ALREADY SHOWN
   

    available_movies = sorted_scores[
        ~sorted_scores.index.isin(shown_movies)
    ]


    # If there aren't enough unseen movies,
    # allow previously shown movies again.

    if len(available_movies) < n:

        available_movies = sorted_scores


  
    # CALCULATE EXPLOITATION / EXPLORATION
    

    n_explore = max(
        1,
        int(n * exploration_rate)
    )

    n_exploit = n - n_explore


  
    # EXPLOITATION
   

    # Choose movies with the highest similarity.

    exploitation = (
        available_movies
        .head(n_exploit)
        .to_frame(name="similarity")
    )

    exploitation["strategy"] = "Exploitation"


   
    # EXPLORATION
   

    # Instead of choosing completely random movies,
    # choose from a lower-ranked but still relevant pool.

    exploration_pool = available_movies.iloc[
        n_exploit:min(
            len(available_movies),
            n_exploit + 50
        )
    ]


    if len(exploration_pool) > 0:

        number_to_sample = min(
            n_explore,
            len(exploration_pool)
        )

        exploration = exploration_pool.sample(
            n=number_to_sample,
            replace=False
        )

    else:

        exploration = pd.Series(
            dtype=float
        )


    exploration = exploration.to_frame(
        name="similarity"
    )

    exploration["strategy"] = "Exploration"


    # COMBINE
  

    recommendations = pd.concat(
        [
            exploitation,
            exploration
        ]
    )


    # APPLY USER PREFERENCE
   

    recommendations["preference_score"] = (
        recommendations.index.map(
            lambda movie:
            preference_scores.get(movie, 0)
        )
    )


    
    # FINAL SCORE
   

    recommendations["final_score"] = (
        recommendations["similarity"]
        +
        recommendations["preference_score"] * 0.05
    )

    # SORT
   

    recommendations = recommendations.sort_values(
        by="final_score",
        ascending=False
    )


   
    # RECORD SHOWN MOVIES
  

    for movie in recommendations.index:

        shown_movies.add(movie)


    # RETURN
   

    return recommendations.head(n)