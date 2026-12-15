"""Resume Builder page."""

import streamlit as st

from server.resume_service import build_manual_resume


def render_resume_builder() -> None:
    """Render the guided Resume Builder form and preview."""
    st.title("Resume Builder")
    st.write(
        "Create your professional resume content "
        "using the guided form."
    )
    st.divider()

    with st.form("resume_form"):
        st.subheader("Personal information")
        name = st.text_input("Full name")
        email = st.text_input("Email address")
        phone = st.text_input("Phone number")
        location = st.text_input("Location")
        linkedin = st.text_input("LinkedIn / Portfolio")

        st.divider()
        st.subheader("Professional summary")
        summary = st.text_area(
            "Summary",
            height=100,
            placeholder="Write a short introduction...",
        )

        st.divider()
        st.subheader("Education")
        degree = st.text_input("Degree / Department")
        college = st.text_input("College / University")
        year = st.text_input("Graduation year")

        st.divider()
        st.subheader("Skills")
        skills = st.text_area(
            "Technical skills",
            placeholder="Python, Java, HTML, CSS, SQL...",
        )

        st.divider()
        st.subheader("Projects")
        projects = st.text_area(
            "Project details",
            height=130,
            placeholder="Project name, tools used, and your contribution...",
        )

        st.divider()
        st.subheader("Experience")
        experience = st.text_area("Internship / Experience", height=100)

        st.subheader("Certifications")
        certifications = st.text_area(
            "Certifications and achievements",
            height=90,
        )

        submitted = st.form_submit_button(
            "Generate resume",
            use_container_width=True,
        )

    if submitted:
        st.session_state.resume_draft = build_manual_resume(
            name=name,
            email=email,
            phone=phone,
            location=location,
            linkedin=linkedin,
            summary=summary,
            degree=degree,
            college=college,
            year=year,
            skills=skills,
            projects=projects,
            experience=experience,
            certifications=certifications,
        )
        st.success("Resume draft generated successfully.")

    if st.session_state.resume_draft:
        st.subheader("Resume preview")
        st.text_area(
            "Review your resume content",
            value=st.session_state.resume_draft,
            height=450,
        )
        st.download_button(
            "Download resume draft",
            data=st.session_state.resume_draft,
            file_name="Career_Builder_Resume.txt",
            mime="text/plain",
            use_container_width=True,
        )
        st.info(
            "This version creates a structured text resume. "
            "Designed PDF templates and live preview are "
            "planned for the next upgrade."
        )
