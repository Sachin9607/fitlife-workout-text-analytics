# Importing required libraries
import pandas as pd
from multiprocessing import Pool

# Defining function for processing workout rows
def processing_workout(row):
    # Calculating calories burned per minute
    if row["duration"] > 0:
        return row["calories"] / row["duration"]
    else:
        return 0

if __name__ == "__main__":
    # Loading workout dataset
    data = pd.read_csv("workout_dataset.csv")

    # Converting dataframe rows to dictionary records
    records = data.to_dict(orient="records")

    # Applying parallel processing
    with Pool(processes=4) as pool:
        results = pool.map(processing_workout, records)

    # Adding results back to dataframe
    data["calories_per_minute"] = results

    # Displaying sample output
    print(data.head())
