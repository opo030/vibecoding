from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="제비뽑기 룰렛", page_icon="🎡", layout="wide")

roulette_page = Path(__file__).with_name("roulette.html")
page_html = roulette_page.read_text(encoding="utf-8")
components.html(page_html, height=950, scrolling=True)
