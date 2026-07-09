import streamlit as st
import os
from components import home, chat, quiz, notes, analytics

# Set page config
st.set_page_config(page_title="AI Study Assistant", page_icon="🎓", layout="wide")

# Load custom CSS
def load_css():
    css_path = os.path.join(os.path.dirname(__file__), 'assets', 'style.css')
    if os.path.exists(css_path):
        with open(css_path, 'r') as f:
            st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

load_css()

# Session State for Routing
if 'current_page' not in st.session_state:
    st.session_state.current_page = "🏠 Home"

# Sidebar Navigation
st.sidebar.title("Navigation")
st.sidebar.markdown("---")

# Navigation Options
nav_options = ["🏠 Home", "🤖 AI Chat", "✍️ Quiz Generator", "📝 Notes Summarizer", "📈 Analytics"]

# Update session state if sidebar is changed directly
selected_page = st.sidebar.radio("Go to", nav_options, index=nav_options.index(st.session_state.current_page), key="nav_radio")
if selected_page != st.session_state.current_page:
    st.session_state.current_page = selected_page
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.info("Developed with ❤️ using Streamlit & AI")

# Routing
if st.session_state.current_page == "🏠 Home":
    home.render()
elif st.session_state.current_page == "🤖 AI Chat":
    chat.render()
elif st.session_state.current_page == "✍️ Quiz Generator":
    quiz.render()
elif st.session_state.current_page == "📝 Notes Summarizer":
    notes.render()
elif st.session_state.current_page == "📈 Analytics":
    analytics.render()

# Professional Footer
st.markdown("""
    <div class="footer">
        Made by Rithish Kumar | Powered by Gemini AI
    </div>
""", unsafe_allow_html=True)
