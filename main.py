import streamlit as st

from morning import run_morning_report
from close import run_close_report
from today import run_today_report   # NEW PAGE

st.set_page_config(page_title="Leo 13 Moves Copilot", layout="wide")
st.title("🧠 Leo 13 Moves Trading Copilot")

tab1, tab2, tab3 = st.tabs(["🌅 Morning Report", "🌙 Close Report", "⚡ Instant Check - Today"])

with tab1:
    st.header("Morning Report - Last 5 Trading Days")
    if st.button("Calculate Morning Report", type="primary", use_container_width=True):
        run_morning_report()

with tab2:
    st.header("Close Report - Yesterday")
    if st.button("Calculate Close Report", type="primary", use_container_width=True):
        run_close_report()

with tab3:
    st.header("⚡ Instant Check - Today's Moves")
    if st.button("Calculate Today's Moves", type="primary", use_container_width=True):
        run_today_report()