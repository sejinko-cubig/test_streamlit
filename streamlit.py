import streamlit as st

# --- 페이지 설정 및 제목 ---
st.set_page_config(layout="centered")
st.title("BMI 계산기 (Streamlit 버전)")

# --- 레이아웃 구성 (2개의 컬럼 생성) ---
# Streamlit은 컬럼, 사이드바 등을 이용해 레이아웃을 쉽게 구성할 수 있습니다.
col1, col2 = st.columns(2)

# --- 입력 위젯 (각 컬럼에 배치) ---
# st.slider()는 위젯을 생성함과 동시에 현재 값을 변수에 할당합니다.
with col1:
  height = st.slider("키 (cm)", min_value=100, max_value=220, value=170)
with col2:
  weight = st.slider("몸무게 (kg)", min_value=30, max_value=150, value=65)

# --- 계산 로직 및 이벤트 처리 ---
# 버튼을 누르면 if 블록 안의 코드가 실행됩니다. (스크립트 전체가 재실행됨)
if st.button("BMI 계산하기"):
  # BMI 계산
  bmi = weight / ((height / 100) ** 2)

  # BMI에 따른 결과 해석
  if bmi < 18.5:
      result_text = "저체중"
      st.warning(f"당신의 BMI는 {bmi:.2f}이며, '{result_text}'입니다.")
  elif bmi < 23:
      result_text = "정상"
      st.success(f"당신의 BMI는 {bmi:.2f}이며, '{result_text}'입니다.")
  elif bmi < 25:
      result_text = "과체중"
      st.warning(f"당신의 BMI는 {bmi:.2f}이며, '{result_text}'입니다.")
  else:
      result_text = "비만"
      st.error(f"당신의 BMI는 {bmi:.2f}이며, '{result_text}'입니다.")

st.info("슬라이더를 조정한 후 'BMI 계산하기' 버튼을 눌러주세요.")