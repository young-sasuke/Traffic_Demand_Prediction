# EDA/timestamp_overlap.py

import pandas as pd

train = pd.read_csv("../dataset/train.csv")
test = pd.read_csv("../dataset/test.csv")

train49 = train[train["day"] == 49]

train_times = sorted(train49["timestamp"].unique())
test_times = sorted(test["timestamp"].unique())

print("TRAIN DAY49 TIMESTAMPS")
print(train_times)

print("\nTEST TIMESTAMPS")
print(test_times)

print("\nCOMMON")
print(sorted(set(train_times) & set(test_times)))

print("\nONLY IN TEST")
print(sorted(set(test_times) - set(train_times)))