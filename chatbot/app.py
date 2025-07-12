

import streamlit as st
import google.generativeai as genai

# Page configuration
st.set_page_config(page_title="Gemini Chatbot", page_icon="🤖")

# Sidebar input for API key
api_key = st.sidebar.text_input("Enter your Gemini API Key", type="password")

# Initialize chatbot session
if api_key:
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-1.5-flash")

        if "conversation" not in st.session_state:
            st.session_state.conversation = model.start_chat()

        st.title("🤖 Gemini Chatbot")
        user_input = st.text_input("You:", key="input")

        if st.button("Send") and user_input:
            response = st.session_state.conversation.send_message(user_input)
            st.markdown(f"**Gemini**: {response.text}")
    except Exception as e:
        st.error(f"Error: {e}")
else:
    st.warning("🔐 Please enter your Gemini API key to start chatting.")
