import streamlit as st
import database
from utils.auth import check_auth_state

# Page configuration
st.set_page_config(
    page_title="SeekerAI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Load CSS
def load_css():
    with open("assets/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

try:
    load_css()
except FileNotFoundError:
    pass # Will be created shortly

# Initialize DB on start
database.init_db()

# Custom AppBar (Mobile Style)
st.markdown("""
<div class="app-bar">
    <div class="app-bar-content">
        <h2>🎓 SeekerAI</h2>
    </div>
</div>
""", unsafe_allow_html=True)

# Main Routing mapping Streamlit's structure
# Instead of multiple files right away, we will use Streamlit's new page structure.
def main():
    if not check_auth_state():
        from pages import auth_page
        auth_page.show()
    else:
        role = st.session_state.get('user_role', 'student')
        
        # Navigation
        st.sidebar.title(f"Welcome, {st.session_state.get('user_name', 'User')}")
        st.sidebar.write(f"Role: {role.capitalize()}")
        
        if role == 'student':
            pages = {
                "Dashboard": "pages.student_dashboard",
                "Profile": "pages.profile",
                "Support": "pages.support"
            }
        elif role == 'admin':
            pages = {
                "Admin Dashboard": "pages.admin_dashboard",
                "Profile": "pages.profile",
                "Support": "pages.support"
            }
        elif role == 'superadmin':
            pages = {
                "Super Admin": "pages.super_admin",
                "Profile": "pages.profile"
            }
        else:
            pages = {}

        selection = st.sidebar.radio("Navigate", list(pages.keys()))
        
        if st.sidebar.button("Logout"):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()

        # Load selected page module
        import importlib
        module = importlib.import_module(pages[selection])
        module.show()

if __name__ == "__main__":
    main()
