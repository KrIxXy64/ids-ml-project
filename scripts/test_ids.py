import pandas as pd
import joblib

# Load saved model and scaler
model = joblib.load("models/ids_model.pkl")
scaler = joblib.load("models/scaler.pkl")

# Load dataset
df = pd.read_csv("dataset/nsl_kdd.csv")

# Fill missing values
df = df.fillna(0)

# Encode all categorical columns (same as training)
from sklearn.preprocessing import LabelEncoder

for col in df.columns:
    if df[col].dtype == 'object':
        df[col] = LabelEncoder().fit_transform(df[col])

# Select label + features
label_column = df.columns[-1]
X = df.drop(label_column, axis=1)

# Take first 5 samples
sample = X.head()

# Scale sample
sample_scaled = scaler.transform(sample)

# Predict
predictions = model.predict(sample_scaled)

print("Predictions (numeric):", predictions)
