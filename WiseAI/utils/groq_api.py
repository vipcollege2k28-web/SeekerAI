import os

# NOTE: Since the Groq API key is required, we use a mock for demonstration
# until an API key is provided in Streamlit secrets or environment.

def get_groq_client():
    # import groq
    # return groq.Groq(api_key=os.environ.get("GROQ_API_KEY"))
    pass

def get_recommendations(user_goals):
    """Mock implementation for AI Resource Recommendations"""
    # In a real app, call Groq API with a prompt containing `user_goals`
    # response = client.chat.completions.create(...)
    return [
        {"title": "Python for Data Science", "type": "Video", "url": "#"},
        {"title": "Machine Learning Crash Course", "type": "Article", "url": "#"},
        {"title": "Streamlit App Development", "type": "Course", "url": "#"}
    ]

def chatbot_reply(query):
    """Mock implementation for Chatbot"""
    # response = client.chat.completions.create(...)
    return f"AI Response to: '{query}'. Provide detailed tech help here."
