import argparse
from fetcher import fetch_jobs
from database import init_db, save_jobs, search_jobs
from notifier import send_telegram_message

def parse_args():
    """Parses command-line arguments."""
    parser = argparse.ArgumentParser(description="Monitor and search tech job offers.")
    parser.add_argument(
        "keyword",
        nargs="?",
        default="python",
        help="Keyword to filter job titles (default: python)"
    )
    parser.add_argument(
        "-l", "--location",
        nargs="+",
        default=None,
        help="One or more location filters (e.g., -l zurich basel lugano)"
    )
    parser.add_argument(
        "-n", "--notify",
        action="store_true",
        help="Send matching jobs to Telegram"
    )
    return parser.parse_args()

def main():
    args = parse_args()

    init_db()
    jobs = fetch_jobs()
    new_jobs = save_jobs(jobs)
    print(f"Fetched {len(jobs)} jobs. Saved {new_jobs} new jobs.\n")

    matches = search_jobs(args.keyword, args.location)
    loc_text = f" in {', '.join(args.location)}" if args.location else ""
    print(f"Found {len(matches)} jobs matching '{args.keyword}'{loc_text}:")

    for title, company, location, url in matches:
        print(f"- {title} | {company} ({location})\n  {url}")

    if args.notify and matches:
        lines = [f"Found {len(matches)} jobs matching '{args.keyword}'{loc_text}:\n"]
        for title, company, location, url in matches[:5]:  # Limit to 5 to avoid long messages
            lines.append(f"- {title} | {company} ({location})\n{url}")
        if send_telegram_message("\n\n".join(lines)):
            print("\nTelegram notification sent.")

if __name__ == "__main__":
    main()