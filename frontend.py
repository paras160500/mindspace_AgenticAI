import streamlit as st 

st.set_page_config(page_title="AI Mental Health" , layout = "wide")
st.title("Mind Space - AI Mental Health Therapist")

# Initialise the Chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# Chat Input 
user_input = st.chat_input("Whats on you mind today")
if user_input:
    st.session_state.chat_history.append({"role" : "user" , "content" : user_input})

    fixed_dummy_response = "I m here and its okay to feel that way i am here to help you out you can chat with me if you like to."
    st.session_state.chat_history.append({"role" : "assistant" , "content" : fixed_dummy_response})


# Show messages from backend 
for msg in st.session_state.chat_history:
    with st.chat_message(msg['role']):
        st.write(msg['content'])