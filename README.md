AI Movie Recommender
A movie recommendation system built with Streamlit and item-based collaborative filtering. Users pick a genre and a movie they like, and the system recommends similar movies using cosine similarity, then refines future recommendations based on live like/dislike feedback.
Overview
The project has two main parts:
Backend (model/) - trains a movie-similarity model from user rating data, generates recommendations using a mix of exploitation (confident picks) and exploration (less certain but relevant picks), and evaluates model accuracy against a random baseline.
Frontend (app.py, pages/) - a Streamlit interface where users browse movies, get recommendations, and give feedback (like/dislike) that adjusts future suggestions within their session.
Project Structure
Movie-recommender/
├── app.py                      # Home page
├── pages/
│   └── Recomendations.py       # Recommendation interface
├── model/
│   ├── recommender.py          # Cosine similarity + exploration/exploitation
│   ├── posters.py              # Fetches movie posters from TMDb
│   ├── theme.py                # Shared UI styling
│   ├── train_model.py          # Backend: builds & evaluates the similarity model
│   └── evaluation.py           # Backend: measures Precision@10 vs. random baseline
├── data/
│   ├── movies.csv
│   └── ratings.csv
├── .streamlit/
│   └── secrets.toml            # TMDb API key 
└── requirements.txt

Setup / Installation
1. Clone the repository
git clone https://github.com/luy319/AI-Movie-Recommender-.git
cd AI-Movie-Recommender-

2. Create and activate a virtual environment
python -m venv venv

3. Install dependencies
pip install -r requirements.txt

4. Add your TMDb API key
Create .streamlit/secrets.toml in the project root:
TMDB_API_KEY = "your_tmdb_api_key_here"
Get a free API key at themoviedb.org. This file is excluded from git via .gitignore

How to Run
Run the Streamlit app:
streamlit run app.py

Usage Example
Open the app and click Get Started on the home page.
Select a genre (e.g. Action) from the dropdown.
Choose one of the top-rated movies shown for that genre (e.g. Gladiator).
Set how many recommendations you'd like (2-10) and click Get Recommendations.
Browse the recommended movies. Click Like or Dislike on any of them - this updates your session's preferences.
Click Update Recommendations to get a new set that reflects your feedback.
Click Start New Session at any point to reset and start fresh.
Evaluation
Model accuracy is measured with Precision@10 on a held-out test split, compared against a random-recommendation baseline to check the model is adding real signal beyond chance. See model/evaluation.py for details.

