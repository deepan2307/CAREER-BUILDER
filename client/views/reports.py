"""Reports & Exports page."""

import streamlit as st

from server.report_service import create_pdf_report


def render_reports() -> None:
    """Render the Reports & Exports page."""
    st.title("Reports & Exports")
    st.write("Download your latest resume analysis report.")

    result = st.session_state.analysis_result

    if result is None:
        st.info(
            "You have no analysis report yet. "
            "Run ATS Analyzer first."
        )
        return

    st.metric("Latest readiness indicator", f"{result['score']}/100")
    st.write(
        "Candidate:",
        st.session_state.candidate_name or "Not specified",
    )
    st.write(
        "Target role:",
        st.session_state.target_role or "Not specified",
    )

    pdf_data = create_pdf_report(
        result,
        st.session_state.candidate_name,
        st.session_state.target_role,
    )

    if pdf_data:
        st.download_button(
            "Download PDF report",
            data=pdf_data,
            file_name="Career_Builder_Analysis_Report.pdf",
            mime="application/pdf",
            use_container_width=True,
        )
    else:
        st.warning("Install reportlab to enable PDF export.")
