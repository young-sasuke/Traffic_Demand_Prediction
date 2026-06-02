import pandas as pd

train = pd.read_csv("dataset/train.csv")

print(sorted(train["timestamp"].unique())[:20])

print("\nLast 20:")
print(sorted(train["timestamp"].unique())[-20:])