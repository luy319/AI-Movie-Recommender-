import requests


API_KEY = "09ff4f23af119088bbc857b451de2954"


def fetch_poster(movie_title):
    """
    Returns the URL of a movie poster from TMDb.
    If no poster is found, returns None.
    """

    url = (
        f"https://api.themoviedb.org/3/search/movie"
        f"?api_key={API_KEY}&query={movie_title}"
    )

    try:
        response = requests.get(url)

        if response.status_code != 200:
            return None

        data = response.json()

        if len(data["results"]) == 0:
            return None

        poster_path = data["results"][0]["poster_path"]

        if poster_path is None:
            return None

        poster_url = "https://image.tmdb.org/t/p/w500" + poster_path

        return poster_url

    except Exception as e:
        print("Error:", e)
        return None