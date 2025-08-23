import pandas as pd

df = pd.read_csv("train.csv")
print("Unique labels in train.csv:\n", df['label'].unique())
