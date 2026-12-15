from pathlib import Path
import streamlit as st

st.set_page_config(page_title="SIMPUS E-RM", page_icon="🏥", layout="wide")

st.markdown(
    """<style>
    .block-container {padding: 0; max-width: 100%;}
    header, footer {visibility: hidden;}
    </style>""",
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
st.iframe(html, height=900)
