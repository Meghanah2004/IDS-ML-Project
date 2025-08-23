import sys
import pandas as pd
import joblib
import json

if len(sys.argv) < 2:
    print("Usage: python run_predictions.py <new_data.csv> [output_file.csv]")
    sys.exit(1)

input_file = sys.argv[1]
output_file = sys.argv[2] if len(sys.argv) > 2 else "predictions_output.csv"

# Load model components
clf = joblib.load("ids_model.pkl")
label_encoder = joblib.load("label_encoder.pkl")
with open("feature_columns.json", "r") as f:
    feature_columns = json.load(f)

# Load new data
new_data = pd.read_csv(input_file)

# Preprocess: numeric
if 'duration' in new_data.columns:
    new_data['duration'] = pd.to_numeric(new_data['duration'], errors='coerce').fillna(0)
for col in ['src_bytes', 'dst_bytes']:
    if col in new_data.columns:
        new_data[col] = pd.to_numeric(new_data[col], errors='coerce').fillna(0)

# Preprocess: categorical
categorical_cols = ['protocol_type', 'service', 'flag']
new_data = pd.get_dummies(new_data, columns=[col for col in categorical_cols if col in new_data.columns])

# Align to training columns
new_data = new_data.reindex(columns=feature_columns, fill_value=0)

# Predict and decode
predictions = clf.predict(new_data)
decoded_predictions = label_encoder.inverse_transform(predictions)

#DEBUG
print("Raw prediction values:", predictions)
print("Decoded labels:", decoded_predictions)

# Save and print
new_data['prediction'] = decoded_predictions
print("🔍 Predictions:")
print(new_data[['prediction']])

new_data.to_csv(output_file, index=False)
print(f"✅ Predictions saved to {output_file}")
