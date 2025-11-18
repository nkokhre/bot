"""Main bot initializer and dispatcher setup."""

from aiogram.client.bot import Bot, DefaultBotProperties
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
from app.handlers.commands import command_router
from app.handlers.search import search_router
from app.db.database import init_db


async def start_bot() -> None:
    """Initialize database, configure dispatcher, and start polling."""

    await init_db() # ensure DB tables exist

    bot = Bot(BOT_TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
    dp = Dispatcher()

    # Include all routers
    dp.include_router(command_router)
    dp.include_router(search_router)

    await dp.start_polling(bot)