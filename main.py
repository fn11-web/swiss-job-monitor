from fetcher import fetch_jobs

def main():
    jobs = fetch_jobs()
    print(f"Found {len(jobs)} job offers. Here are the first 5:\n")

    for job in jobs[:5]:
        print(f"- {job['title']} | {job['company_name']} ({job['location']})")

if __name__ == "__main__":
    main()