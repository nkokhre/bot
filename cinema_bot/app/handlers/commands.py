"""Telegram command handlers: /start, /help, /history, /stats."""

from aiogram import Router, types
from aiogram.filters import Command
from app.db.database import get_history, get_stats

command_router = Router()


@command_router.message(Command("start"))
async def start_cmd(msg: types.Message) -> None:
    """Handle /start command and introduce the bot."""

    await msg.answer("👋 Hi! Send me any *movie title*, and I'll find where to watch it.")

@command_router.message(Command("help"))
async def help_cmd(msg: types.Message) -> None:
    """Provide list of available commands to user."""

    await msg.answer("Commands:/help – help/history – your search history/stats – movie suggestion stats")

@command_router.message(Command("history"))
async def history_cmd(msg: types.Message) -> None:
    """Send the user's recent search history."""

    rows = await get_history(msg.from_user.id)

    if not rows:
        await msg.answer("History is empty.")
        return

    text = "\n".join([f"{q} → {r}" for q, r, _ in rows])
    await msg.answer(text)

@command_router.message(Command("stats"))
async def stats_cmd(msg: types.Message) -> None:
    """Send table of how many times each movie was recommended."""

    rows = await get_stats(msg.from_user.id)

    if not rows:
        await msg.answer("No stats yet.")
        return
    
    text = "\n".join([f"{movie}: {count}" for movie, count in rows])
    await msg.answer(text)