import streamlit as st
import database
from utils.groq_api import chatbot_reply
from utils.ui import render_native_card

def show():
    st.title("Support & Help Center")
    
    tab1, tab2, tab3 = st.tabs(["FAQ", "Contact Us", "AI Assistant"])
    
    with tab1:
        st.subheader("Frequently Asked Questions")
        # In a real app, fetch from DB
        with st.expander("How does the recommendation system work?"):
            st.write("We use advanced AI (Groq API) to analyze your goals and suggest the best learning paths tailored for you.")
        with st.expander("How do I change my password?"):
            st.write("Go to your Profile page and you will find an option to update your password.")
            
    with tab2:
        st.subheader("Contact Admin")
        with st.form("contact_form"):
            subject = st.text_input("Issue Subject")
            message = st.text_area("Detailed Message")
            submitted = st.form_submit_button("Submit Ticket")
            
            if submitted:
                if len(subject) > 0 and len(message) > 0:
                    conn = database.get_connection()
                    cursor = conn.cursor()
                    cursor.execute(
                        "INSERT INTO support_tickets (user_id, subject, message) VALUES (?, ?, ?)",
                        (st.session_state['user_id'], subject, message)
                    )
                    conn.commit()
                    conn.close()
                    st.success("Your ticket has been submitted. An admin will get back to you soon!")
                else:
                    st.error("Please fill in both fields.")
                    
    with tab3:
        st.subheader("Chat with AI Support")
        
        # Initialize chat history
        if "messages" not in st.session_state:
            st.session_state.messages = []

        # Display chat messages from history on app rerun
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
                
        # Accept user input
        if prompt := st.chat_input("How can I help you today?"):
            # Add user message to chat history
            st.session_state.messages.append({"role": "user", "content": prompt})
            # Display user message in chat message container
            with st.chat_message("user"):
                st.markdown(prompt)
                
            # Simulate chatbot response
            response = chatbot_reply(prompt)
            with st.chat_message("assistant"):
                st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})
