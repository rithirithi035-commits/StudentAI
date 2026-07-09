import streamlit as st
import time

def render():
    st.title("AI Tutor Chat")
    st.write("Ask me anything about your studies!")
    
    if "messages" not in st.session_state:
        st.session_state.messages = []
        
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            
    if prompt := st.chat_input("Type your question here..."):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
            
        # Mock AI Response
        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            full_response = ""
            mock_reply = "That's a great question! Based on your study materials, here is an explanation. (This is a mock AI response in our beautiful UI)."
            
            for chunk in mock_reply.split():
                full_response += chunk + " "
                time.sleep(0.05)
                message_placeholder.markdown(full_response + "▌")
            message_placeholder.markdown(full_response)
        st.session_state.messages.append({"role": "assistant", "content": full_response})
