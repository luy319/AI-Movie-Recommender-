# train_model.py
#
# BACKEND ONLY. This is not imported by the Streamlit app.
# Run it directly from the terminal to see training info,
# or let evaluation.py import from it to measure accuracy.
#
#   python -m model.train_model

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics.pairwise import cosine_similarity


# LOAD + CLEAN DATA

movies = pd.read_csv("data/movies.csv")
ratings = pd.read_csv("data/ratings.csv")

df = pd.merge(ratings, movies, on="movieId")
df = df.drop(columns=["timestamp"])

movie_counts = df["title"].value_counts()
popular_movies = movie_counts[movie_counts >= 10].index
df_cleaned = df[df["title"].isin(popular_movies)]


# TRAIN / TEST SPLIT
#
# We hide 20% of the ratings so we can test whether the
# recommendation system can make useful recommendations
# using information it was not given.

train_data, test_data = train_test_split(
    df_cleaned, test_size=0.20, random_state=42
)


# BUILD TRAINING USER-MOVIE MATRIX

train_user_movie_matrix = train_data.pivot_table(
    index="userId",
    columns="title",
    values="rating"
).fillna(0)

train_movie_user_matrix = train_user_movie_matrix.T


# COSINE SIMILARITY (TRAINING DATA ONLY)

train_movie_similarity = cosine_similarity(train_movie_user_matrix)

train_similarity_df = pd.DataFrame(
    train_movie_similarity,
    index=train_user_movie_matrix.columns,
    columns=train_user_movie_matrix.columns
)


# MEAN-CENTERED VERSION (ALTERNATIVE MODEL)
#
# Problem with the matrix above: unrated movies are filled with
# 0, which cosine similarity reads as "this user rated it 0 /
# hated it" instead of "this user has no opinion." That distorts
# similarity scores.
#
# Fix: subtract each user's own average rating before pivoting,
# so an unrated movie becomes "about what this user usually
# gives" (close to 0 after centering) instead of "the worst
# possible rating."

train_data_centered = train_data.copy()

user_mean_rating = train_data_centered.groupby("userId")["rating"].transform(
    "mean"
)

train_data_centered["rating"] = (
    train_data_centered["rating"] - user_mean_rating
)

train_user_movie_matrix_centered = train_data_centered.pivot_table(
    index="userId",
    columns="title",
    values="rating"
).fillna(0)

train_movie_user_matrix_centered = train_user_movie_matrix_centered.T

train_movie_similarity_centered = cosine_similarity(
    train_movie_user_matrix_centered
)

train_similarity_df_centered = pd.DataFrame(
    train_movie_similarity_centered,
    index=train_user_movie_matrix_centered.columns,
    columns=train_user_movie_matrix_centered.columns
)


def main():
    print("TRAIN / TEST SPLIT")
    print(f"Training ratings: {len(train_data)}")
    print(f"Testing ratings: {len(test_data)}")
    print(f"Movies in similarity matrix: {len(train_similarity_df)}")
    print(
        f"Movies in centered similarity matrix: "
        f"{len(train_similarity_df_centered)}"
    )


if __name__ == "__main__":
    main()