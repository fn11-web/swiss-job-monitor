import pytest
import database

SAMPLE_JOBS = [
    {
        "slug": "https://example.com/job-1",
        "title": "Senior Python Engineer",
        "company_name": "Alpine Tech",
        "location": "Zurich",
        "url": "https://example.com/job-1",
    },
    {
        "slug": "https://example.com/job-2",
        "title": "Frontend Developer",
        "company_name": "Ticino Web",
        "location": "Lugano",
        "url": "https://example.com/job-2",
    },
    {
        "slug": "https://example.com/job-3",
        "title": "Python Backend Developer",
        "company_name": "Basel Labs",
        "location": "Basel",
        "url": "https://example.com/job-3",
    },
]

@pytest.fixture
def temp_db(tmp_path, monkeypatch):
    """Creates an isolated temporary SQLite database for each test."""
    db_file = tmp_path / "test_jobs.db"
    monkeypatch.setattr(database, "DB_NAME", str(db_file))
    database.init_db()
    return db_file

def test_save_jobs_and_deduplication(temp_db):
    first_insert = database.save_jobs(SAMPLE_JOBS)
    second_insert = database.save_jobs(SAMPLE_JOBS)

    assert first_insert == 3
    assert second_insert == 0

def test_search_jobs_by_keyword(temp_db):
    database.save_jobs(SAMPLE_JOBS)
    results = database.search_jobs("python")

    assert len(results) == 2

def test_search_jobs_multiple_locations(temp_db):
    database.save_jobs(SAMPLE_JOBS)
    results = database.search_jobs("python", ["zurich", "lugano"])

    assert len(results) == 1
    assert results[0][1] == "Alpine Tech"

def test_search_jobs_no_matches(temp_db):
    database.save_jobs(SAMPLE_JOBS)
    results = database.search_jobs("java", ["bern"])

    assert results == []