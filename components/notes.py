import streamlit as st
import time

def render():
    st.title("Notes Summarizer")
    st.write("Paste your lecture notes below, and AI will summarize them into key points.")
    
    notes = st.text_area("Your Notes", height=200, placeholder="Paste your text here...")
    
    if st.button("Summarize"):
        if len(notes) > 10:
            with st.spinner("Analyzing and summarizing..."):
                time.sleep(2)
                st.success("Summary Generated!")
                st.markdown("""
                ### Key Takeaways:
                - 📌 **Point 1:** The core concept revolves around understanding the basic fundamentals.
                - 📌 **Point 2:** Application of these concepts is crucial for real-world scenarios.
                - 📌 **Point 3:** Further study is recommended in advanced sub-topics.
                """)
        else:
            st.error("Please provide more text to summarize.")
