import pandas as pd

# Mapping of label index to label name
label_names = {
    0: "apache2", 1: "back", 2: "buffer_overflow", 3: "ftp_write", 4: "guess_passwd",
    5: "imap", 6: "ipsweep", 7: "land", 8: "loadmodule", 9: "multihop",
    10: "nmap", 11: "perl", 12: "phf", 13: "pod", 14: "portsweep",
    15: "rootkit", 16: "satan", 17: "smurf", 18: "neptune", 19: "spy",
    20: "teardrop", 21: "normal"
}

# Load the original train.csv
df = pd.read_csv("train.csv")

# Map numeric labels to names
if df['label'].dtype != object:
    df['label'] = df['label'].map(label_names)

# Save to a new file to avoid overwriting the original just in case
df.to_csv("train_named.csv", index=False)

print("✅ Converted numeric labels to names and saved as 'train_named.csv'")
