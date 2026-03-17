import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Number of samples
n_samples = 1000

# Generate timestamps (last 30 days)
end_date = datetime.now()
start_date = end_date - timedelta(days=30)
dates = [start_date + timedelta(seconds=random.randint(0, 30*24*60*60)) for _ in range(n_samples)]
dates.sort()

# Generate transaction amounts (most transactions are small, some are large)
amounts = np.concatenate([
    np.random.exponential(50, int(n_samples * 0.9)),  # 90% small transactions
    np.random.exponential(1000, n_samples - int(n_samples * 0.9))  # 10% larger transactions
])

# Generate features similar to credit card transactions
data = {
    'Time': [(d - start_date).total_seconds() for d in dates],
    'V1': np.random.normal(0, 1, n_samples),
    'V2': np.random.normal(0, 1, n_samples),
    'V3': np.random.normal(0, 1, n_samples),
    'V4': np.random.normal(0, 1, n_samples),
    'V5': np.random.normal(0, 1, n_samples),
    'V6': np.random.normal(0, 1, n_samples),
    'V7': np.random.normal(0, 1, n_samples),
    'V8': np.random.normal(0, 1, n_samples),
    'V9': np.random.normal(0, 1, n_samples),
    'V10': np.random.normal(0, 1, n_samples),
    'V11': np.random.normal(0, 1, n_samples),
    'V12': np.random.normal(0, 1, n_samples),
    'V13': np.random.normal(0, 1, n_samples),
    'V14': np.random.normal(0, 1, n_samples),
    'V15': np.random.normal(0, 1, n_samples),
    'V16': np.random.normal(0, 1, n_samples),
    'V17': np.random.normal(0, 1, n_samples),
    'V18': np.random.normal(0, 1, n_samples),
    'V19': np.random.normal(0, 1, n_samples),
    'V20': np.random.normal(0, 1, n_samples),
    'V21': np.random.normal(0, 1, n_samples),
    'V22': np.random.normal(0, 1, n_samples),
    'V23': np.random.normal(0, 1, n_samples),
    'V24': np.random.normal(0, 1, n_samples),
    'V25': np.random.normal(0, 1, n_samples),
    'V26': np.random.normal(0, 1, n_samples),
    'V27': np.random.normal(0, 1, n_samples),
    'V28': np.random.normal(0, 1, n_samples),
    'Amount': amounts,
    'Class': np.zeros(n_samples, dtype=int)
}

# Create a few fraudulent transactions (about 1.5% of the data)
n_fraud = int(n_samples * 0.015)
fraud_indices = np.random.choice(n_samples, n_fraud, replace=False)

# Make fraudulent transactions have different patterns
for idx in fraud_indices:
    # Make some features more extreme for fraud cases
    data['V1'][idx] = np.random.normal(2, 1)  # Higher mean for fraud
    data['V2'][idx] = np.random.normal(-2, 1)  # Lower mean for fraud
    data['V3'][idx] = np.random.normal(0, 3)   # Higher variance
    data['Amount'][idx] = np.random.exponential(1000)  # Larger amounts for fraud
    data['Class'][idx] = 1

# Create DataFrame
df = pd.DataFrame(data)

# Shuffle the data
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

# Save to CSV
output_path = 'data/creditcard.csv'
df.to_csv(output_path, index=False)
print(f"Generated {len(df)} transactions ({n_fraud} fraudulent) and saved to {output_path}")
print(f"Fraud rate: {n_fraud/n_samples*100:.2f}%")

# Show basic info
print("\nDataset Info:")
print(df.info())
print("\nClass Distribution:")
print(df['Class'].value_counts())
