# Importing required libraries
from fastapi import FastAPI
import pandas as pd

# Initialising FastAPI application
app = FastAPI(title="FitLife Workout Analytics API")

# Loading workout dataset
data = pd.read_csv("workout_dataset.csv")

@app.get("/activity-summary")
def activity_summary():
    # Calculating total workouts and average calories per activity
    summary = data.groupby("activity").agg(
        total_workouts=("activity", "count"),
        avg_calories=("calories", "mean"),
        avg_duration=("duration", "mean")
    ).reset_index()

    return summary.to_dict(orient="records")

@app.get("/intensity-analysis")
def intensity_analysis():
    # Returning duration and calories relationship
    return data[["duration", "calories", "activity"]].to_dict(orient="records")

@app.get("/anomaly-detection")
def anomaly_detection():
    # Identifying high intensity workouts
    anomalies = data[(data["calories"] > 800) | (data["duration"] > 90)]
    return anomalies.to_dict(orient="records")
