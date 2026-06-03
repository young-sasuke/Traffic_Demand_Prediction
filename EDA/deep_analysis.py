import pandas as pd

train = pd.read_csv("../dataset/train.csv")
test = pd.read_csv("../dataset/test.csv")

print("Train shape:", train.shape)
print("Test shape:", test.shape)

print("\nTrain geohashes:", train["geohash"].nunique())
print("Test geohashes:", test["geohash"].nunique())

common = set(train["geohash"]).intersection(set(test["geohash"]))
print("Common geohashes:", len(common))

print("\nDay range:")
print("Train:", train["day"].min(), "to", train["day"].max())
print("Test :", test["day"].min(), "to", test["day"].max())

print("\nRows per geohash:")
print(train.groupby("geohash").size().describe())

print("\nRows per day:")
print(train.groupby("day").size().head(20))

print("\nUnique days:")
print(train["day"].nunique())