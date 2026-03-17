import streamlit as st

def set_page_style():
    """Injects dynamic CSS based on session state for UI updates."""
    # Dark/Light mode toggle is often handled natively by Streamlit in the settings menu.
    pass

def render_native_card(title, content, action_text=None, action_key=None, on_click=None):
    """Renders a material-style card."""
    with st.container():
        st.markdown(f"### {title}")
        st.markdown(content)
        if action_text:
            st.button(action_text, key=action_key, on_click=on_click)
        st.markdown("<hr/>", unsafe_allow_html=True)
