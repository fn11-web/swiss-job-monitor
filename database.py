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

def search_jobs(keyword: str) -> list[tuple]:
    """Searches jobs in the database matching a keyword in the title."""
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT title, company, location, url
            FROM jobs
            WHERE LOWER(title) LIKE ?
        """, (f"%{keyword.lower()}%",))
        return cursor.fetchall()
