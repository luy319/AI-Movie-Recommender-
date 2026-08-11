
import streamlit as st
import pandas as pd

from model.recommender import recommendation
from model.recommender import update_preference
from model.posters import fetch_poster


# ============================================================
# PAGE SETTINGS
# ============================================================

st.set_page_config(
    page_title="Movie Recommendations",
    page_icon="M",
    layout="wide"
)


# ============================================================
# SESSION STATE
# ============================================================

# Store recommendations so they remain visible
# when the page reruns after a button click.

if "recommendations" not in st.session_state:
    st.session_state.recommendations = None

if "selected_movie" not in st.session_state:
    st.session_state.selected_movie = None

if "preference_scores" not in st.session_state:
    st.session_state.preference_scores = {}

if "shown_movies" not in st.session_state:
    st.session_state.shown_movies = set()


# ============================================================
# LOAD DATA
# ============================================================

movies_df = pd.read_csv("data/movies.csv")
ratings_df = pd.read_csv("data/ratings.csv")


# ============================================================
# CUSTOM STYLING
# ============================================================

st.markdown(
    """
    <style>

    .stApp {
        background-color: #F5FFF8;
    }

    h1 {
        color: #0B6E4F;
    }

    h2 {
        color: #2E8B57;
    }

    .movie-card {
        background-color: #E8F5E9;
        padding: 15px;
        border-radius: 12px;
        border-left: 6px solid #2E8B57;
        margin-bottom: 10px;
        font-size: 18px;
        color: #1B4332;
        font-weight: bold;
    }

    div.stButton > button {
        background-color: #2E8B57;
        color: white;
        border-radius: 10px;
        padding: 10px 25px;
        font-weight: bold;
        border: none;
    }

    div.stButton > button:hover {
        background-color: #1B5E20;
        color: white;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# TITLE
# ============================================================

st.title("Movie Recommendations")

st.subheader("Choose your favourite genre")

st.divider()


# ============================================================
# CALCULATE AVERAGE MOVIE RATINGS
# ============================================================

average_ratings = (
    ratings_df
    .groupby("movieId")["rating"]
    .mean()
    .reset_index()
)


# ============================================================
# CALCULATE NUMBER OF RATINGS
# ============================================================

rating_counts = (
    ratings_df
    .groupby("movieId")
    .size()
    .reset_index(name="rating_count")
)


# ============================================================
# MERGE RATINGS WITH MOVIE DATA
# ============================================================

movies_df = movies_df.merge(
    average_ratings,
    on="movieId",
    how="left"
)

movies_df = movies_df.merge(
    rating_counts,
    on="movieId",
    how="left"
)


# ============================================================
# GENRE SELECTION
# ============================================================

genres = sorted(
    {
        genre
        for genre_list in movies_df["genres"]
        for genre in genre_list.split("|")
    }
)


selected_genre = st.selectbox(
    "Select a Genre",
    genres
)


# ============================================================
# FILTER MOVIES BY GENRE
# ============================================================

# IMPORTANT:
# The recommendation model only uses movies
# that have at least 10 ratings.
#
# Therefore, we also filter this page to show
# only movies with at least 10 ratings.

genre_movies = movies_df[
    (
        movies_df["genres"].str.contains(
            selected_genre,
            regex=False
        )
    )
    &
    (
        movies_df["rating_count"] >= 10
    )
]


# ============================================================
# SELECT TOP 5 MOVIES
# ============================================================

top_movies = (
    genre_movies
    .sort_values(
        by="rating",
        ascending=False
    )
    .head(5)
)


st.divider()


# ============================================================
# DISPLAY TOP MOVIES
# ============================================================

st.subheader(
    "Top Rated Movies in this Genre"
)


cols = st.columns(5)

movie_titles = []


for col, (_, row) in zip(
    cols,
    top_movies.iterrows()
):

    movie = row["title"]

    movie_titles.append(movie)

    with col:

        poster = fetch_poster(movie)

        if poster:

            st.image(
                poster,
                use_container_width=True
            )

        st.caption(movie)


# ============================================================
# CHECK IF MOVIES ARE AVAILABLE
# ============================================================

if len(movie_titles) == 0:

    st.warning(
        "There are not enough movies with at least "
        "10 ratings in this genre."
    )

    st.stop()


st.divider()


# ============================================================
# MOVIE SELECTION
# ============================================================

selected_movie = st.selectbox(
    "Choose one of the movies above",
    movie_titles
)


# ============================================================
# NUMBER OF RECOMMENDATIONS
# ============================================================

number_of_movies = st.slider(
    "Number of Recommendations",
    min_value=5,
    max_value=20,
    value=10
)


# ============================================================
# GENERATE RECOMMENDATIONS
# ============================================================

if st.button("Get Recommendations"):

    st.session_state.selected_movie = selected_movie

    st.session_state.recommendations = recommendation(
        selected_movie,
        number_of_movies
    )

    st.rerun()


# ============================================================
# DISPLAY RECOMMENDATIONS
# ============================================================

if st.session_state.recommendations is not None:

    recommendations = (
        st.session_state.recommendations
    )


    # ========================================================
    # CHECK FOR ERROR
    # ========================================================

    if isinstance(recommendations, str):

        st.error(recommendations)


    else:

        st.divider()

        st.subheader(
            "Recommended Movies"
        )

        st.write(
            "Rate the movies to help improve "
            "your future recommendations."
        )


        # ====================================================
        # DISPLAY EACH RECOMMENDED MOVIE
        # ====================================================

        for movie, row in recommendations.iterrows():

            cols = st.columns([2, 1, 1])


            # ------------------------------------------------
            # POSTER
            # ------------------------------------------------

            with cols[0]:

                poster = fetch_poster(movie)

                if poster:

                    st.image(
                        poster,
                        width=180
                    )


            # ------------------------------------------------
            # MOVIE INFORMATION
            # ------------------------------------------------

            with cols[1]:

                st.markdown(
                    f"**{movie}**"
                )

                st.caption(
                    f"Strategy: {row['strategy']}"
                )

                st.caption(
                    f"Similarity: "
                    f"{row['similarity']:.3f}"
                )


            # ------------------------------------------------
            # FEEDBACK
            # ------------------------------------------------

            with cols[2]:

                st.write("Your feedback")


                like_button = st.button(
                    "Like",
                    key=f"like_{movie}"
                )


                dislike_button = st.button(
                    "Dislike",
                    key=f"dislike_{movie}"
                )


                # --------------------------------------------
                # LIKE
                # --------------------------------------------

                if like_button:

                    update_preference(
                        movie,
                        True
                    )

                    st.session_state.preference_scores[
                        movie
                    ] = (
                        st.session_state.preference_scores.get(
                            movie,
                            0
                        ) + 1
                    )

                    st.success(
                        "Preference recorded."
                    )


                # --------------------------------------------
                # DISLIKE
                # --------------------------------------------

                if dislike_button:

                    update_preference(
                        movie,
                        False
                    )

                    st.session_state.preference_scores[
                        movie
                    ] = (
                        st.session_state.preference_scores.get(
                            movie,
                            0
                        ) - 1
                    )

                    st.warning(
                        "Preference recorded."
                    )


            st.divider()


        # ====================================================
        # UPDATE RECOMMENDATIONS
        # ====================================================

        st.subheader(
            "Ready for a new set?"
        )


        if st.button(
            "Update Recommendations"
        ):

            new_recommendations = recommendation(
                st.session_state.selected_movie,
                number_of_movies
            )

            st.session_state.recommendations = (
                new_recommendations
            )

            st.rerun()


# ============================================================
# RESET SESSION
# ============================================================

st.divider()


if st.button("Start New Session"):

    st.session_state.recommendations = None
    st.session_state.selected_movie = None
    st.session_state.preference_scores = {}
    st.session_state.shown_movies = set()

    st.success(
        "New customer session started."
    )

    st.rerun()

