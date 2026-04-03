import streamlit as st

def centered_title(text: str = "Server Monitor"):
    st.markdown(f'<h1 style="text-align: center;">{text}</h1>', unsafe_allow_html=True)