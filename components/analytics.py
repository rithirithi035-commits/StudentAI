import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

def render():
    st.title("Student Progress Analytics")
    st.write("Track your performance and study habits.")
    
    # Dummy data
    dates = pd.date_range(end=pd.Timestamp.now(), periods=30)
    study_hours = np.random.normal(loc=3, scale=1, size=30).clip(min=0)
    quiz_scores = np.linspace(60, 95, 30) + np.random.normal(scale=5, size=30)
    quiz_scores = quiz_scores.clip(min=0, max=100)
    
    df = pd.DataFrame({
        'Date': dates,
        'Study Hours': study_hours,
        'Quiz Scores': quiz_scores
    })
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="Average Study Hours", value=f"{study_hours.mean():.1f} hrs/day", delta="0.5 hrs")
    with col2:
        st.metric(label="Average Quiz Score", value=f"{quiz_scores.mean():.1f}%", delta="3.2%")
        
    st.subheader("Study Hours over the Last 30 Days")
    fig_hours = px.line(df, x='Date', y='Study Hours', template="plotly_dark")
    fig_hours.update_traces(line_color='#00C9FF')
    st.plotly_chart(fig_hours, use_container_width=True)
    
    st.subheader("Quiz Scores over the Last 30 Days")
    fig_scores = px.line(df, x='Date', y='Quiz Scores', template="plotly_dark")
    fig_scores.update_traces(line_color='#92FE9D')
    st.plotly_chart(fig_scores, use_container_width=True)
