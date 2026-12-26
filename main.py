from fetcher import fetch_jobs
from database import init_db, save_jobs, search_jobs

def main():
    init_db()
    jobs = fetch_jobs()
    new_jobs = save_jobs(jobs)
    print(f"Fetched {len(jobs)} jobs. Saved {new_jobs} new jobs.\n")

    keyword = "python"  # Try "engineer" or "developer" if 0 results
    matches = search_jobs(keyword)
    print(f"Found {len(matches)} jobs matching '{keyword}':")
    for title, company, location, url in matches:
        print(f"- {title} | {company} ({location})\n  {url}")

if __name__ == "__main__":
    main()