# Cinema Bot 🎬

**Telegram Bot** built with `aiogram` and `aiohttp` that allows users to search for movies and TV series, view details, and get legal links to watch online.

---

## Features

- Search for movies and TV series by sending plain text (no `/find` command needed).  
- Get minimal information about the movie/series:  
  - Title and year  
  - Rating  
  - Plot summary  
  - Poster image  
  - Online watch link  
- Commands:  
  - `/start` – Welcome message  
  - `/help` – Instructions for using the bot  
  - `/history` – View your search history  
  - `/stats` – View how many times each movie was suggested (per user)  
- Asynchronous processing using `aiohttp` for fast responses (~1–2 seconds).  
- Stores search history and statistics in `SQLite` database.  

---