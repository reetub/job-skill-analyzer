from database import connect_db


def skill_gap():

    user_skills = input("\nEnter your skills (comma separated): ")

    user_skills = [s.strip().lower() for s in user_skills.split(",")]

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT skill_name,
               COUNT(*) AS freq
        FROM skills s
        JOIN job_skills js
        ON s.skill_id = js.skill_id
        GROUP BY skill_name
        ORDER BY freq DESC
    """)

    rows = cursor.fetchall()

    print("\n========== SKILL GAP REPORT ==========\n")

    missing = []

    for skill, freq in rows:

        if skill.lower() in user_skills:
            print(f"✓ {skill}")
        else:
            missing.append((skill, freq))

    print("\nRecommended skills to learn:\n")

    for skill, freq in missing[:10]:
        print(f"{skill:<20} {freq} jobs")

    cursor.close()
    conn.close()