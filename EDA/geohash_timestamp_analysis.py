import pandas as pd

train = pd.read_csv("../dataset/train.csv")

grouped = (
    train.groupby(["geohash", "timestamp"])["demand"]
    .agg(["count", "mean", "std"])
    .reset_index()
)

print(grouped.head())

print("\nAverage STD:")
print(grouped["std"].mean())

print("\nMedian STD:")
print(grouped["std"].median())

print("\nRows:")
print(len(grouped))