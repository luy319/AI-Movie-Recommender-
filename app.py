import streamlit as st
from model.posters import fetch_poster
from model.recommender import recommendation
# Page settings

st.set_page_config(
    page_title="AI Movie Recommender",
    page_icon="M",
    layout="wide"
)
# Custom Styling
st.markdown(
    """
    <style>

    /* Page background */
    .stApp {
        background-color: #F5FFF8;
    }


    /* Main title */
    .title {
        text-align: center;
        color: #0B6E4F;
        font-size: 55px;
        font-weight: 800;
    }


    /* Subtitle */
    .subtitle {
        text-align: center;
        color: #2E8B57;
        font-size: 25px;
        font-weight: 500;
    }


    /* Description box */
    .description {
        background-color: #E8F5E9;
        padding: 25px;
        border-radius: 15px;
        border-left: 8px solid #2E8B57;
        color: #1B4332;
        font-size: 18px;
        line-height: 1.6;
    }


    /* Button */
    div.stButton > button {
        background-color: #2E8B57;
        color: white;
        border-radius: 12px;
        padding: 12px 35px;
        font-size: 18px;
        font-weight: bold;
        border: none;
    }


    div.stButton > button:hover {
        background-color: #1B5E20;
        color: white;
    }


    /* Small M decorations */

    .m {
        position: fixed;
        color: #2E8B57;
        font-weight: bold;
        opacity: 0.25;
        z-index: 0;
    }


    .m1 {
        top: 40px;
        left: 40px;
        font-size: 35px;
    }


    .m2 {
        top: 90px;
        left: 120px;
        font-size: 18px;
    }


    .m3 {
        top: 50px;
        right: 50px;
        font-size: 30px;
    }


    .m4 {
        top: 120px;
        right: 130px;
        font-size: 20px;
    }


    .m5 {
        bottom: 50px;
        left: 50px;
        font-size: 25px;
    }


    .m6 {
        bottom: 100px;
        left: 130px;
        font-size: 16px;
    }


    .m7 {
        bottom: 60px;
        right: 60px;
        font-size: 35px;
    }


    .m8 {
        bottom: 120px;
        right: 140px;
        font-size: 18px;
    }

    </style>
    """,
    unsafe_allow_html=True
)
# Decorative M letters

st.markdown(
    """
    <div class="m m1">M</div>
    <div class="m m2">M</div>

    <div class="m m3">M</div>
    <div class="m m4">M</div>

    <div class="m m5">M</div>
    <div class="m m6">M</div>

    <div class="m m7">M</div>
    <div class="m m8">M</div>
    """,
    unsafe_allow_html=True
)
# Function to Display Movie Rows

def show_movie_row(title, movies):

    st.subheader(title)

    cols = st.columns(len(movies))

    for col, movie in zip(cols, movies):

        with col:

            poster = fetch_poster(movie)

            if poster:
                st.image(poster, use_container_width=True)

            st.caption(movie)

    st.write("")


# Main Content

st.markdown(
    """
    <div class="title">
    AI Movie Recommender
    </div>
    """,
    unsafe_allow_html=True
)


st.markdown(
    """
    <div class="subtitle">
    Your Personal AI Movie Guide
    </div>
    """,
    unsafe_allow_html=True
)


st.write("")

# Description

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
        "Spider-Man:Brand New Day"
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
        "A Family Affair",
        "Shrek",
        "Ted"
    ]
)

st.divider()

# Get Started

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