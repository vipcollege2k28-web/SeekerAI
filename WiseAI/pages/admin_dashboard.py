import streamlit as st
import database
import pandas as pd
from utils.ui import render_native_card

def show():
    st.title("Admin Dashboard")
    
    tab1, tab2, tab3 = st.tabs(["User Management", "Analytics & Reports", "Chats"])
    
    with tab1:
        st.subheader("Manage Students")
        conn = database.get_connection()
        query = "SELECT id, name, email, role, is_blocked, created_at FROM users WHERE role='student'"
        df = pd.read_sql_query(query, conn)
        
        st.dataframe(df, use_container_width=True)
        
        st.markdown("#### Actions")
        col1, col2 = st.columns(2)
        with col1:
            user_id = st.number_input("User ID to manage", min_value=1, step=1)
            action = st.radio("Action", ["Block", "Unblock"])
            if st.button("Apply Action"):
                cursor = conn.cursor()
                val = 1 if action == "Block" else 0
                cursor.execute("UPDATE users SET is_blocked=? WHERE id=?", (val, user_id))
                conn.commit()
                st.success(f"User {user_id} {action.lower()}ed successfully.")
                st.rerun()
        conn.close()

    with tab2:
        st.subheader("Daily / Monthly Report")
        # Mock analytics
        st.bar_chart({"Monday": 10, "Tuesday": 15, "Wednesday": 12, "Thursday": 25, "Friday": 20})
        st.write("Monthly active students: **142**")
        st.write("Hours of content consumed this week: **310 hrs**")
        
    with tab3:
        st.subheader("Student Chats")
        st.warning("Chat integration pending via Groq/Websockets.")
        render_native_card("Student: Alex", "Can you help me with Python Lists?", action_text="Reply")
