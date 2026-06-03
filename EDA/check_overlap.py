# check_overlap.py

import pandas as pd

train = pd.read_csv("../dataset/train.csv")
test = pd.read_csv("../dataset/test.csv")

day48 = train[train["day"] == 48]

geo_time_pairs = set(
    zip(
        day48["geohash"],
        day48["timestamp"]
    )
)

test_pairs = set(
    zip(
        test["geohash"],
        test["timestamp"]
    )
)

common = geo_time_pairs.intersection(test_pairs)

print("Day48 pairs:", len(geo_time_pairs))
print("Test pairs:", len(test_pairs))
print("Common pairs:", len(common))