import streamlit as st

def render():
    st.title("Quiz Generator")
    st.write("Generate a quick quiz to test your knowledge.")
    
    topic = st.text_input("Enter a topic (e.g., 'Photosynthesis', 'World War II')")
    difficulty = st.selectbox("Select Difficulty", ["Easy", "Medium", "Hard"])
    
    if st.button("Generate Quiz"):
        if topic:
            st.success(f"Generated a {difficulty} quiz for '{topic}'!")
            
            st.markdown("### Question 1")
            st.write(f"What is the most important concept in {topic}?")
            ans1 = st.radio("Select an option:", ["Option A", "Option B", "Option C", "Option D"], key="q1")
            
            st.markdown("### Question 2")
            st.write(f"How does {topic} affect modern applications?")
            ans2 = st.radio("Select an option:", ["Option A", "Option B", "Option C", "Option D"], key="q2")
            
            if st.button("Submit Answers"):
                st.balloons()
                st.success("You scored 100%! Great job.")
        else:
            st.warning("Please enter a topic first.")
