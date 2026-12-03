import streamlit as st
st.title('유지윤의 첫 웹앱!🍮')
st.write('안녕하세요!🍬')
import streamlit as st

st.set_page_config(page_title="두근두근 급식실", page_icon="🐻")

st.title("🐻 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write(
    "메뉴별로 곰(좋아요) 버튼이나 싫어요 버튼을 눌러 의견을 표현해 주세요!"
)
st.divider() 

menu_list = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치",
]


if "bears" not in st.session_state:
  
    st.session_state.bears = {menu: 0 for menu in menu_list}

if "dislikes" not in st.session_state:
   
    st.session_state.dislikes = {menu: 0 for menu in menu_list}


for menu in menu_list:
  
    col1, col2, col3 = st.columns([5, 2.5, 2.5])

    with col1:
      
        st.markdown(f"### 🍽️ {menu}")

    with col2:
      
        bear_count = st.session_state.bears[menu]

      
        if st.button(f"🐻 {bear_count}", key=f"bear_{menu}", use_container_width=True):
           
            st.session_state.bears[menu] += 1
           
            st.rerun()

    with col3:
      
        dislike_count = st.session_state.dislikes[menu]

       
        if st.button(f"👎 싫어요 {dislike_count}", key=f"dislike_{menu}", use_container_width=True):
           
            st.session_state.dislikes[menu] += 1
            
            st.rerun()


st.divider()
st.caption("※ 각 버튼을 누를 때마다 숫자가 1씩 올라갑니다.")
