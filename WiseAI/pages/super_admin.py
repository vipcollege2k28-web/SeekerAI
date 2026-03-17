import streamlit as st
import database
import pandas as pd

def show():
    st.title("Super Admin Management")
    st.write("Manage platform administrators.")
    
    tab1, tab2 = st.tabs(["View Admins", "Create New Admin"])
    
    with tab1:
        st.subheader("Current Admins")
        conn = database.get_connection()
        query = "SELECT id, name, email, created_at FROM users WHERE role='admin'"
        df = pd.read_sql_query(query, conn)
        st.dataframe(df, use_container_width=True)
        
        st.markdown("#### Revoke Access")
        admin_id = st.number_input("Admin ID to revoke", min_value=1, step=1)
        if st.button("Revoke Admin Role"):
            cursor = conn.cursor()
            cursor.execute("UPDATE users SET role='student' WHERE id=?", (admin_id,))
            conn.commit()
            st.success(f"Admin privileges revoked for ID {admin_id}.")
            st.rerun()
            
    with tab2:
        st.subheader("Register New Admin")
        with st.form("new_admin_form"):
            new_name = st.text_input("Name")
            new_email = st.text_input("Email")
            new_pass = st.text_input("Temporary Password", type="password")
            
            sub = st.form_submit_button("Register Admin")
            if sub:
                cursor = conn.cursor()
                try:
                    cursor.execute(
                        "INSERT INTO users (name, email, password_hash, role) VALUES (?, ?, ?, 'admin')",
                        (new_name, new_email, database.hash_password(new_pass))
                    )
                    conn.commit()
                    st.success(f"Admin {new_name} registered successfully!")
                except Exception as e:
                    st.error(f"Error: Could not register. Email might already exist.")
                    
        conn.close()
