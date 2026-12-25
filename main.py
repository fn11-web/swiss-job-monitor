import requests

URL = "https://www.arbeitnow.com/api/job-board-api"

response = requests.get(URL, timeout=10)
response.raise_for_status()  # Raise an error for bad responses

jobs = response.json().get("data")
print(f"Trovate {len(jobs)} offerte di lavoro. Ecco le prime 5:\n")

for job in jobs[:5]:
    print(f"- {job['title']} | {job['company_name']} ({job['location']})")