"""Custom CSS styling for the CAREER BUILDER dark theme."""

import streamlit as st

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

.stApp {
    background:
        radial-gradient(circle at 80% 0%, #201943 0%, transparent 35%),
        #080b14;
    color: #f5f6ff;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: #f5f6ff !important;
}

p, label, li {
    color: #c4cce0;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

section[data-testid="stSidebar"] {
    background: #0b1020;
    border-right: 1px solid #27314a;
}

div[data-testid="stMetric"] {
    background: linear-gradient(145deg, #171f34, #101626);
    border: 1px solid #293550;
    border-radius: 16px;
    padding: 18px;
}

div[data-testid="stMetricLabel"] {
    color: #aab6ce;
}

div[data-testid="stMetricValue"] {
    color: white;
    font-family: 'Space Grotesk', sans-serif;
}

.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(100deg, #765cf5, #9674ff);
    color: white;
    border: 0;
    border-radius: 10px;
    min-height: 43px;
    font-weight: 700;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    border: 1px solid #c4b8ff;
    color: white;
}

.stTextInput input,
.stTextArea textarea {
    background: #101626 !important;
    color: white !important;
    border: 1px solid #303c58 !important;
    border-radius: 10px !important;
}

div[data-testid="stFileUploader"] {
    background: #101626;
    border: 1px solid #293550;
    border-radius: 15px;
    padding: 12px;
}

div[data-testid="stExpander"] {
    background: #101626;
    border: 1px solid #293550;
    border-radius: 12px;
}

div[data-testid="stProgress"] > div > div {
    background: linear-gradient(90deg, #765cf5, #52d3e6);
}

hr {
    border-color: #293550;
}

</style>
"""


def apply_custom_styles() -> None:
    """Inject the dark UI stylesheet into the Streamlit page."""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
