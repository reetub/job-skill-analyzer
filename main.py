from api import get_jobs
from database import *
from analyzer import *
from skill_gap import skill_gap
from skill_extractor import extract_skills
from exporter import export_jobs
from search import search_jobs
from charts import top_skills_chart

while True:

    print("\n========== JOB SKILL ANALYZER ==========")
    print("1. Download Latest Jobs")
    print("2. Search Jobs")
    print("3. Top Skills")
    print("4. Top Companies")
    print("5. Skill Gap Analyzer")
    print("6. Export Jobs to CSV")
    print("7. Top Skills Chart")
    print("8. Exit")

    choice = input("\nEnter choice: ")

    if choice == "1":

        conn = connect_db()
        cursor = conn.cursor()

        role = input("\nEnter job role: ")

        jobs = get_jobs(role)

        print("Downloading", len(jobs), "jobs...")

        for job in jobs:

            company_id = get_company(cursor, job["company"])

            job_id = insert_job(cursor, job, company_id)

            skills = extract_skills(job["description"])

            for skill in skills:

                skill_id = get_skill(cursor, skill)

                link_job_skill(cursor, job_id, skill_id)

        conn.commit()

        cursor.close()
        conn.close()

        print("Database Updated!")

    elif choice == "2":
        search_jobs()

    elif choice == "3":
        top_skills()

    elif choice == "4":
        top_companies()

    elif choice == "5":
        skill_gap()

    elif choice == "6":
        export_jobs()

    elif choice == "7":
        top_skills_chart()

    elif choice == "8":
        break

    else:
        print("Invalid choice")