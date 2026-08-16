# posters.py

import re
from functools import lru_cache

import requests

API_KEY = st.secrets["TMDB_API_KEY"]

FALLBACK_POSTER = "https://placehold.co/300x445?text=No+Poster"


def _clean_title(title):
    """
    MovieLens-style titles look like:

        "Matrix, The (1999)"
        "Lion King, The (1994)"

    TMDb's search can't match that directly. Convert to:

        "The Matrix"
        "The Lion King"
    """

    title = title.strip()

    # Move a trailing ", The" / ", A" / ", An" back to the front
    match = re.match(
        r"^(.*), (The|A|An)(\s*\(\d{4}\))?$",
        title
    )

    if match:
        base, article, year = (
            match.group(1),
            match.group(2),
            match.group(3) or ""
        )
        title = f"{article} {base}{year}"

    # Strip a trailing "(YYYY)" — it usually helps to search
    # without it, since TMDb can be picky about exact year matches.
    title = re.sub(r"\s*\(\d{4}\)\s*$", "", title)

    return title.strip()


@lru_cache(maxsize=1024)
def fetch_poster(movie_title):
    """
    Returns the URL of a movie poster from TMDb.
    Falls back to a placeholder image instead of None so the
    layout never leaves an empty gap in the poster row.

    Cached with lru_cache: since this module is only imported
    once per running app process, repeated Streamlit reruns
    won't re-hit the network for a title already looked up.
    """

    query = _clean_title(movie_title)

    try:
        response = requests.get(
            "https://api.themoviedb.org/3/search/movie",
            params={"api_key": API_KEY, "query": query},
            timeout=5,
        )

        if response.status_code != 200:
            return FALLBACK_POSTER

        results = response.json().get("results", [])

        if not results:
            return FALLBACK_POSTER

        poster_path = results[0].get("poster_path")

        if not poster_path:
            return FALLBACK_POSTER

        return "https://image.tmdb.org/t/p/w500" + poster_path

    except Exception as e:
        print("Poster fetch error:", e)
        return FALLBACK_POSTER