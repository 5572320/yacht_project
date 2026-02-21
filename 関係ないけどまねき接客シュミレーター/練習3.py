import streamlit as st
import random

st.title("ステップ3：記憶するメモ帳")

#メモ帳（st.session_state)
if 'number' not in st.session_state:
    st.session_state['number'] = random.choice((3,5,6,7,9,10,11,12,13,14,15,16,17))
    
    st.write("初期値")

st.write(f"今日の日直の出席番号{st.session_state['number']}")

if st.button("画面を更新"):
    st.write("番号は変わらんぞ")

if st.button("次"):
    del st.session_state['number']
    st.rerun()