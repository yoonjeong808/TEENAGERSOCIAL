import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import platform

# 1. 폰트 설정 (한글 깨짐 방지)
if platform.system() == 'Windows':
    plt.rc('font', family='Malgun Gothic')
elif platform.system() == 'Darwin': # Mac
    plt.rc('font', family='AppleGothic')
plt.rcParams['axes.unicode_minus'] = False

# 2. 웹 앱 제목 및 설명
st.title("📊 청소년 사회참여 예측 및 오차 분석 대시보드")
st.markdown("""
이 웹 대시보드는 **이항분포 $B(n, p)$** 개념을 활용하여 청소년의 사회참여 기댓값을 예측하고, 
실제 데이터와의 **오차(Error)**를 시각화하여 행정학적 정책 대안을 도출하기 위해 제작되었습니다.
""")

st.divider() # 구분선

# 3. 사이드바 (사용자 입력 컨트롤러)
st.sidebar.header("통계 변수 설정")
n = st.sidebar.slider("모집할 청소년 수 (표본 크기 N)", min_value=50, max_value=1000, value=200, step=50)

# '2025 청소년 통계' 인식 비율 고정값
p_survey = 0.821 
st.sidebar.info(f"이론적 참여 의식 확률: **{p_survey*100}%** (2025 청소년 통계 기준)")

p_actual = st.sidebar.slider("실제 현장 참여율 예측 (%)", min_value=10, max_value=80, value=45, step=1) / 100

# 4. 수학적 모델링 및 계산 (기댓값 및 오차)
expected_value = n * p_survey
actual_participants = n * p_actual
error_gap = expected_value - actual_participants

# 5. 주요 통계 지표 대시보드 출력
col1, col2, col3 = st.columns(3)
col1.metric(label="이론적 기댓값 E(X)", value=f"{expected_value:.1f}명")
col2.metric(label="실제 참여 예측 인원", value=f"{actual_participants:.1f}명")
col3.metric(label="발생한 오차 (Gap)", value=f"{error_gap:.1f}명", delta=f"-{error_gap:.1f}명", delta_color="inverse")

# 6. 몬테카를로 시뮬레이션 및 데이터 시각화 (이항분포)
st.subheader("📈 이항분포 시뮬레이션 결과 vs 실제 실천율")

simulations = 10000
predicted_data = np.random.binomial(n, p_survey, simulations)

fig, ax = plt.subplots(figsize=(10, 5))
ax.hist(predicted_data, bins=30, alpha=0.7, color='#3498db', edgecolor='black', 
         label=f'이론적 참여자 분포 (기댓값: {expected_value:.1f}명)')
ax.axvline(x=actual_participants, color='#e74c3c', linestyle='--', linewidth=3, 
            label=f'실제 참여자 수 ({actual_participants:.1f}명)')

ax.set_title(f'N={n}명일 때의 참여 인원 예측 시뮬레이션', fontsize=14)
ax.set_xlabel('의견을 제시하는 청소년 수 (명)')
ax.set_ylabel('발생 빈도')
ax.legend()
st.pyplot(fig) # 스트림릿에 그래프 출력

# 7. 심화 분석 및 행정적 제언 출력
st.divider()
st.subheader("💡 오차 발생 원인 분석 및 정책 제언")
st.markdown(f"""
현재 시뮬레이션 결과, 참여 의식(기댓값)과 실제 참여 행동 간에 **약 {error_gap:.1f}명**의 거대한 오차가 발생하고 있습니다. 

**🔍 오차 발생의 사회학적 원인**
*   **사회적 바람직성 편향:** 설문조사 당시 '참여해야 한다'는 당위성에 의해 응답률(82.1%)이 과대평가됨.
*   **제도적/구조적 장벽:** 입시 위주의 환경에서 오프라인 공론장에 참여하는 기회비용이 매우 큼.

**🎯 행정학적 정책 제언 (오차 최소화 방안)**
1.  **마이크로 참여 플랫폼 구축:** 시공간 제약을 없앤 모바일 기반 '1분 정책 투표' 등 진입 장벽 완화.
2.  **효능감 피드백 루프 의무화:** 청소년의 의견이 어떻게 정책에 반영되었는지 투명하게 공개하여 실천 유도.
3.  **여사건($1-p$) 분석 기반 포용 행정:** 통계적으로 참여하지 않는 소외 계층을 식별하고, 맞춤형 멘토링을 제공하는 증거 기반 행정 실현.
""")