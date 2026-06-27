import matplotlib.pyplot as plt
from database import connect_db


def top_skills_chart():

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
        LIMIT 10
    """)

    rows = cursor.fetchall()

    skills = [row[0] for row in rows]
    counts = [row[1] for row in rows]

    plt.figure(figsize=(10,6))
    plt.bar(skills, counts)
    plt.xticks(rotation=45)
    plt.title("Top 10 Most Demanded Skills")
    plt.tight_layout()
    plt.show()

    cursor.close()
    conn.close()