"""Skill definitions, keyword extraction, and skill-gap comparison."""

import re
from collections import Counter

SKILL_BANK = {
    "Python": ["python", "pandas", "numpy"],
    "Java": ["java", "spring boot"],
    "JavaScript": ["javascript", "typescript"],
    "HTML": ["html"],
    "CSS": ["css"],
    "React": ["react", "react.js"],
    "SQL": ["sql", "mysql", "postgresql", "sqlite"],
    "Machine Learning": [
        "machine learning",
        "scikit-learn",
        "sklearn",
    ],
    "Data Analysis": [
        "data analysis",
        "power bi",
        "tableau",
        "excel",
    ],
    "Git": ["git", "github"],
    "Cloud": ["aws", "azure", "google cloud"],
    "Communication": ["communication", "teamwork"],
    "C": ["c programming", "c language"],
    "C++": ["c++"],
    "Node.js": ["node.js", "nodejs"],
    "FastAPI": ["fastapi"],
    "Django": ["django"],
    "Flask": ["flask"],
    "Data Structures": ["data structures", "dsa"],
}

STOPWORDS = set("""
the and for with from that this your you are our will have has
into using use used role job work working candidate candidates
ability strong good excellent knowledge experience required
preferred responsibilities requirements skills skill team about
their they them we who all any can should must plus also
""".split())

ROLE_SKILLS = {
    "Python Developer": [
        "Python",
        "SQL",
        "Git",
        "FastAPI",
        "Django",
    ],
    "Frontend Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Git",
    ],
    "Full Stack Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Node.js",
        "SQL",
        "Git",
    ],
    "Data Analyst": [
        "Python",
        "SQL",
        "Data Analysis",
        "Excel",
        "Machine Learning",
    ],
    "AI / ML Intern": [
        "Python",
        "Machine Learning",
        "Data Analysis",
        "SQL",
        "Git",
    ],
    "Software Engineer": [
        "Python",
        "Java",
        "SQL",
        "Git",
        "Data Structures",
    ],
}


def detect_skills(text: str) -> list[str]:
    """Detect known technical and soft skills inside resume text."""
    normalized = (text or "").lower()
    found = []

    for skill, keywords in SKILL_BANK.items():
        for keyword in keywords:
            if keyword.lower() in normalized:
                found.append(skill)
                break

    return sorted(set(found))


def extract_keywords(text: str) -> list[str]:
    """Extract up to 35 frequent non-stopword terms from a job description."""
    words = re.findall(
        r"[a-zA-Z][a-zA-Z+#.]{2,}",
        (text or "").lower(),
    )
    counts = Counter(
        word for word in words
        if word not in STOPWORDS
    )
    return [word for word, _count in counts.most_common(35)]


def compare_skill_gap(current_skills_text: str, target_role: str) -> dict:
    """Compare comma/newline-separated current skills against a target role."""
    my_skills = [
        item.strip().lower()
        for item in re.split(r"[,;\n]", current_skills_text or "")
        if item.strip()
    ]

    required = ROLE_SKILLS.get(target_role, [])

    matched = [
        skill for skill in required
        if any(
            skill.lower() == mine
            or skill.lower() in mine
            or mine in skill.lower()
            for mine in my_skills
        )
    ]

    missing = [
        skill for skill in required
        if skill not in matched
    ]

    return {
        "matched": matched,
        "missing": missing,
        "target": target_role,
    }
