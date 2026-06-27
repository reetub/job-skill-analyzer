SKILLS = [
    "Python",
    "Java",
    "C++",
    "C",
    "SQL",
    "MySQL",
    "PostgreSQL",
    "MongoDB",
    "Docker",
    "Kubernetes",
    "AWS",
    "Azure",
    "GCP",
    "Git",
    "Linux",
    "JavaScript",
    "TypeScript",
    "React",
    "Angular",
    "Node.js",
    "Django",
    "Flask",
    "FastAPI",
    "TensorFlow",
    "PyTorch",
    "Pandas",
    "NumPy",
    "Power BI",
    "Excel",
    "Spark",
    "Hadoop"
]


def extract_skills(description):

    description = description.lower()

    found = []

    for skill in SKILLS:

        if skill.lower() in description:
            found.append(skill)

    return found