from database import connect_db

def search_jobs():

    role = input("\nEnter job title: ")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            j.title,
            c.company_name,
            j.location
        FROM jobs j
        JOIN companies c
        ON j.company_id = c.company_id
        WHERE j.title LIKE %s
            OR c.company_name LIKE %s
    """, ("%" + role + "%", "%" + role + "%"))

    rows = cursor.fetchall()

    if not rows:
        print("\nNo matching jobs found.\n")
    else:
        print("\nMatching Jobs\n")
        for title, company, location in rows:
            print(f"{title}\n{company}\n{location}")
            print("-" * 50)

    cursor.close()
    conn.close()