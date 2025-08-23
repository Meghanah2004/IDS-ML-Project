import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import classification_report
import joblib
import json

# Step 1: Load datasets
train_df = pd.read_csv("train_named.csv")
test_df = pd.read_csv("test_named.csv")

# Step 2: Mark train/test rows
train_df['is_train'] = 1
test_df['is_train'] = 0

# Step 3: Combine for consistent encoding
full_df = pd.concat([train_df, test_df], ignore_index=True)

# Step 4: Convert string-based numeric columns
full_df['duration'] = pd.to_numeric(full_df['duration'], errors='coerce')
full_df = full_df.assign(duration=full_df['duration'].fillna(full_df['duration'].median()))

for col in ['src_bytes', 'dst_bytes']:
    if col in full_df.columns:
        full_df[col] = pd.to_numeric(full_df[col], errors='coerce')
        full_df[col] = full_df[col].fillna(0)

# Step 5: One-hot encode categorical columns
categorical_cols = ['protocol_type', 'service', 'flag', 'dst_host_srv_rerror_rate']
existing_cats = [col for col in categorical_cols if col in full_df.columns]
full_df = pd.get_dummies(full_df, columns=existing_cats)

# Step 6: Split back into train/test
train_df = full_df[full_df['is_train'] == 1].drop(columns=['is_train'])
test_df = full_df[full_df['is_train'] == 0].drop(columns=['is_train'])

# Step 7: Encode target labels
label_encoder = LabelEncoder()
train_df['label'] = label_encoder.fit_transform(train_df['label'])
test_df['label'] = label_encoder.transform(test_df['label'])

# Step 8: Split features and labels
X_train = train_df.drop(columns=['label'])
y_train = train_df['label']
X_test = test_df.drop(columns=['label'])
y_test = test_df['label']

# Step 9: Train model
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)

# Step 10: Evaluate model
y_pred = clf.predict(X_test)
print("\nClassification Report:\n")
print(classification_report(y_test, y_pred, target_names=[str(c) for c in label_encoder.classes_]))

# Step 11: Save model, encoder, and feature columns
joblib.dump(clf, 'ids_model.pkl')
joblib.dump(label_encoder, 'label_encoder.pkl')

# ✅ FIXED: Use correct variable name
with open('feature_columns.json', 'w') as f:
    json.dump(list(X_train.columns), f)

print("✅ Model, label encoder, and feature columns saved successfully.")
