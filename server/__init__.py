"""Backend services and analysis logic for CAREER BUILDER."""

from server.analyzer import analyze_resume
from server.report_service import create_pdf_report
from server.resume_service import (
    build_improved_resume,
    build_manual_resume,
    extract_pdf,
)
from server.skills import (
    ROLE_SKILLS,
    SKILL_BANK,
    STOPWORDS,
    compare_skill_gap,
    detect_skills,
    extract_keywords,
)

__all__ = [
    "ROLE_SKILLS",
    "SKILL_BANK",
    "STOPWORDS",
    "analyze_resume",
    "build_improved_resume",
    "build_manual_resume",
    "compare_skill_gap",
    "create_pdf_report",
    "detect_skills",
    "extract_keywords",
    "extract_pdf",
]
