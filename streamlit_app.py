import streamlit as st

# 앱 제목 설정
st.title("🛸 드론 배달 거리 계산기")
st.write("현위치에서 각 배달 장소까지의 거리를 입력하세요.")

# 1. 데이터를 저장할 세션 상태(session_state) 초기화
if "distances" not in st.session_state:
    st.session_state.distances = [0, 0, 0, 0]

# 2. 사이드바 또는 메인 화면에 입력 위젯 배치
st.subheader("📍 장소별 거리 입력")

# 4곳의 입력창을 깔끔하게 가로로 배치하기 위해 컬럼을 나눕니다.
cols = st.columns(4)

for i in range(4):
    with cols[i]:
        # 각 장소의 거리를 숫자로 입력받음 (기본값 0, 최소값 0)
        st.session_state.distances[i] = st.number_input(
            f"{i+1}번째 장소 (m)", 
            min_value=0, 
            value=st.session_state.distances[i],
            key=f"place_{i}"
        )

st.divider() # 구분선

# 3. 결과 출력 및 최단 거리 계산
st.subheader("📊 배달 분석 결과")

# 모든 장소의 거리가 입력되었는지 확인 (0보다 큰 값이 있는지 확인)
if any(d > 0 for d in st.session_state.distances):
    
    # 입력된 거리 리스트 출력
    st.write("현재 입력된 거리 리스트:")
    st.dataframe({"장소": [f"{i+1}번째 장소" for i in range(4)], "거리(m)": st.session_state.distances}, use_container_width=True)
    
    # 최단 거리 계산 로직 (0을 제외한 가장 가까운 곳을 찾거나, 전체 중 가장 작은 값 선택)
    valid_distances = [d for d in st.session_state.distances if d > 0]
    
    if valid_distances:
        min_distance = min(valid_distances)
        # 여러 개가 같을 경우 첫 번째로 가까운 곳의 인덱스를 가져옴
        best_place = st.session_state.distances.index(min_distance) + 1
        
        # [수정 완료] 성공 메시지로 최단 거리 추천 (줄바꿈 없이 한 줄로 깔끔하게 처리)
        st.success(f"🚀 추천 경로: 현재 가장 가까운 곳은 **{best_place}번째 장소**입니다! (거리: {min_distance}m)")
else:
    st.info("각 장소까지의 거리를 입력하면 최단 거리 추천 결과가 나타납니다.")