import streamlit as st

from model.posters import fetch_poster
from model.recommender import recommendation
from model.theme import apply_theme

# Page settings
st.set_page_config(
    page_title="AI Movie Recommender",
    page_icon="M",
    layout="wide"
)

apply_theme()


# Function to Display Movie Rows

def show_movie_row(title, movies):

    st.subheader(title)

    cols = st.columns(len(movies))

    for col, movie in zip(cols, movies):

        with col:

            poster = fetch_poster(movie)
            st.image(poster, use_container_width=True)
            st.caption(movie)

    st.write("")


# Main Content

st.markdown(
    """<div class="title">AI Movie Recommender</div>""",
    unsafe_allow_html=True
)

st.markdown(
    """<div class="subtitle">Your Personal AI Movie Guide</div>""",
    unsafe_allow_html=True
)

st.write("")

st.markdown(
    """
    <div class="description">
    Discover movies you'll love.

    With thousands of movies available across different streaming
    platforms, finding the perfect movie can become overwhelming.
    Our AI-powered recommendation system analyzes your preferences
    and suggests movies tailored to your interests.

    Spend less time scrolling and more time watching.
    </div>
    """,
    unsafe_allow_html=True
)

st.write("")
st.divider()

# Featured Movies
show_movie_row(
    "Trending Movies",
    [
        "Inception",
        "Obsession",
        "Avatar",
        "The Dark Knight",
        "Spider-Man: No Way Home"
    ]
)

show_movie_row(
    "Popular Action",
    [
        "John Wick",
        "Mad Max: Fury Road",
        "Gladiator",
        "Mission: Impossible - Fallout",
        "Avengers: Endgame"
    ]
)

show_movie_row(
    "Comedy",
    [
        "Home Alone",
        "The Hangover",
        "Shrek",
        "Ted",
        "Superbad"
    ]
)

st.divider()

st.header("Get Started")

st.write(
    """
    Ready to discover your next favourite movie?

    Click the button below to receive personalized
    recommendations powered by AI.
    """
)

if st.button("Get Started"):
    st.switch_page("pages/Recomendations.py")