import mysql.connector
from config import *

def connect_db():
    return mysql.connector.connect(
        host=HOST,
        user=USER,
        password=PASSWORD,
        database=DATABASE
    )


def get_company(cursor, company):

    cursor.execute(
        "SELECT company_id FROM companies WHERE company_name=%s",
        (company,)
    )

    row = cursor.fetchone()

    if row:
        return row[0]

    cursor.execute(
        "INSERT INTO companies(company_name) VALUES(%s)",
        (company,)
    )

    return cursor.lastrowid


def insert_job(cursor, job, company_id):

    cursor.execute("""
        INSERT IGNORE INTO jobs
        (title,company_id,location,salary,job_link)

        VALUES(%s,%s,%s,%s,%s)
    """,

    (
        job["title"],
        company_id,
        job["location"],
        "Not Specified",
        job["url"]
    ))

    # ADD THIS PART
    cursor.execute(
        "SELECT job_id FROM jobs WHERE job_link=%s",
        (job["url"],)
    )

    return cursor.fetchone()[0]

def get_skill(cursor, skill):

    cursor.execute(
        "SELECT skill_id FROM skills WHERE skill_name=%s",
        (skill,)
    )

    row = cursor.fetchone()

    if row:
        return row[0]

    cursor.execute(
        "INSERT INTO skills(skill_name) VALUES(%s)",
        (skill,)
    )

    return cursor.lastrowid


def link_job_skill(cursor, job_id, skill_id):

    cursor.execute(
        """
        INSERT IGNORE INTO job_skills(job_id, skill_id)
        VALUES(%s, %s)
        """,
        (job_id, skill_id)
    )