# EDA/day48_pattern.py

import pandas as pd

train = pd.read_csv("../dataset/train.csv")

day48 = train[train["day"] == 48]

profile = (
    day48.groupby(["geohash", "timestamp"])["demand"]
    .mean()
    .reset_index()
)

print("Day48 rows:", len(day48))
print("Profiles:", len(profile))

print(profile.head())