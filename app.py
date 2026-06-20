import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="캠퍼스 밥터디",
    page_icon="🍚",
    layout="wide"
)

# -------------------
# 세션 초기화
# -------------------
if "posts" not in st.session_state:
    st.session_state.posts = []

# -------------------
# 샘플 데이터
# -------------------
cafeteria_df = pd.DataFrame([
    ["학생회관", "돈까스", 5500, 850],
    ["학생회관", "김치찌개", 5000, 620],
    ["제2식당", "제육볶음", 6000, 790],
    ["기숙사식당", "카레라이스", 4500, 700]
], columns=["식당", "메뉴", "가격", "칼로리"])

restaurant_df = pd.DataFrame([
    ["고대김밥", "분식", 4.5, 5000, True],
    ["안암돈까스", "한식", 4.8, 9000, False],
    ["캠퍼스버거", "양식", 4.3, 12000, True],
    ["안암짬뽕", "중식", 4.6, 8000, False],
    ["고대카페", "카페", 4.4, 6000, True]
], columns=["가게명", "카테고리", "평점", "평균가격", "학생할인"])

# -------------------
# 헤더
# -------------------
st.title("🍚 캠퍼스 밥터디")
st.caption("교내 학식 · 맛집 추천 · 밥친구 매칭 서비스")

tab1, tab2, tab3, tab4 = st.tabs([
    "학식 조회",
    "맛집 추천",
    "밥터디 모집",
    "서비스 소개"
])

# -------------------
# 학식 조회
# -------------------
with tab1:

    st.subheader("오늘의 학식")

    restaurant = st.selectbox(
        "식당 선택",
        ["전체"] + list(cafeteria_df["식당"].unique())
    )

    if restaurant == "전체":
        filtered = cafeteria_df
    else:
        filtered = cafeteria_df[
            cafeteria_df["식당"] == restaurant
        ]

    st.dataframe(
        filtered,
        use_container_width=True
    )

    st.metric(
        "등록 메뉴 수",
        len(filtered)
    )

# -------------------
# 맛집 추천
# -------------------
with tab2:

    st.subheader("학생 추천 맛집")

    category = st.selectbox(
        "카테고리",
        ["전체", "한식", "중식", "양식", "분식", "카페"]
    )

    discount_only = st.checkbox(
        "학생 할인 가게만 보기"
    )

    result = restaurant_df.copy()

    if category != "전체":
        result = result[
            result["카테고리"] == category
        ]

    if discount_only:
        result = result[
            result["학생할인"] == True
        ]

    st.dataframe(
        result,
        use_container_width=True
    )

    st.subheader("추천 맛집 카드")

    for _, row in result.iterrows():

        with st.container(border=True):

            st.markdown(
                f"### {row['가게명']}"
            )

            st.write(
                f"카테고리: {row['카테고리']}"
            )

            st.write(
                f"평점: ⭐ {row['평점']}"
            )

            st.write(
                f"평균 가격: {row['평균가격']:,}원"
            )

            if row["학생할인"]:
                st.success("학생 할인 가능")

# -------------------
# 밥터디 모집
# -------------------
with tab3:

    st.subheader("밥터디 모집글 작성")

    with st.form("buddy_form"):

        nickname = st.text_input("닉네임")

        place = st.text_input("식사 장소")

        meet_date = st.date_input(
            "날짜"
        )

        meet_time = st.time_input(
            "시간"
        )

        people = st.slider(
            "모집 인원",
            2,
            6,
            2
        )

        intro = st.text_area(
            "한 줄 소개"
        )

        submit = st.form_submit_button(
            "모집글 등록"
        )

        if submit:

            post = {
                "닉네임": nickname,
                "장소": place,
                "날짜": str(meet_date),
                "시간": str(meet_time),
                "인원": people,
                "소개": intro
            }

            st.session_state.posts.append(
                post
            )

            st.success(
                "모집글이 등록되었습니다!"
            )

    st.divider()

    st.subheader("현재 모집 중")

    if len(st.session_state.posts) == 0:

        st.info(
            "아직 등록된 모집글이 없습니다."
        )

    else:

        for post in reversed(
            st.session_state.posts
        ):

            with st.container(border=True):

                st.markdown(
                    f"### 🍽️ {post['장소']}"
                )

                st.write(
                    f"작성자: {post['닉네임']}"
                )

                st.write(
                    f"일시: {post['날짜']} {post['시간']}"
                )

                st.write(
                    f"모집 인원: {post['인원']}명"
                )

                st.write(
                    f"소개: {post['소개']}"
                )

                if st.button(
                    "참여하기",
                    key=f"{post['닉네임']}_{post['장소']}"
                ):
                    st.success(
                        "참여 신청이 완료되었습니다."
                    )

# -------------------
# 소개
# -------------------
with tab4:

    st.header("캠퍼스 밥터디")

    st.write(
        """
        대학생들이 학식 메뉴를 확인하고,
        학교 주변 맛집을 탐색하며,
        함께 식사할 친구를 찾을 수 있는
        통합 플랫폼입니다.
        """
    )

    st.markdown(
        """
        ### 핵심 기능

        - 학식 메뉴 조회
        - 학생 추천 맛집 탐색
        - 밥터디 모집 및 참여
        - 학생 할인 정보 제공
        """
    )

st.sidebar.title("Campus Bab-Buddy")

st.sidebar.info(
    f"현재 시각\n\n{datetime.now().strftime('%Y-%m-%d %H:%M')}"
)
