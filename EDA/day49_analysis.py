import pandas as pd

train = pd.read_csv("../dataset/train.csv")
test = pd.read_csv("../dataset/test.csv")

train49 = train[train["day"] == 49]

print("Train day 49 rows:", len(train49))
print("Test rows:", len(test))

print("\nTrain day49 geohashes:", train49["geohash"].nunique())
print("Test geohashes:", test["geohash"].nunique())

common = set(train49["geohash"]).intersection(set(test["geohash"]))
print("Common geohashes:", len(common))

print("\nTimestamp count in train49:")
print(train49["timestamp"].nunique())

print("\nTimestamp count in test:")
print(test["timestamp"].nunique())