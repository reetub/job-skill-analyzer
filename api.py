import requests

URL = "https://www.arbeitnow.com/api/job-board-api"

def get_jobs(role=None):

    response = requests.get(URL)

    if response.status_code != 200:
        return []

    data = response.json()["data"]

    jobs = []

    for job in data:

        title = job.get("title", "")

        # Filter by role if user entered one
        if role:
            if role.lower() not in title.lower():
                continue

        jobs.append({
            "title": title,
            "company": job.get("company_name", ""),
            "location": job.get("location", ""),
            "url": job.get("url", ""),
            "skills": job.get("tags", []),
            "job_type": job.get("job_types", []),
            "description": job.get("description", "")
        })

    return jobs