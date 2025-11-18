"""Database layer using aiosqlite for async storage."""


import aiosqlite


DB_PATH = "cinema.db"

async def init_db() -> None:
    """Create required tables if they do not already exist."""


    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
        """
        CREATE TABLE IF NOT EXISTS history (
        user_id INTEGER,
        query TEXT,
        result_title TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """
        )

        await db.execute(
        """
        CREATE TABLE IF NOT EXISTS stats (
        user_id INTEGER,
        movie_title TEXT,
        count INTEGER DEFAULT 0,
        UNIQUE(user_id, movie_title)
        )
        """
        )

        await db.commit()

async def save_history(uid: int, query: str, result: str) -> None:
    """Save a user's search query and its result into database."""

    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
        "INSERT INTO history (user_id, query, result_title) VALUES (?, ?, ?)",
        (uid, query, result),
        )
        await db.commit()
    
async def increment_stats(uid: int, title: str) -> None:
    """Increase the counter for how many times a movie was suggested."""

    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
        "INSERT INTO stats (user_id, movie_title, count) VALUES (?, ?, 1) "
        "ON CONFLICT(user_id, movie_title) DO UPDATE SET count = count + 1",
        (uid, title),
        )
        await db.commit()

async def get_history(uid: int) -> list[tuple]:
    """Retrieve latest search history for a user."""

    async with aiosqlite.connect(DB_PATH) as db:
        cur = await db.execute(
        "SELECT query, result_title, timestamp FROM history WHERE user_id = ? ORDER BY timestamp DESC LIMIT 20",
        (uid,),
        )
        return await cur.fetchall()

async def get_stats(uid: int) -> list[tuple]:
    """Get number of times each movie was recommended to the user."""

    async with aiosqlite.connect(DB_PATH) as db:
        cur = await db.execute(
        "SELECT movie_title, count FROM stats WHERE user_id = ? ORDER BY count DESC",
        (uid,),
        )
        return await cur.fetchall()