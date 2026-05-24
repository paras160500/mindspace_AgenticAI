import streamlit as st 
import requests 

st.set_page_config(page_title="AI Mental Health" , layout = "wide")
st.title("Mind Space - AI Mental Health Therapist")

BACK_END_URL = "http://localhost:8000/ask"

# Initialise the Chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# Chat Input 
user_input = st.chat_input("Whats on you mind today")
if user_input:
    # Append User message
    st.session_state.chat_history.append({"role" : "user" , "content" : user_input})

    # AI Agent
    fixed_dummy_response = requests.post(BACK_END_URL , json = {"message" : user_input})
    st.session_state.chat_history.append({"role" : "assistant" , "content" : fixed_dummy_response.json()})
    


# Show messages from backend 
for msg in st.session_state.chat_history:
    with st.chat_message(msg['role']):
        st.write(msg['content'])