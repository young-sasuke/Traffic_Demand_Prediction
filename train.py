import pandas as pd
from catboost import CatBoostRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
import joblib
import os

os.makedirs("models", exist_ok=True)

# Load data
train = pd.read_csv("dataset/train.csv")

# Missing values
train["RoadType"] = train["RoadType"].fillna("Unknown")
train["Weather"] = train["Weather"].fillna("Unknown")
train["Temperature"] = train["Temperature"].fillna(
    train["Temperature"].median()
)

# Timestamp Features
train[["hour", "minute"]] = train["timestamp"].str.split(
    ":",
    expand=True
)

train["hour"] = train["hour"].astype(int)
train["minute"] = train["minute"].astype(int)

# Drop timestamp
train.drop(columns=["timestamp"], inplace=True)

# Features and Target
X = train.drop(columns=["demand"])
y = train["demand"]

# Categorical Columns
cat_features = [
    "geohash",
    "RoadType",
    "LargeVehicles",
    "Landmarks",
    "Weather"
]

# Train Validation Split
X_train, X_valid, y_train, y_valid = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Model
model = CatBoostRegressor(
    iterations=1500,
    learning_rate=0.05,
    depth=8,
    loss_function="RMSE",
    eval_metric="R2",
    random_seed=42,
    verbose=100
)

model.fit(
    X_train,
    y_train,
    cat_features=cat_features,
    eval_set=(X_valid, y_valid),
    use_best_model=True
)

preds = model.predict(X_valid)

score = r2_score(y_valid, preds)

print(f"\nValidation R2 Score: {score:.5f}")

model.save_model("models/catboost_model.cbm")

joblib.dump(cat_features, "models/cat_features.pkl")

print("Model Saved Successfully")