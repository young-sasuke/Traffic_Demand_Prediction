import pandas as pd

train = pd.read_csv("dataset/train.csv")

train[["hour", "minute"]] = train["timestamp"].str.split(":", expand=True)

train["hour"] = train["hour"].astype(int)

result = train.groupby("hour")["demand"].mean()

print(result)