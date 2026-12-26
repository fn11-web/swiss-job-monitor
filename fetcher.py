import requests

API_URL = "https://www.arbeitnow.com/api/job-board-api"

def fetch_jobs(timeout: int = 10) -> list[dict]:
    """Fetches job offers from the API and returns a list of dictionaries."""
    response = requests.get(API_URL, timeout=timeout)
    response.raise_for_status()
    return response.json().get("data", [])