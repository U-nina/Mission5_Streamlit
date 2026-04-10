import streamlit as st

# -----------------------------
# 페이지 설정 및 제목
# -----------------------------
st.set_page_config(page_title="모임 회비 관리 계산기", page_icon="💰")

st.title("💰 모임 회비 관리 계산기")
st.write("총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.")

# -----------------------------
# 입력 영역 (Sidebar 대신 메인 화면 구성)
# -----------------------------
st.divider()

# 화면을 두 개의 열(Column)로 나눕니다.
left_column, right_column = st.columns(2)

with left_column:
    st.subheader("📝 입력 정보")

    # 1. 총 금액 입력 (tkinter의 Entry 대체)
    total_amount = st.number_input("총 금액 (원)", min_value=0, step=1000, value=0)

    # 2. 인원 수 입력
    people_count = st.number_input("인원 수 (명)", min_value=1, step=1, value=1)

    # 3. 팁/서비스 비율 (슬라이더와 입력창 동기화는 Streamlit에서 기본 지원)
    tip_percent = st.slider("팁/서비스 비율 (%)", min_value=0, max_value=20, value=0, step=5)

    # 계산 버튼 (Submit 버튼 역할)
    calculate_clicked = st.button("계산하기", type="primary", use_container_width=True)

    # 초기화 버튼
    if st.button("초기화", use_container_width=True):
        st.rerun()

# -----------------------------
# 계산 로직 및 결과 출력
# -----------------------------
with right_column:
    st.subheader("📊 계산 결과")

    if total_amount > 0:
        # 계산 공식
        total_with_tip = total_amount * (1 + tip_percent / 100)
        per_person = total_with_tip / people_count

        # 결과 표시 (tkinter의 readonly Entry 대체)
        st.metric(label="1인당 부담 금액", value=f"{round(per_person):,} 원")
        st.metric(label="팁 포함 총 합계", value=f"{round(total_with_tip):,} 원")

        st.success("계산이 완료되었습니다!")
    else:
        st.warning("금액을 입력해 주세요.")

# 하단 푸터
st.divider()
st.caption("© 2024 모임 회비 관리 계산기 - Streamlit 배포 버전")