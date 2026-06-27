import pandas as pd
from database import connect_db


def export_jobs():

    conn = connect_db()

    query = """
    SELECT
        j.title,
        c.company_name,
        j.location,
        j.salary
    FROM jobs j
    JOIN companies c
    ON j.company_id = c.company_id
    """

    df = pd.read_sql(query, conn)

    df.to_csv("jobs.csv", index=False)

    conn.close()

    print("\nJobs exported to jobs.csv\n")