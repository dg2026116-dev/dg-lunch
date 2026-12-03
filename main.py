import streamlit as st


st.set_page_config(page_title="두근두근 급식실", page_icon="🐻")


st.title("🐻 두근두근 급식실")
st.subheader("📅 12월 3일(목) 점심 메뉴")
st.write("인기 있는 메뉴가 위로 올라갑니다! 곰 버튼이나 싫어요 버튼을 눌러보세요.")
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


if "show_balloons" not in st.session_state:
    st.session_state.show_balloons = False


if st.session_state.show_balloons:
    st.balloons()
    st.session_state.show_balloons = False



sorted_menu_list = sorted(
    menu_list, key=lambda x: st.session_state.bears[x], reverse=True
)


for index, menu in enumerate(sorted_menu_list):
   
    col1, col2, col3 = st.columns([5, 2.5, 2.5])

  
    bear_count = st.session_state.bears[menu]
    dislike_count = st.session_state.dislikes[menu]

    with col1:
        
        if index == 0 and bear_count > 0:
            st.markdown(f"### 👑 {menu}")
        else:
            st.markdown(f"### 🍽️ {menu}")

    with col2:
        
        if st.button(f"🐻 {bear_count}", key=f"bear_{menu}", use_container_width=True):
           
            st.session_state.bears[menu] += 1
           
            st.session_state.show_balloons = True
            
            st.rerun()

    with col3:
        
        if st.button(f"👎 싫어요 {dislike_count}", key=f"dislike_{menu}", use_container_width=True):
            
            st.session_state.dislikes[menu] += 1
          
            st.rerun()


st.divider()
st.caption("※ 곰 버튼을 누를 때마다 하트(곰) 수가 1씩 올라가고, 인기 메뉴가 맨 위로 이동합니다.")
