import streamlit as st

# 1. 페이지 설정 및 제목
st.set_page_config(page_title="모임 회비 관리 계산기", layout="wide")

st.title("모임 회비 관리 계산기")
st.caption("총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.")

# 2. 레이아웃 나누기 (왼쪽 입력, 오른쪽 결과)
col1, col2 = st.columns(2)

with col1:
    # 입력 섹션
    total_amount = st.number_input("총 금액 (원)", min_value=0, value=100000, step=1000)
    num_people = st.number_input("인원 수 (명)", min_value=1, value=4, step=1)

    # 팁 슬라이더 (0~20%, 기본값 10%)
    tip_percent = st.slider("팁/서비스 비율 (%)", min_value=0, max_value=20, value=10)

with col2:
    # 결과 섹션 (미리 계산)
    total_with_tip = total_amount * (1 + tip_percent / 100)
    per_person = total_with_tip / num_people if num_people > 0 else 0

    # 결과 표시 (이미지 UI 느낌을 위해 텍스트 박스 형태로 표시)
    st.text_input("1인당 금액 (원)", value=f"{int(per_person)}", disabled=True)
    st.text_input("팁 포함 총 금액 (원)", value=f"{int(total_with_tip)}", disabled=True)

# 3. 하단 버튼 영역
btn_col1, btn_col2, _ = st.columns([1, 1, 2])
with btn_col1:
    if st.button("Clear", use_container_width=True):
        st.rerun()  # 페이지 새로고침으로 초기화

with btn_col2:
    # 스트림릿은 입력 즉시 결과가 반영되지만, 이미지 UI를 위해 버튼 배치
    if st.button("Submit", type="primary", use_container_width=True):
        st.success(f"계산 완료! 1인당 {int(per_person)}원입니다.")