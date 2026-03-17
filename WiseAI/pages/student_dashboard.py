import streamlit as st
import database
from utils.groq_api import get_recommendations
from utils.ui import render_native_card

def show():
    st.title("Student Dashboard")
    st.write(f"Welcome to your learning journey, {st.session_state.get('user_name')}!")
    
    st.markdown("### 📈 Ongoing Progress")
    
    # Mock Progress
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="Courses Enrolled", value="3", delta="1 this week")
    with col2:
        st.metric(label="Hours Watched", value="12", delta="2.5 hours")
        
    st.markdown("### 📚 Continue Watching")
    
    # Render native cards for courses
    render_native_card(
        title="Python for Beginners",
        content="Fundamentals of Python, Data structures, and Algorithms. <br> <b>Progress: 60%</b>",
        action_text="Resume Video",
        action_key="resume_python"
    )
    
    st.markdown("### ✨ Smart Recommendations")
    st.write("Based on your interests and goals:")
    
    recs = get_recommendations("Learn Data Science")
    for idx, rec in enumerate(recs):
        render_native_card(
            title=f"{rec['title']} ({rec['type']})",
            content=f"Recommended resource for your journey.",
            action_text="Enroll Now",
            action_key=f"enroll_{idx}"
        )
