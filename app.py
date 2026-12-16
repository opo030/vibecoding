import streamlit as st
import streamlit.components.v1 as components


PORTFOLIO_URL = "https://opo030.github.io/vibecoding/"

st.set_page_config(
    page_title="김한결의 진로·탐구 포트폴리오",
    page_icon="📚",
    layout="wide",
)

st.caption("포트폴리오가 표시되지 않으면 아래 링크에서 직접 열어 주세요.")
st.link_button("포트폴리오 직접 열기", PORTFOLIO_URL)
components.iframe(PORTFOLIO_URL, height=900, scrolling=True)
