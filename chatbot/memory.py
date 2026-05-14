import streamlit as st

def init_memory():

    if "messages" not in st.session_state:
        st.session_state.messages = []