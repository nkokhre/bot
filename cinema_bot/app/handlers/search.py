"""Handler for plain text movie search messages."""

from aiogram import Router, types
from app.services.movie_api import fetch_movie
from app.db.database import save_history, increment_stats

search_router = Router()


@search_router.message()
async def search_movie(msg: types.Message) -> None:
    """Handle any plain text input as a movie search query."""

    title = msg.text.strip()
    movie = await fetch_movie(title)

    if not movie:
        await msg.answer("❌ Movie not found.")
        return

    # Save search info
    await save_history(msg.from_user.id, title, movie["title"])
    await increment_stats(msg.from_user.id, movie["title"])

    caption = (
        f"<b>{movie['title']}</b> ({movie['year']})\n"
        f"⭐ Rating: {movie['rating']}\n\n"
        f"{movie['plot']}\n\n"
        f"▶ Watch online: {movie['link']}"
    )

    await msg.answer_photo(movie["poster"], caption=caption)