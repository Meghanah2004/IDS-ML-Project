from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import joblib
import json
import os
import fitz  # PyMuPDF
import tempfile
import traceback

app = Flask(__name__)
CORS(app, resources={r"/predict": {"origins": "http://localhost:3000"}})

# Load model and feature columns
clf = joblib.load("ids_model.pkl")
with open("feature_columns.json", "r") as f:
    feature_columns = json.load(f)

label_names = {
    0: "apache2", 1: "back", 2: "buffer_overflow", 3: "ftp_write", 4: "guess_passwd",
    5: "imap", 6: "ipsweep", 7: "land", 8: "loadmodule", 9: "multihop",
    10: "nmap", 11: "perl", 12: "phf", 13: "pod", 14: "portsweep",
    15: "rootkit", 16: "satan", 17: "smurf", 18: "neptune", 19: "spy",
    20: "teardrop", 21: "normal"
}

def extract_text_from_pdf(file_path):
    try:
        doc = fitz.open(file_path)
        text = ""
        for page in doc:
            text += page.get_text()
        return text
    except Exception as e:
        print("🔴 Error extracting text from PDF:", str(e))
        return ""

def parse_pdf_to_dataframe(text):
    print("Extracted text (first 300 chars):", text[:300])
    # Replace this dummy data with real parsing if possible
    return pd.DataFrame([{
        'duration': 0,
        'protocol_type': 'tcp',
        'service': 'http',
        'flag': 'SF',
        'src_bytes': 100,
        'dst_bytes': 200
    }])

@app.route('/predict', methods=['POST'])
def predict():
    print("📥 Received a prediction request.")

    if 'file' not in request.files:
        print("❌ No file found in request.")
        return jsonify({'error': 'No file uploaded'}), 400

    uploaded_file = request.files['file']
    if uploaded_file.filename == '':
        print("❌ File has no name.")
        return jsonify({'error': 'No selected file'}), 400

    filename = uploaded_file.filename.lower()
    print(f"📄 Uploaded file: {filename}")

    try:
        # Read file based on extension
        if filename.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
        elif filename.endswith('.pdf'):
            with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp:
                uploaded_file.save(tmp.name)
                text = extract_text_from_pdf(tmp.name)
                df = parse_pdf_to_dataframe(text)
                os.remove(tmp.name)
        else:
            return jsonify({'error': 'Unsupported file format'}), 400

        print("✅ DataFrame before processing:")
        print(df.head())

        # Basic preprocessing
        if 'duration' in df.columns:
            df['duration'] = pd.to_numeric(df['duration'], errors='coerce').fillna(0)

        for col in ['src_bytes', 'dst_bytes']:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)

        # Encode categorical variables
        cat_cols = ['protocol_type', 'service', 'flag']
        df = pd.get_dummies(df, columns=[c for c in cat_cols if c in df.columns])

        # Match model features
        df = df.reindex(columns=feature_columns, fill_value=0)

        print("✅ DataFrame after processing:")
        print(df.head())

        # Make prediction
        preds = clf.predict(df)
        labels = [label_names.get(p, "Unknown") for p in preds]

        print("🔮 Prediction:", labels)

        return jsonify({'prediction': labels[0] if len(labels) > 0 else "Unknown"})

    except Exception as e:
        print("🔴 Prediction failed.")
        traceback.print_exc()
        return jsonify({'error': f'Prediction failed: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000, host='0.0.0.0')
