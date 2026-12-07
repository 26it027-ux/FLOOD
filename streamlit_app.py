from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Flood Intelligence",
    page_icon="🌧️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
      [data-testid="stMainBlockContainer"] {
        max-width: 100%;
        padding: 0 !important;
      }
      [data-testid="stHeader"],
      footer {
        visibility: hidden;
      }
    </style>
    """,
    unsafe_allow_html=True,
)

html_path = Path(__file__).resolve().with_name("flood-intelligence.html")
try:
    flood_html = html_path.read_text(encoding="utf-8")
except (OSError, UnicodeError) as error:
    st.error(f"Could not read flood-intelligence.html: {error}")
    st.stop()

components.html(flood_html, height=960, scrolling=True)
