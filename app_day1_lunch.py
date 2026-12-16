import random
import streamlit as st

st.title("중앙고 오늘의 점심 & 행운 룰렛")
mood = st.radio("오늘 기분은 어떤가요?", ["피곤함", "보통", "최고"])

if st.button("오늘의 추천 뽑기!"):
    st.session_state.result = {
        "menu": random.choice(["돈까스", "제육볶음", "불고기덮밥", "김치볶음밥", "파스타"]),
        "message": random.choice([
            "오늘도 충분히 잘하고 있어요!",
            "작은 한 걸음이 큰 변화를 만들어요!",
            "맛있는 점심 먹고 힘내세요!",
        ]),
        "color": random.choice(["빨강", "파랑", "초록", "노랑", "보라"]),
    }
    st.balloons()

if "result" in st.session_state:
    st.caption(f"오늘 기분: {mood}")
    menu_card, message_card, color_card = st.columns(3)
    with menu_card:
        with st.container(border=True):
            st.subheader("🍽️ 추천 메뉴")
            st.write(st.session_state.result["menu"])
    with message_card:
        with st.container(border=True):
            st.subheader("💬 응원 한마디")
            st.write(st.session_state.result["message"])
    with color_card:
        with st.container(border=True):
            st.subheader("🍀 행운의 색깔")
            st.write(st.session_state.result["color"])
