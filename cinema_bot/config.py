"""Configuration loader for environment variables."""


import os
from dotenv import load_dotenv


load_dotenv()


BOT_TOKEN = os.getenv("BOT_TOKEN")
OMDB_TOKEN = os.getenv("OMDB_TOKEN", "564727fa")