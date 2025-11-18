"""Entry point that launches the bot asynchronously."""


import asyncio
from bot import start_bot


if __name__ == "__main__":
    asyncio.run(start_bot())