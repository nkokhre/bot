"""External API wrapper for movie information retrieval."""

import aiohttp
import urllib.parse
from config import OMDB_TOKEN

API_URL = "https://www.omdbapi.com/?apikey={}&t={}"
GOOGLE_SEARCH = "https://www.google.com/search?q=watch+{}+online"


async def fetch_movie(title: str) -> dict | None:
    """Fetch movie details from OMDb and create a watch-online search link.
    Returns None if movie not found.
    """

    encoded = urllib.parse.quote(title)
    url = API_URL.format(OMDB_TOKEN, encoded)

    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            data = await resp.json()

    if data.get("Response") == "False":
        return None

    return {
        "title": data.get("Title"),
        "year": data.get("Year"),
        "rating": data.get("imdbRating"),
        "plot": data.get("Plot"),
        "poster": data.get("Poster"),
        "link": GOOGLE_SEARCH.format(encoded),
    }