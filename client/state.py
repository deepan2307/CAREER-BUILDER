"""Session state initialization and reset helpers for Streamlit."""

import streamlit as st

SESSION_DEFAULTS = {
    "analysis_result": None,
    "resume_text": "",
    "candidate_name": "",
    "target_role": "",
    "job_description": "",
    "resume_draft": "",
    "skill_gap": None,
    "page": "Overview",
}


def init_session_state() -> None:
    """Populate default keys in st.session_state if missing."""
    for key, value in SESSION_DEFAULTS.items():
        if key not in st.session_state:
            st.session_state[key] = value


def clear_session_state() -> None:
    """Clear all keys stored in st.session_state."""
    for key in list(st.session_state.keys()):
        del st.session_state[key]
