"""ATS Resume Analyzer page."""

import streamlit as st

from server.analyzer import analyze_resume
from server.resume_service import build_improved_resume, extract_pdf


def _render_analysis_results(result: dict) -> None:
    """Display ATS metrics, checklist, keywords, and auto-improve action."""
    st.divider()
    st.subheader("Analysis results")

    a, b, c, d = st.columns(4)
    a.metric("Readiness indicator", f"{result['score']}/100")
    b.metric("Skills detected", len(result["skills"]))
    c.metric("Matched terms", len(result["matched"]))
    d.metric("Missing terms", len(result["missing"]))

    st.progress(result["score"] / 100)

    x, y = st.columns(2)

    with x:
        st.subheader("Resume checklist")
        for item, found in result["checks"].items():
            if found:
                st.success(item + " — Found")
            else:
                st.warning(item + " — Not detected")

        st.subheader("Strengths")
        for item in result["strengths"]:
            st.write("✓ " + item)

    with y:
        st.subheader("Improvement areas")
        for item in result["improvements"]:
            st.write("• " + item)

        st.subheader("Detected skills")
        st.write(
            ", ".join(result["skills"])
            if result["skills"]
            else "No skills detected."
        )

    st.divider()

    k1, k2 = st.columns(2)
    with k1:
        st.subheader("Matched keywords")
        st.write(
            ", ".join(result["matched"])
            if result["matched"]
            else "No matches found."
        )

    with k2:
        st.subheader("Missing keywords")
        st.write(
            ", ".join(result["missing"])
            if result["missing"]
            else "No missing keywords found."
        )

    st.caption(
        "Only include keywords that truthfully describe "
        "your actual skills and experience."
    )

    if result["score"] < 70:
        st.divider()
        st.subheader("Automatic Resume Improvement")
        st.warning(
            "Your resume readiness score is low. CAREER BUILDER can organize "
            "your existing information into a clearer resume draft."
        )
        st.caption(
            "It will not invent qualifications or experience. Missing details "
            "will be shown as prompts for you to complete."
        )

        if st.button(
            "✦ Build my improved resume automatically",
            type="primary",
            use_container_width=True,
        ):
            st.session_state.resume_draft = build_improved_resume(
                st.session_state.resume_text,
                st.session_state.candidate_name,
                st.session_state.target_role,
            )
            st.session_state.page = "Resume Builder"
            st.rerun()


def render_ats_analyzer() -> None:
    """Render the ATS Resume Analyzer page."""
    st.title("ATS Resume Analyzer")
    st.write(
        "Understand your resume content and compare it "
        "with a target job description."
    )
    st.divider()

    left, right = st.columns([1.1, 0.9])

    with left:
        st.subheader("01 · Upload your resume")
        uploaded = st.file_uploader("Choose PDF file", type=["pdf"])

        if uploaded:
            try:
                st.session_state.resume_text = extract_pdf(uploaded)
                st.success("Resume extracted successfully.")
            except Exception as error:
                st.error(str(error))

        st.subheader("02 · Resume content")
        resume = st.text_area(
            "Paste or edit your resume text",
            value=st.session_state.resume_text,
            height=240,
        )

        st.subheader("03 · Target job")
        name = st.text_input(
            "Candidate name",
            value=st.session_state.candidate_name,
        )
        role = st.text_input(
            "Target job title",
            value=st.session_state.target_role,
            placeholder="Python Developer",
        )
        job = st.text_area(
            "Job description",
            value=st.session_state.job_description,
            height=170,
            placeholder="Paste the job description here...",
        )

        if st.button(
            "✦ Analyze my resume",
            type="primary",
            use_container_width=True,
        ):
            if len(resume.strip()) < 80:
                st.warning(
                    "Please provide at least 80 characters "
                    "of resume content."
                )
            else:
                result = analyze_resume(resume, job)
                st.session_state.resume_text = resume
                st.session_state.candidate_name = name
                st.session_state.target_role = role
                st.session_state.job_description = job
                st.session_state.analysis_result = result
                st.rerun()

    with right:
        st.subheader("What you'll get")

        with st.container(border=True):
            st.markdown("**01 · Resume readiness**")
            st.write("A checklist of important resume sections.")

        with st.container(border=True):
            st.markdown("**02 · Keyword alignment**")
            st.write("Matched and missing job-description terms.")

        with st.container(border=True):
            st.markdown("**03 · Strengths and risks**")
            st.write("Practical suggestions to improve your resume.")

        with st.container(border=True):
            st.markdown("**04 · Skill visibility**")
            st.write("Technical skills detected in your resume.")

        st.info(
            "This is a local text-based estimate. It does "
            "not inspect visual layout or guarantee ATS results."
        )

    if st.session_state.analysis_result:
        _render_analysis_results(st.session_state.analysis_result)
