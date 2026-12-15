"""Page view registry for CAREER BUILDER."""

from client.views.ats_analyzer import render_ats_analyzer
from client.views.overview import render_overview
from client.views.reports import render_reports
from client.views.resume_builder import render_resume_builder
from client.views.settings import render_settings
from client.views.skill_gap import render_skill_gap

PAGE_RENDERERS = {
    "Overview": render_overview,
    "ATS Analyzer": render_ats_analyzer,
    "Resume Builder": render_resume_builder,
    "Skill Gap": render_skill_gap,
    "Reports": render_reports,
    "Settings": render_settings,
}

__all__ = [
    "PAGE_RENDERERS",
    "render_ats_analyzer",
    "render_overview",
    "render_reports",
    "render_resume_builder",
    "render_settings",
    "render_skill_gap",
]
