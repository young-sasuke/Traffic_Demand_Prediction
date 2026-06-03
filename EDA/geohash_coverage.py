# EDA/geohash_coverage.py

import pandas as pd

train = pd.read_csv("../dataset/train.csv")

day48 = train[train["day"] == 48]

coverage = day48.groupby("geohash")["timestamp"].nunique()

print(coverage.describe())
print("\nFull 96 timestamps:")
print((coverage == 96).sum())