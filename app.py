"""CAREER BUILDER - Streamlit application entrypoint."""

import streamlit as st

st.set_page_config(
    page_title="CAREER BUILDER | Resume & Career Studio",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

from client.components import render_footer, render_sidebar
from client.state import init_session_state
from client.styles import apply_custom_styles
from client.views import PAGE_RENDERERS


def main() -> None:
    """Initialize state, apply theme, and render the active workspace page."""
    init_session_state()
    apply_custom_styles()

    selected_page = render_sidebar()
    PAGE_RENDERERS[selected_page]()
    render_footer()


if __name__ == "__main__":
    main()
