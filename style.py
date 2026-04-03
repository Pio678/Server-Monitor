import streamlit as st

def set_style():
    with open("assets/style.css") as f:
        st.html(f"<style>{f.read()}</style>")
        st.set_page_config(layout="wide")



