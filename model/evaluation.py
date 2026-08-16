# evaluation.py
#
# BACKEND ONLY. Not used by the Streamlit app - this is for
# your report/presentation. Run it directly from the terminal:
#
#   python -m model.evaluation

import random

from model.train_model import (
    train_data,
    test_data,
    train_similarity_df,
    train_similarity_df_centered,
)


def precision_at_k(train_similarity_df, train_data, test_data, k=10):
    """
    Measures how many of the top K recommendations correspond
    to movies the user actually liked in the hidden test data.

    A rating of 4 or 5 is considered relevant.
    """

    total_precision = 0
    number_of_users = 0

    for user_id in test_data["userId"].unique():

        user_test_ratings = test_data[test_data["userId"] == user_id]

        relevant_movies = set(
            user_test_ratings[user_test_ratings["rating"] >= 4]["title"]
        )
        relevant_movies = relevant_movies.intersection(
            set(train_similarity_df.index)
        )

        if len(relevant_movies) == 0:
            continue

        user_train_ratings = train_data[train_data["userId"] == user_id]

        if len(user_train_ratings) == 0:
            continue

        train_movies_in_sim_matrix = (
            user_train_ratings[
                user_train_ratings["title"].isin(train_similarity_df.index)
            ]["title"]
            .tolist()
        )

        if not train_movies_in_sim_matrix:
            continue

        input_movie = random.choice(train_movies_in_sim_matrix)

        similarity_scores = train_similarity_df[input_movie]
        similarity_scores = similarity_scores.drop(input_movie)

        top_recommendations = (
            similarity_scores.sort_values(ascending=False).head(k).index
        )

        recommended_movies = set(top_recommendations)
        relevant_recommendations = recommended_movies.intersection(
            relevant_movies
        )

        precision = len(relevant_recommendations) / k
        total_precision += precision
        number_of_users += 1

    if number_of_users == 0:
        return 0

    return total_precision / number_of_users


def random_baseline_precision_at_k(train_similarity_df, test_data, k=10):
    """
    What Precision@K would look like if we recommended K random
    movies instead of using the model at all. This is the number
    your model's score should be compared against - if your model
    isn't meaningfully better than this, it isn't adding signal.
    """

    all_movies = list(train_similarity_df.index)

    total_precision = 0
    number_of_users = 0

    for user_id in test_data["userId"].unique():

        user_test_ratings = test_data[test_data["userId"] == user_id]

        relevant_movies = set(
            user_test_ratings[user_test_ratings["rating"] >= 4]["title"]
        )
        relevant_movies = relevant_movies.intersection(set(all_movies))

        if len(relevant_movies) == 0:
            continue

        random_recommendations = set(random.sample(all_movies, k))

        relevant_recommendations = random_recommendations.intersection(
            relevant_movies
        )

        precision = len(relevant_recommendations) / k
        total_precision += precision
        number_of_users += 1

    if number_of_users == 0:
        return 0

    return total_precision / number_of_users


def main():
    # Seeded so scores are reproducible between runs.
    random.seed(42)

    original_score = precision_at_k(
        train_similarity_df, train_data, test_data, k=10
    )

    random.seed(42)
    centered_score = precision_at_k(
        train_similarity_df_centered, train_data, test_data, k=10
    )

    random.seed(42)
    baseline_score = random_baseline_precision_at_k(
        train_similarity_df, test_data, k=10
    )

    print("MODEL EVALUATION")
    print(f"Original model  Precision@10: {original_score:.2%}")
    print(f"Centered model  Precision@10: {centered_score:.2%}")
    print(f"Random baseline Precision@10: {baseline_score:.2%}")


if __name__ == "__main__":
    main()