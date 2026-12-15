"""Skill Gap Planner page."""

import streamlit as st

from server.skills import ROLE_SKILLS, compare_skill_gap


def render_skill_gap() -> None:
    """Render the Skill Gap Planner page."""
    st.title("Skill Gap Planner")
    st.write(
        "Find which skills you already have and "
        "which skills you should learn next."
    )

    current = st.text_area(
        "Your current skills",
        placeholder="Python, HTML, CSS, SQL, Git...",
    )

    target = st.selectbox(
        "Target career",
        list(ROLE_SKILLS.keys()),
    )

    if st.button("Compare my skills", use_container_width=True):
        st.session_state.skill_gap = compare_skill_gap(current, target)

    if st.session_state.skill_gap:
        gap = st.session_state.skill_gap

        a, b = st.columns(2)
        a.metric("Skills matched", len(gap["matched"]))
        b.metric("Skills to learn", len(gap["missing"]))

        st.subheader("Your current strengths")
        st.success(
            ", ".join(gap["matched"])
            if gap["matched"]
            else "No matching skills entered yet."
        )

        st.subheader("Recommended learning priorities")
        for index, skill in enumerate(gap["missing"], 1):
            st.write(f"{index}. {skill}")

        st.caption(
            "This is a starter learning checklist, not "
            "a complete job-market requirement list."
        )
