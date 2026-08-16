# theme.py
#
# Shared styling so every page (app.py, Recomendations.py, etc.)
# gets the same green theme and floating "M" decorations.
# Call apply_theme() once near the top of each page.

import streamlit as st


def apply_theme():

    st.markdown(
        """
        <style>

        .stApp {
            background-color: #F5FFF8;
        }

        .title {
            text-align: center;
            color: #0B6E4F;
            font-size: 55px;
            font-weight: 800;
        }

        .subtitle {
            text-align: center;
            color: #2E8B57;
            font-size: 25px;
            font-weight: 500;
        }

        .description {
            background-color: #E8F5E9;
            padding: 25px;
            border-radius: 15px;
            border-left: 8px solid #2E8B57;
            color: #1B4332;
            font-size: 18px;
            line-height: 1.6;
        }

        h1 { color: #0B6E4F; }
        h2 { color: #2E8B57; }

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

        .m {
            position: fixed;
            color: #2E8B57;
            font-weight: bold;
            opacity: 0.25;
            z-index: 0;
            pointer-events: none;
        }

        .m1 { top: 40px; left: 40px; font-size: 35px; }
        .m2 { top: 90px; left: 120px; font-size: 18px; }
        .m3 { top: 50px; right: 50px; font-size: 30px; }
        .m4 { top: 120px; right: 130px; font-size: 20px; }
        .m5 { bottom: 50px; left: 50px; font-size: 25px; }
        .m6 { bottom: 100px; left: 130px; font-size: 16px; }
        .m7 { bottom: 60px; right: 60px; font-size: 35px; }
        .m8 { bottom: 120px; right: 140px; font-size: 18px; }

        </style>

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