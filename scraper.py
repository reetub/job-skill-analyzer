import requests
from bs4 import BeautifulSoup


BASE_URL = "https://weworkremotely.com/remote-jobs/search?term={}"


def get_jobs(role):

    url = BASE_URL.format(role.replace(" ", "+"))

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print("Failed to fetch webpage.")
        return []

    soup = BeautifulSoup(response.text, "lxml")

    jobs = []

    listings = soup.find_all("li", class_="feature")

    for job in listings:

        company = job.find("span", class_="company")
        title = job.find("span", class_="title")
        location = job.find("span", class_="region")

        link = job.find("a")

        jobs.append({

            "company":
                company.text.strip() if company else "N/A",

            "title":
                title.text.strip() if title else "N/A",

            "location":
                location.text.strip() if location else "Worldwide",

            "salary":
                "Not Specified",

            "skills":
                [],

            "url":
                "https://weworkremotely.com" + link["href"]
                if link else ""

        })

    return jobs