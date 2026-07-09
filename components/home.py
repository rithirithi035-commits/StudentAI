import streamlit as st

def render():
    st.title("Welcome to your AI Study Assistant 🎓")
    st.markdown("""
    Your ultimate companion for academic success. Harness the power of AI to learn faster, 
    understand better, and track your progress effortlessly.
    """)
    
    # 4 KPI Cards
    st.markdown("### Overview")
    kpi1, kpi2, kpi3, kpi4 = st.columns(4)
    with kpi1:
        st.markdown('<div class="kpi-card"><h3>📚 Subjects</h3><h2>4</h2></div>', unsafe_allow_html=True)
    with kpi2:
        st.markdown('<div class="kpi-card"><h3>📝 Quizzes Completed</h3><h2>12</h2></div>', unsafe_allow_html=True)
    with kpi3:
        st.markdown('<div class="kpi-card"><h3>🎯 Accuracy</h3><h2>85%</h2></div>', unsafe_allow_html=True)
    with kpi4:
        st.markdown('<div class="kpi-card"><h3>🔥 Study Streak</h3><h2>7 Days</h2></div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🤖 AI Chat")
        st.write("Get 24/7 help with any subject. Ask questions, clarify concepts, and get instant explanations.")
        if st.button("Go to AI Chat", use_container_width=True):
            st.session_state.current_page = "🤖 AI Chat"
            st.rerun()
            
        st.markdown("### 📝 Notes Summarizer")
        st.write("Turn long lectures into bite-sized, easy-to-digest summaries in seconds.")
        if st.button("Go to Notes Summarizer", use_container_width=True):
            st.session_state.current_page = "📝 Notes Summarizer"
            st.rerun()
            
    with col2:
        st.markdown("### ✍️ Quiz Generator")
        st.write("Test your knowledge instantly. Generate custom quizzes based on your study materials.")
        if st.button("Go to Quiz Generator", use_container_width=True):
            st.session_state.current_page = "✍️ Quiz Generator"
            st.rerun()
            
        st.markdown("### 📈 Progress Analytics")
        st.write("Visualize your growth. Track your study hours, quiz scores, and subject mastery over time.")
        if st.button("Go to Analytics", use_container_width=True):
            st.session_state.current_page = "📈 Analytics"
            st.rerun()
