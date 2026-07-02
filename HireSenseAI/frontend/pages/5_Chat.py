import streamlit as st
import requests
from frontend.components.theme import apply_theme, hero, chips

API_URL = "http://localhost:8000/api"

st.set_page_config(page_title="Chat", page_icon="💬", layout="centered")
apply_theme()
hero("Chat with Resumes (RAG)", "Ask natural questions across the candidate pool and get targeted responses.")

st.markdown('<div class="hs-card">', unsafe_allow_html=True)
chips(["Search the pool", "Find skills fast", "Ask follow-ups"])
st.write("Ask questions across your entire candidate pool! For example: 'Who has the most experience with Python?'")
st.markdown('</div>', unsafe_allow_html=True)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("Ask a question..."):
    # Display user message in chat message container
    st.chat_message("user").markdown(prompt)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.spinner("Searching candidate pool..."):
        response = requests.post(f"{API_URL}/chat/", json={"query": prompt})
        
        if response.status_code == 200:
            data = response.json()
            reply = data.get("response", "No response.")
            source = data.get("source", None)
            
            if source:
                reply += f"\n\n*(Source: {source})*"
        else:
            reply = "Error connecting to the chat API."
            
    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        st.markdown(reply)
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": reply})
