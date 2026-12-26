from fetcher import fetch_jobs
from database import init_db, save_jobs

def main():
    init_db()
    jobs = fetch_jobs()
    new_jobs = save_jobs(jobs)
    print(f"Fetched {len(jobs)} jobs. Saved {new_jobs} new jobs to database.")

if __name__ == "__main__":
    main()