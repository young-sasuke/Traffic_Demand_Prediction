import pandas as pd

train = pd.read_csv("dataset/train.csv")

print("Demand Statistics")
print(train["demand"].describe())

print("\nLowest Values")
print(train["demand"].nsmallest(10))

print("\nHighest Values")
print(train["demand"].nlargest(10))