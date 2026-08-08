import streamlit as st
import pandas as pd

from model.recommender import recommendation
from model.posters import fetch_poster
#laoding dataset
movies_df = pd.read_csv("data/movies.csv")
ratings_df = pd.read_csv("data/ratings.csv")

# Page settings
st.set_page_config(
    page_title="Movie Recommendations",
    page_icon="M",
    layout="wide"
)


# Custom styling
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
    }

    div.stButton > button:hover {
        background-color: #1B5E20;
        color: white;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# Title
st.title("Movie Recommendations")
st.subheader("Choose your favourite genre")

st.divider()


# calculating avarage rating for every movie
average_ratings = (
    ratings_df.groupby("movieId")["rating"]
    .mean()
    .reset_index()
)

movies_df = movies_df.merge(
    average_ratings,
    on="movieId",
    how="left"
)


st.divider()


# Movie genre selection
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

#selected genre movie filter
genre_movies = movies_df[
    movies_df["genres"].str.contains(selected_genre)
]

#taking top 5 of the highest rated movies
top_movies = genre_movies.sort_values(
    by="rating",
    ascending=False
).head(5)


st.divider()


# Recommendation settings

# Show Top 5 Movies
st.subheader("Top Rated Movies in this Genre")

cols = st.columns(5)

movie_titles = []

for col, (_, row) in zip(cols, top_movies.iterrows()):

    movie = row["title"]
    movie_titles.append(movie)

    with col:

        poster = fetch_poster(movie)

        if poster:
            st.image(poster, use_container_width=True)

        st.caption(movie)

st.divider()
# Select Movie

selected_movie = st.selectbox(
    "Choose one of the movies above",
    movie_titles
)


number_of_movies = st.slider(
    "Number of Recommendations",
    1,
    5,
    5
)
# Recommendation Button


if st.button("Get Recommendations"):

    st.success("Generating recommendations...")

    # Call the AI model
    recommendations = recommendation(selected_movie, number_of_movies)

    # Check if the movie exists in the AI model
    if isinstance(recommendations, str):
        st.error(recommendations)

    else:

        st.subheader("Recommended Movies")

        cols = st.columns(number_of_movies)

        # recommendations is a Pandas Series
        # movie = movie title
        # score = similarity score

        for col, (movie, score) in zip(cols, recommendations.items()):

            with col:

                poster = fetch_poster(movie)

                if poster:
                    st.image(poster, use_container_width=True)

                st.markdown(f"**{movie}**")
                st.caption("Recommended for you")