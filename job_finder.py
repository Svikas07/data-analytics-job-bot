import os
import requests
import pandas as pd
from datetime import datetime

# Startup job APIs/pages (example sources)
SOURCES = [
    ("Y Combinator", "https://www.ycombinator.com/jobs"),
]

def fetch_jobs():
    jobs = []

    # Example: RemoteOK Data jobs API
    try:
        r = requests.get("https://remoteok.com/api", headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
        data = r.json()

        for item in data:
            if isinstance(item, dict):
                title = str(item.get("position", ""))
                if "data" in title.lower() or "analytics" in title.lower():
                    jobs.append({
                        "Company": item.get("company", ""),
                        "Title": title,
                        "Location": item.get("location", "Remote"),
                        "Apply": item.get("url", "")
                    })
    except Exception as e:
        print("Error:", e)

    return jobs

def main():
    jobs = fetch_jobs()

    if not jobs:
        print("No jobs found.")
        return

    df = pd.DataFrame(jobs)
    filename = f"jobs_report_{datetime.now().strftime('%Y%m%d')}.csv"
    df.to_csv(filename, index=False)

    print(f"Saved {len(df)} jobs to {filename}")

if __name__ == "__main__":
    main()
