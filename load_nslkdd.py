import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

# Load the NSL-KDD dataset
train_path = "KDDTrain+.txt"
test_path = "KDDTest+.txt"

# Define column names (42 features + label + difficulty_level = 44 columns)
columns = [
    "duration", "protocol_type", "service", "flag", "src_bytes", "dst_bytes", "land",
    "wrong_fragment", "urgent", "hot", "num_failed_logins", "logged_in", "num_compromised",
    "root_shell", "su_attempted", "num_root", "num_file_creations", "num_shells",
    "num_access_files", "num_outbound_cmds", "is_host_login", "is_guest_login", "count",
    "srv_count", "serror_rate", "srv_serror_rate", "rerror_rate", "srv_rerror_rate",
    "same_srv_rate", "diff_srv_rate", "srv_diff_host_rate", "dst_host_count",
    "dst_host_srv_count", "dst_host_same_srv_rate", "dst_host_diff_srv_rate",
    "dst_host_same_src_port_rate", "dst_host_srv_diff_host_rate", "dst_host_serror_rate",
    "dst_host_srv_serror_rate", "dst_host_rerror_rate", "dst_host_srv_rerror_rate",
    "label", "difficulty_level"
]

# Read data
train_df = pd.read_csv(train_path, names=columns)
test_df = pd.read_csv(test_path, names=columns)

# Combine for consistent preprocessing
combined_df = pd.concat([train_df, test_df], axis=0)

# Drop 'difficulty_level'
combined_df.drop(columns=["difficulty_level"], inplace=True)

# Encode categorical features
for col in ["protocol_type", "service", "flag"]:
    le = LabelEncoder()
    combined_df[col] = le.fit_transform(combined_df[col])
    print(f"Encoded '{col}' classes: {le.classes_}")

# Split back into train and test sets
train_df = combined_df.iloc[:len(train_df), :].copy()
test_df = combined_df.iloc[len(train_df):, :].copy()

# Optional: Check for missing values
print("Missing values in training data:\n", train_df.isnull().sum())
print("Missing values in test data:\n", test_df.isnull().sum())

# Optional: Preview
print("First few rows of training data:\n", train_df.head())

# Split into X and y
X_train = train_df.drop(columns=["label"])
y_train = train_df["label"]

X_test = test_df.drop(columns=["label"])
y_test = test_df["label"]

# Save processed data
X_train.to_csv("X_train.csv", index=False)
y_train.to_csv("y_train.csv", index=False)
X_test.to_csv("X_test.csv", index=False)
y_test.to_csv("y_test.csv", index=False)

print("✅ Data preprocessing complete. Files saved: X_train.csv, X_test.csv, y_train.csv, y_test.csv")
