# Importing required libraries
import streamlit as st
import pandas as pd

# Setting page configuration for dashboard
st.set_page_config(page_title="AI-Driven Fitness Analytics", layout="wide")

# Displaying dashboard title
st.title("AI-Driven Fitness Analytics")

# Loading workout dataset
data = pd.read_csv("workout_dataset.csv")

# Displaying key performance indicators
st.subheader("Key Performance Indicators")

# Creating columns for KPI display
col1, col2, col3 = st.columns(3)

# Displaying total number of workouts
col1.metric("Total Workouts", len(data))

# Displaying average calories burned
col2.metric("Average Calories Burned", round(data["calories"].mean(), 2))

# Displaying average workout duration
col3.metric("Average Duration (minutes)", round(data["duration"].mean(), 2))

# Displaying activity-wise workout distribution
st.subheader("Workout Distribution by Activity")
st.bar_chart(data["activity"].value_counts())

# Displaying relationship between duration and calories
st.subheader("Calories Burned vs Workout Duration")
st.scatter_chart(data[["duration", "calories"]])

# Calculating average distance covered per activity
st.subheader("Average Distance Covered per Activity")
avg_distance = data.groupby("activity")["distance"].mean()

# Plotting average distance per activity
st.bar_chart(avg_distance)
