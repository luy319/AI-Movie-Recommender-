from concurrent.futures import ThreadPoolExecutor

import streamlit as st
import pandas as pd

from model.recommender import recommendation, update_preference
from model.posters import fetch_poster
from model.theme import apply_theme


def fetch_posters_parallel(titles):
    """
    Fetches posters for several movies at once instead of one
    at a time. Since fetch_poster() is just waiting on network
    I/O, running these concurrently turns "sum of every request's
    wait time" into roughly "the slowest single request's wait
    time" - the biggest single speed win for this page.
    """

    with ThreadPoolExecutor(max_workers=8) as executor:
        results = list(executor.map(fetch_poster, titles))

    return dict(zip(titles, results))


# PAGE SETTINGS

st.set_page_config(
    page_title="Movie Recommendations",
    page_icon="M",
    layout="wide"
)

apply_theme()


# SESSION STATE
#
# preference_scores and shown_movies live ONLY here, in
# st.session_state. They're passed into recommendation() and
# update_preference() as arguments each time, so every browser
# session has its own isolated data - no more Customer B
# inheriting Customer A's likes.

if "recommendations" not in st.session_state:
    st.session_state.recommendations = None

if "selected_movie" not in st.session_state:
    st.session_state.selected_movie = None

if "preference_scores" not in st.session_state:
    st.session_state.preference_scores = {}

if "shown_movies" not in st.session_state:
    st.session_state.shown_movies = set()


# LOAD DATA
#
# Cached so this only reads from disk once per session instead
# of on every single button click (Streamlit reruns the whole
# script on every interaction).

@st.cache_data
def load_data():
    movies = pd.read_csv("data/movies.csv")
    ratings = pd.read_csv("data/ratings.csv")
    return movies, ratings


movies_df, ratings_df = load_data()


# TITLE

st.title("Movie Recommendations")
st.subheader("Choose your favourite genre")
st.divider()


# AVERAGE RATINGS + COUNTS

average_ratings = (
    ratings_df.groupby("movieId")["rating"].mean().reset_index()
)

rating_counts = (
    ratings_df.groupby("movieId").size().reset_index(name="rating_count")
)

movies_df = movies_df.merge(average_ratings, on="movieId", how="left")
movies_df = movies_df.merge(rating_counts, on="movieId", how="left")


# GENRE SELECTION

genres = sorted(
    {
        genre
        for genre_list in movies_df["genres"]
        for genre in genre_list.split("|")
    }
)

selected_genre = st.selectbox("Select a Genre", genres)


# FILTER BY GENRE + MINIMUM RATINGS

genre_movies = movies_df[
    (movies_df["genres"].str.contains(selected_genre, regex=False))
    & (movies_df["rating_count"] >= 10)
]

top_movies = (
    genre_movies.sort_values(by="rating", ascending=False).head(5)
)

st.divider()
st.subheader("Top Rated Movies in this Genre")

cols = st.columns(5)
movie_titles = top_movies["title"].tolist()
poster_lookup = fetch_posters_parallel(movie_titles)

FALLBACK_POSTER = "https://placehold.co/300x445?text=No+Poster"

for col, movie in zip(cols, movie_titles):

    with col:
        st.image(
            poster_lookup.get(movie) or FALLBACK_POSTER,
            use_container_width=True
        )
        st.caption(movie)

if len(movie_titles) == 0:
    st.warning(
        "There are not enough movies with at least "
        "10 ratings in this genre."
    )
    st.stop()

st.divider()

selected_movie = st.selectbox(
    "Choose one of the movies above", movie_titles
)

number_of_movies = st.slider(
    "Number of Recommendations", min_value=2, max_value=10, value=5
)


# GENERATE RECOMMENDATIONS

if st.button("Get Recommendations"):

    st.session_state.selected_movie = selected_movie

    st.session_state.recommendations = recommendation(
        selected_movie,
        number_of_movies,
        preference_scores=st.session_state.preference_scores,
        shown_movies=st.session_state.shown_movies,
    )

    st.rerun()


# DISPLAY RECOMMENDATIONS

if st.session_state.recommendations is not None:

    recommendations = st.session_state.recommendations

    if isinstance(recommendations, str):

        st.error(recommendations)

    else:

        st.divider()
        st.subheader("Recommended Movies")
        st.write("Rate the movies to help improve your future recommendations.")

        rec_poster_lookup = fetch_posters_parallel(
            recommendations.index.tolist()
        )

        for movie, row in recommendations.iterrows():

            cols = st.columns([2, 1, 1])

            with cols[0]:
                st.image(
                    rec_poster_lookup.get(movie) or FALLBACK_POSTER,
                    width=180
                )

            with cols[1]:
                st.markdown(f"**{movie}**")
                st.caption(f"Strategy: {row['strategy']}")
                st.caption(f"Similarity: {row['similarity']:.3f}")

            with cols[2]:

                st.write("Your feedback")

                like_button = st.button("Like", key=f"like_{movie}")
                dislike_button = st.button("Dislike", key=f"dislike_{movie}")

                if like_button:
                    update_preference(
                        st.session_state.preference_scores, movie, True
                    )
                    st.rerun()

                if dislike_button:
                    update_preference(
                        st.session_state.preference_scores, movie, False
                    )
                    st.rerun()

            st.divider()

        st.subheader("Ready for a new set?")

        if st.button("Update Recommendations"):

            new_recommendations = recommendation(
                st.session_state.selected_movie,
                number_of_movies,
                preference_scores=st.session_state.preference_scores,
                shown_movies=st.session_state.shown_movies,
            )

            st.session_state.recommendations = new_recommendations
            st.rerun()


# RESET SESSION

st.divider()

if st.button("Start New Session"):

    st.session_state.recommendations = None
    st.session_state.selected_movie = None
    st.session_state.preference_scores = {}
    st.session_state.shown_movies = set()

    st.success("New customer session started.")
    st.rerun()