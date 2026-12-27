import xml.etree.ElementTree as ET
import requests

FEED_URL = "https://swissdevjobs.ch/job_feed.xml"

def fetch_jobs(timeout: int = 10) -> list[dict]:
    """Fetches Swiss tech job offers from the SwissDevJobs public XML feed."""
    response = requests.get(FEED_URL, timeout=timeout)
    response.raise_for_status()

    root = ET.fromstring(response.content)
    jobs = []

    # Parse both standard RSS (<item>) and custom job feeds (<job>)
    elements = root.findall(".//item") or root.findall(".//job")

    for el in elements:
        url = (el.findtext("link") or el.findtext("url") or "").strip()
        title = (el.findtext("title") or el.findtext("name") or "").strip()
        company = (el.findtext("company") or el.findtext("author") or "Unknown").strip()
        location = (el.findtext("location") or el.findtext("city") or "Switzerland").strip()

        if url and title:
            jobs.append({
                "slug": url,  # Unique URL used as primary key in SQLite
                "title": title,
                "company_name": company,
                "location": location,
                "url": url,
            })

    return jobs