# app.py
import streamlit as st
from chatbot_engine import get_best_response

st.set_page_config(page_title="FAQ Chatbot", page_icon="🤖")
st.title("🤖 Customer Support FAQ Chatbot")
st.write("Ask me anything about our shipping, returns, or payment methods!")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! How can I help you today?"}
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if user_input := st.chat_input("Type your question here..."):
    with st.chat_message("user"):
        st.markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    bot_response = get_best_response(user_input)
    
    with st.chat_message("assistant"):
        st.markdown(bot_response)
    st.session_state.messages.append({"role": "assistant", "content": bot_response})