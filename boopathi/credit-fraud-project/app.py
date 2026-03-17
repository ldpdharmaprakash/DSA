import os
from flask import Flask, request, render_template, jsonify, send_from_directory
import pandas as pd
import joblib
import numpy as np

MODEL_DIR = "models"
MODEL_PATH = os.path.join(MODEL_DIR, "rf_model.joblib")
SCALER_PATH = os.path.join(MODEL_DIR, "scaler.joblib")
FEATURES_PATH = os.path.join(MODEL_DIR, "feature_columns.joblib")

app = Flask(__name__)

if not (os.path.exists(MODEL_PATH) and os.path.exists(SCALER_PATH) and os.path.exists(FEATURES_PATH)):
    raise RuntimeError("Model artifacts not found. Run train_model.py first to create models/rf_model.joblib")

clf = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)
feature_columns = joblib.load(FEATURES_PATH)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    """
    Accepts a CSV file upload (multipart form-data).
    Returns predictions as JSON and displays on frontend.
    """
    if 'file' not in request.files:
        return jsonify({"error": "No file provided. Use file field 'file' to upload a CSV."}), 400

    file = request.files['file']
    try:
        df = pd.read_csv(file)
    except Exception as e:
        return jsonify({"error": "Could not read CSV: " + str(e)}), 400

    # Align columns: apply same preprocessing we used in training.
    X = df.copy()
    for col in ['id', 'Id', 'ID', 'transaction_id']:
        if col in X.columns:
            X = X.drop(columns=[col])
    # Fill numeric missing
    num_cols = X.select_dtypes(include=[np.number]).columns.tolist()
    for c in num_cols:
        X[c] = X[c].fillna(X[c].median())

    # Dummify categorical columns so columns match training columns
    X = pd.get_dummies(X, drop_first=True)
    # Add missing columns with zeros
    for feat in feature_columns:
        if feat not in X.columns:
            X[feat] = 0
    # Remove extra columns not in feature_columns
    X = X[feature_columns]

    X_scaled = scaler.transform(X)
    preds = clf.predict(X_scaled)
    probs = clf.predict_proba(X_scaled)[:, 1]

    out = df.copy()
    out['predicted_class'] = preds
    out['fraud_probability'] = probs

    # Return JSON table and also a small summary
    summary = {
        "total_rows": len(out),
        "predicted_fraud_count": int((out['predicted_class'] == 1).sum())
    }
    # Convert to records for easy display on frontend
    return jsonify({"summary": summary, "predictions": out.to_dict(orient="records")})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
