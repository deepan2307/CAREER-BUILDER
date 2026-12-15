"""Overview dashboard page."""

import streamlit as st


def render_overview() -> None:
    """Render the Overview landing dashboard."""
    st.caption("✦ YOUR PERSONAL CAREER WORKSPACE")

    st.title("Build a resume that")
    st.title("moves your career forward.")

    st.write(
        "Analyze your resume, understand job-description "
        "alignment, build stronger content, and track "
        "the next skills to learn — all in one workspace."
    )

    st.markdown(
        "**ATS CHECK**  ·  **RESUME BUILDER**  ·  **SKILL GAP**"
    )

    st.divider()
    st.subheader("Your workspace")

    c1, c2, c3 = st.columns(3)

    with c1:
        with st.container(border=True):
            st.subheader("◈ ATS Analyzer")
            st.write(
                "Check resume sections, discover job keywords "
                "and identify improvement areas."
            )
            if st.button("Open ATS Analyzer", use_container_width=True):
                st.session_state.page = "ATS Analyzer"
                st.rerun()

    with c2:
        with st.container(border=True):
            st.subheader("✎ Resume Builder")
            st.write(
                "Create structured resume content "
                "with guided fields."
            )
            if st.button("Open Resume Builder", use_container_width=True):
                st.session_state.page = "Resume Builder"
                st.rerun()

    with c3:
        with st.container(border=True):
            st.subheader("⌁ Skill Gap")
            st.write(
                "Compare your current skills with "
                "the requirements of your target role."
            )
            if st.button("Open Skill Gap", use_container_width=True):
                st.session_state.page = "Skill Gap"
                st.rerun()

    st.divider()
    st.subheader("Your latest analysis")

    if st.session_state.analysis_result:
        r = st.session_state.analysis_result
        a, b, c = st.columns(3)
        a.metric("Readiness indicator", f"{r['score']}/100")
        b.metric("Detected skills", len(r["skills"]))
        c.metric("Missing keywords", len(r["missing"]))
    else:
        st.info("No analysis yet. Open ATS Analyzer to get started.")

    st.caption(
        "CAREER BUILDER uses local rule-based checks. "
        "Its score is an estimate, not a real ATS guarantee."
    )
