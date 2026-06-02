import pandas as pd

train = pd.read_csv("dataset/train.csv")

print(train["timestamp"].head(20))

print("\nUnique Timestamp Count:")
print(train["timestamp"].nunique())
