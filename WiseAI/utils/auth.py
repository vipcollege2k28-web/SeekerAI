import streamlit as st

def check_auth_state() -> bool:
    """Returns True if the user is authenticated"""
    return st.session_state.get("authenticated", False)

def login_user(user_id, name, role):
    st.session_state["authenticated"] = True
    st.session_state["user_id"] = user_id
    st.session_state["user_name"] = name
    st.session_state["user_role"] = role
