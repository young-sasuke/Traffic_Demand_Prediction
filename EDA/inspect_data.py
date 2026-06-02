import pandas as pd

train = pd.read_csv("dataset/train.csv")
test = pd.read_csv("dataset/test.csv")

print("TRAIN SHAPE")
print(train.shape)

print("\nTEST SHAPE")
print(test.shape)

print("\nCOLUMNS")
print(train.columns)

print("\nDATA TYPES")
print(train.dtypes)

print("\nMISSING VALUES")
print(train.isnull().sum())

print("\nFIRST 5 ROWS")
print(train.head())