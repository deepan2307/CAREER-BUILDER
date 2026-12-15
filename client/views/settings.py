"""Settings page."""

import streamlit as st

from client.state import clear_session_state


def render_settings() -> None:
    """Render the workspace Settings page."""
    st.title("Settings")
    st.write("Manage your CAREER BUILDER workspace.")

    with st.container(border=True):
        st.subheader("✦ CAREER BUILDER")
        st.write("Version: 3.0")
        st.write("Theme: Dark")
        st.write("Analysis: Local rule-based")
        st.write("Paid API: Not connected")
        st.write("Storage: Current app session")

    st.subheader("Privacy")
    st.write(
        "Resume content is processed by this application. "
        "This version does not use a paid external AI API. "
        "Session data may be lost when the session resets."
    )

    st.subheader("Required packages")
    st.code(
        "python -m pip install streamlit pypdf reportlab",
        language="bash",
    )

    if st.button("Clear all session data", use_container_width=True):
        clear_session_state()
        st.rerun()
