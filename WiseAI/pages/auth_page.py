import streamlit as st
import database
from utils.auth import login_user

def show():
    # Login / Signup form styling logic
    st.markdown("<h3 style='text-align: center;'>Welcome to SeekerAI</h3>", unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["Login", "Sign Up"])
    
    with tab1:
        with st.form("login_form"):
            email = st.text_input("Email")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Login")
            
            if submitted:
                # Mock Login Validation
                conn = database.get_connection()
                cursor = conn.cursor()
                cursor.execute("SELECT id, name, role, password_hash, is_blocked FROM users WHERE email=?", (email,))
                user = cursor.fetchone()
                conn.close()
                
                if user:
                    user_id, name, role, hash_pw, is_blocked = user
                    if is_blocked:
                        st.error("This account has been blocked. Please contact support.")
                    elif database.check_password(password, hash_pw):
                        login_user(user_id, name, role)
                        st.success(f"Welcome back, {name}!")
                        st.rerun()
                    else:
                        st.error("Invalid password.")
                else:
                    st.error("User not found.")
                    
        if st.button("Forgot Password?", key="forgot_pw_btn"):
            st.info("Password reset link sent to your email! (Mock)")
            
    with tab2:
        with st.form("signup_form"):
            new_name = st.text_input("Full Name")
            new_email = st.text_input("Email")
            new_password = st.text_input("Password", type="password")
            confirm_password = st.text_input("Confirm Password", type="password")
            # For demo purposes, we allow users to pick their role to test things out.
            # In a real app, Admin/Superadmin are created by other admins.
            role = st.selectbox("Role", ["student", "admin", "superadmin"])
            
            submitted = st.form_submit_button("Sign Up")
            
            if submitted:
                if len(new_name) == 0 or len(new_email) == 0 or len(new_password) == 0:
                    st.error("Please fill in all fields.")
                elif new_password != confirm_password:
                    st.error("Passwords do not match.")
                else:
                    conn = database.get_connection()
                    cursor = conn.cursor()
                    try:
                        cursor.execute(
                            "INSERT INTO users (name, email, password_hash, role) VALUES (?, ?, ?, ?)",
                            (new_name, new_email, database.hash_password(new_password), role)
                        )
                        conn.commit()
                        st.success("Account created successfully! Please login.")
                    except database.sqlite3.IntegrityError:
                        st.error("Email already exists.")
                    finally:
                        conn.close()
