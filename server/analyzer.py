"""ATS resume analysis engine."""

import re

from server.skills import detect_skills, extract_keywords


def analyze_resume(resume: str, job_description: str) -> dict:
    """Evaluate resume completeness, detected skills, and job keyword alignment."""
    text = (resume or "").lower()
    job_keywords = extract_keywords(job_description)

    matched = [
        word for word in job_keywords
        if re.search(r"\b" + re.escape(word) + r"\b", text)
    ]

    missing = [
        word for word in job_keywords
        if word not in matched
    ]

    checks = {
        "Contact details": (
            bool(re.search(r"[\w.+-]+@[\w-]+\.[\w.-]+", resume or ""))
            or bool(re.search(r"\b\d{10}\b", resume or ""))
        ),
        "Professional summary": any(
            word in text
            for word in ["summary", "objective", "profile"]
        ),
        "Education": any(
            word in text
            for word in [
                "education",
                "bachelor",
                "b.tech",
                "b.e.",
                "degree",
                "university",
            ]
        ),
        "Skills section": (
            "skill" in text or bool(detect_skills(resume))
        ),
        "Experience": any(
            word in text
            for word in ["experience", "internship", "employment"]
        ),
        "Projects": "project" in text,
        "Achievements": any(
            word in text
            for word in [
                "achievement",
                "certification",
                "award",
                "course",
            ]
        ),
        "Job keyword alignment": (
            len(matched) / max(1, len(job_keywords)) >= 0.35
            if job_keywords else False
        ),
    }

    score = round(sum(checks.values()) / len(checks) * 100)
    skills = detect_skills(resume)

    strengths = []
    if checks["Contact details"]:
        strengths.append("Contact details were detected.")
    if checks["Projects"]:
        strengths.append("A projects section was detected.")
    if checks["Experience"]:
        strengths.append("Experience or internship content was detected.")
    if skills:
        strengths.append("Detected skills: " + ", ".join(skills))
    if not strengths:
        strengths.append("Resume text was extracted successfully.")

    improvements = []
    if not checks["Contact details"]:
        improvements.append("Add a professional email address and phone number.")
    if not checks["Professional summary"]:
        improvements.append("Add a short professional summary.")
    if not checks["Education"]:
        improvements.append("Add your education details.")
    if not checks["Projects"]:
        improvements.append("Add projects with tools used and your contribution.")
    if not checks["Experience"]:
        improvements.append("Add internship or experience details if available.")
    if missing:
        improvements.append(
            "Review missing job keywords and include only "
            "those that genuinely match your skills."
        )
    if not improvements:
        improvements.append("Keep your resume updated and verify all details.")

    return {
        "score": score,
        "checks": checks,
        "skills": skills,
        "matched": matched,
        "missing": missing,
        "strengths": strengths,
        "improvements": improvements,
    }
