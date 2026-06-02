import pandas as pd

train = pd.read_csv("dataset/train.csv")

cols = [
    "geohash",
    "RoadType",
    "LargeVehicles",
    "Landmarks",
    "Weather"
]

for col in cols:
    print("\n" + "="*50)
    print(col)
    print("Unique Count:", train[col].nunique())
    print(train[col].value_counts(dropna=False).head(20))