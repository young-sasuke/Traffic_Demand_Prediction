import pandas as pd
from catboost import CatBoostRegressor
import joblib
import os

os.makedirs("outputs", exist_ok=True)

# Load test data
test = pd.read_csv("dataset/test.csv")

# Store index for submission
submission_index = test["Index"]

# Missing values
test["RoadType"] = test["RoadType"].fillna("Unknown")
test["Weather"] = test["Weather"].fillna("Unknown")
test["Temperature"] = test["Temperature"].fillna(
    test["Temperature"].median()
)

# Timestamp features
test[["hour", "minute"]] = test["timestamp"].str.split(
    ":",
    expand=True
)

test["hour"] = test["hour"].astype(int)
test["minute"] = test["minute"].astype(int)

# Drop timestamp
test.drop(columns=["timestamp"], inplace=True)

# Load model
model = CatBoostRegressor()
model.load_model("models/catboost_model.cbm")

# Predict
predictions = model.predict(test)
predictions = predictions.clip(0, 1)

# Submission
submission = pd.DataFrame({
    "Index": submission_index,
    "demand": predictions
})

submission.to_csv(
    "outputs/submission.csv",
    index=False
)

print("Submission file created successfully")
print(submission.head())