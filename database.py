import sqlite3

DB_NAME = "jobs.db"

def init_db():
    """Creates the jobs table if it does not exist."""
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                slug TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                company TEXT,
                location TEXT,
                url TEXT
            )
        """)

def save_jobs(jobs: list[dict]) -> int:
    """Saves new jobs to the database, ignoring duplicates. Returns count of new jobs."""
    new_count = 0
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        for job in jobs:
            cursor.execute("""
                INSERT OR IGNORE INTO jobs (slug, title, company, location, url)
                VALUES (?, ?, ?, ?, ?)
            """, (
                job.get("slug"),
                job.get("title"),
                job.get("company_name"),
                job.get("location"),
                job.get("url")
            ))
            if cursor.rowcount > 0:
                new_count += 1
    return new_count

def search_jobs(keyword: str, locations: list[str] | None = None) -> list[tuple]:
    """Searches jobs matching a keyword in the title and optional locations."""
    query = """
        SELECT title, company, location, url
        FROM jobs
        WHERE LOWER(title) LIKE ?
    """
    params = [f"%{keyword.lower()}%"]

    if locations:
        loc_clauses = " OR ".join(["LOWER(location) LIKE ?" for _ in locations])
        query += f" AND ({loc_clauses})"
        params.extend([f"%{loc.lower()}%" for loc in locations])

    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute(query, params)
        return cursor.fetchall()
