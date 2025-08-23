import pandas as pd

# Label index to name mapping
label_names = {
    0: "apache2", 1: "back", 2: "buffer_overflow", 3: "ftp_write", 4: "guess_passwd",
    5: "imap", 6: "ipsweep", 7: "land", 8: "loadmodule", 9: "multihop",
    10: "nmap", 11: "perl", 12: "phf", 13: "pod", 14: "portsweep",
    15: "rootkit", 16: "satan", 17: "smurf", 18: "neptune", 19: "spy",
    20: "teardrop", 21: "normal"
}

# Load test.csv
df = pd.read_csv("test.csv")

# Convert numeric labels to names
if df['label'].dtype != object:
    df['label'] = df['label'].map(label_names)

# Save to test_named.csv
df.to_csv("test_named.csv", index=False)

print("✅ test.csv converted to test_named.csv with human-readable labels.")
