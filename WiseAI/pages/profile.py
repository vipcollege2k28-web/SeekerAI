import streamlit as st
import database

def show():
    st.title("User Profile")
    
    conn = database.get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT name, email, linkedin, github, goals FROM users WHERE id=?", (st.session_state['user_id'],))
    user_data = cursor.fetchone()
    
    if not user_data:
        st.error("Error retrieving user profile.")
        return
        
    name, email, linkedin, github, goals = user_data
    
    st.markdown("### Update Profile Information")
    with st.form("profile_form"):
        new_name = st.text_input("Name", value=name)
        new_email = st.text_input("Email", value=email, disabled=True)
        new_linkedin = st.text_input("LinkedIn URL", value=linkedin if linkedin else "")
        new_github = st.text_input("GitHub URL", value=github if github else "")
        new_goals = st.text_area("Learning Goals", value=goals if goals else "")
        
        sub = st.form_submit_button("Save Changes")
        if sub:
            cursor.execute("""
                UPDATE users SET name=?, linkedin=?, github=?, goals=? WHERE id=?
            """, (new_name, new_linkedin, new_github, new_goals, st.session_state['user_id']))
            conn.commit()
            st.session_state['user_name'] = new_name
            st.success("Profile updated successfully!")
            st.rerun()
            
    st.markdown("### Change Password")
    with st.form("password_form"):
        old_pw = st.text_input("Current Password", type="password")
        new_pw = st.text_input("New Password", type="password")
        sub_pw = st.form_submit_button("Update Password")
        
        if sub_pw:
            cursor.execute("SELECT password_hash FROM users WHERE id=?", (st.session_state['user_id'],))
            current_hash = cursor.fetchone()[0]
            
            if database.check_password(old_pw, current_hash):
                new_hash = database.hash_password(new_pw)
                cursor.execute("UPDATE users SET password_hash=? WHERE id=?", (new_hash, st.session_state['user_id']))
                conn.commit()
                st.success("Password updated securely.")
            else:
                st.error("Incorrect current password.")
                
    conn.close()
