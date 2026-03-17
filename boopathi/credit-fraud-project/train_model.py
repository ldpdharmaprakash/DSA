import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
from sklearn.preprocessing import StandardScaler
from imblearn.under_sampling import RandomUnderSampler
import joblib

DATA_DIR = "data"
MODEL_DIR = "models"
os.makedirs(MODEL_DIR, exist_ok=True)

# Try a few names used in typical projects and your uploaded doc
candidate_files = ["GermanDataset.csv", "creditcard.csv", "german_credit.csv"]

def load_dataset():
    for fname in candidate_files:
        path = os.path.join(DATA_DIR, fname)
        if os.path.exists(path):
            print("Using dataset:", path)
            df = pd.read_csv(path)
            return df
    raise FileNotFoundError(f"No dataset found in {DATA_DIR}. Place your CSV (e.g. GermanDataset.csv) there.")

df = load_dataset()
print("Dataset head:\n", df.head())

# Expect 'class' label (as in your doc). If label named differently, try 'Class' or 'is_fraud'
label_candidates = ["class", "Class", "is_fraud", "fraud"]
label_col = None
for c in label_candidates:
    if c in df.columns:
        label_col = c
        break
if label_col is None:
    raise ValueError(f"Could not find label column among {label_candidates}. Please ensure label column exists.")

# Basic preprocessing:
# - fill missing numeric values with median
# - dummify object/categorical columns (drop_first True)
X = df.drop(columns=[label_col]).copy()
y = df[label_col].copy()

# Fix common issues: drop columns that are obviously non-feature if present
for col in ['id', 'Id', 'ID', 'transaction_id']:
    if col in X.columns:
        X = X.drop(columns=[col])

# Fill missing numerics
num_cols = X.select_dtypes(include=[np.number]).columns.tolist()
for c in num_cols:
    X[c] = X[c].fillna(X[c].median())

# Dummify categorical columns
cat_cols = X.select_dtypes(include=['object', 'category']).columns.tolist()
if len(cat_cols) > 0:
    X = pd.get_dummies(X, columns=cat_cols, drop_first=True)

print("Features after preprocessing:", X.shape)

# Handle imbalance with random undersampling for a balanced training set (simple approach)
rus = RandomUnderSampler(random_state=42)
X_res, y_res = rus.fit_resample(X, y)
print("After undersampling:", np.bincount(y_res.astype(int)))

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X_res, y_res, test_size=0.25, random_state=42, stratify=y_res)

# Scale features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train classifier
clf = RandomForestClassifier(n_estimators=200, random_state=42, n_jobs=-1)
clf.fit(X_train_scaled, y_train)

# Eval
y_pred = clf.predict(X_test_scaled)
y_prob = clf.predict_proba(X_test_scaled)[:, 1]
print("Classification report:\n", classification_report(y_test, y_pred))
try:
    auc = roc_auc_score(y_test, y_prob)
    print("ROC AUC:", auc)
except Exception as e:
    print("ROC AUC not computed:", e)
print("Confusion matrix:\n", confusion_matrix(y_test, y_pred))

# Save model and scaler and feature columns list
joblib.dump(clf, os.path.join(MODEL_DIR, "rf_model.joblib"))
joblib.dump(scaler, os.path.join(MODEL_DIR, "scaler.joblib"))
# Save feature names to re-construct input during prediction
joblib.dump(X.columns.tolist(), os.path.join(MODEL_DIR, "feature_columns.joblib"))

print("Saved model and scaler to", MODEL_DIR)
