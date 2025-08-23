import pandas as pd

df = pd.read_csv("train.csv")

print("🔍 First 10 unique labels:")
print(df['label'].unique()[:10])
print("\n👀 Label data type:", df['label'].dtype)
 