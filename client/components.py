"""Shared sidebar navigation and footer UI components."""

import streamlit as st

PAGES = [
    "Overview",
    "ATS Analyzer",
    "Resume Builder",
    "Skill Gap",
    "Reports",
    "Settings",
]


def render_sidebar() -> str:
    """Render the workspace sidebar and return the selected page name."""
    with st.sidebar:
        st.markdown("# ✦ CAREER BUILDER")
        st.caption("BUILD YOUR CAREER. BUILD YOUR FUTURE.")
        st.divider()

        page = st.radio(
            "WORKSPACE",
            PAGES,
            index=PAGES.index(st.session_state.page),
        )

        st.session_state.page = page
        st.divider()

        st.caption("YOUR CAREER, UPGRADED")
        st.caption("Local analysis")
        st.caption("Version 3.0")

    return page


def render_footer() -> None:
    """Render the persistent application footer."""
    st.divider()
    st.caption(
        "✦ CAREER BUILDER | BUILD YOUR CAREER. BUILD YOUR FUTURE. | Built for your next opportunity."
    )
