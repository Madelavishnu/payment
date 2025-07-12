'''import google.generativeai as genai

API_KEY  ="AIzaSyDgmz4yaThd2pHK4K3A9AE5Lf78MRfWexE"
genai.configure(api_key = API_KEY)

model = genai.GenerativeModel('gemini-1.5-flash')

chat = model.start_chat(history=[])

def chat():
    print("🤖 Gemini Chatbot (type 'exit' to stop)")
    conversation = model.start_chat()

    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Goodbye! 👋")
            break

        response = conversation.send_message(user_input)
        print("Gemini:", response.text)

# Run chatbot
chat()
'''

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
