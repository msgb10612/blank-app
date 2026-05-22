import streamlit as st

# 앱 제목 설정
st.title("🚚 배송비 및 총 결제금액 계산기")
st.markdown("정기 회원 여부와 주문 금액을 입력하시면 총 결제금액을 계산해 드립니다.")

st.divider() # 구분선

# 1. 정기 회원 여부 입력 (라디오 버튼)
member = st.radio(
    "정기 회원입니까?",
    ('예 (y)', '아니오 (n)'),
    index=1 # 기본값을 '아니오'로 설정
)

# 2. 주문 금액 입력 (숫자 입력창)
total = st.number_input('주문 금액을 입력하세요 (원):', min_value=0, step=1000, value=0)

# 계산 버튼
if st.button('결제 금액 계산하기'):
    st.divider()
    
    # 배송비 계산 로직
    if member == '예 (y)':
        st.info('✨ 정기 회원으로 배송비가 면제됩니다.')
    else:
        st.warning('📢 배송비 3,000원이 부과됩니다.')
        total += 3000
        
    # 최종 결과 출력
    st.success(f'### 💰 총 결제 금액은 **{total:,}원** 입니다.')