from database import connect_db


def top_skills():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT s.skill_name,
               COUNT(*) AS frequency
        FROM skills s
        JOIN job_skills js
        ON s.skill_id = js.skill_id
        GROUP BY s.skill_name
        ORDER BY frequency DESC
        LIMIT 20
    """)

    rows = cursor.fetchall()

    print("\nTop Skills\n")

    for skill, count in rows:
        print(f"{skill:<20} {count}")

    cursor.close()
    conn.close()


def top_companies():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT c.company_name,
               COUNT(*) AS jobs
        FROM companies c
        JOIN jobs j
        ON c.company_id=j.company_id
        GROUP BY c.company_name
        ORDER BY jobs DESC
        LIMIT 20
    """)

    rows = cursor.fetchall()

    print("\nTop Companies\n")

    for company, count in rows:
        print(f"{company:<30} {count}")

    cursor.close()
    conn.close()