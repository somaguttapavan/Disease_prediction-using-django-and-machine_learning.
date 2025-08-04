import pandas as pd
import numpy as np
import pickle
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Create model directory if it doesn't exist
os.makedirs('predictor/model', exist_ok=True)

# Load the dataset
print("Loading dataset...")
df = pd.read_csv('media/datasets/dataset.csv')

# Data preprocessing
print("Preprocessing data...")

# Extract features (symptoms) and target (disease)
X = df.iloc[:, 1:]  # All symptom columns
y = df.iloc[:, 0]   # Disease column

# Get all unique symptoms
all_symptoms = set()
for col in X.columns:
    all_symptoms.update(X[col].dropna().unique())

# Save list of symptoms for later use
with open('predictor/model/symptoms.pkl', 'wb') as f:
    pickle.dump(sorted(list(all_symptoms)), f)

# One-hot encode symptoms
print("Encoding symptoms...")
# Create a DataFrame with binary features for each symptom
symptom_features = pd.DataFrame()
for symptom in sorted(list(all_symptoms)):
    # Check if each symptom is present in any of the symptom columns
    symptom_features[symptom] = X.apply(lambda row: 1 if symptom in row.values else 0, axis=1)

# Encode the target variable
print("Encoding diseases...")
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

# Save the label encoder for later use
with open('predictor/model/label_encoder.pkl', 'wb') as f:
    pickle.dump(label_encoder, f)

# Split the data into training and testing sets
print("Splitting data...")
X_train, X_test, y_train, y_test = train_test_split(
    symptom_features, y_encoded, test_size=0.2, random_state=42
)

# Train the model
print("Training model...")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Save the model
print("Saving model...")
with open('predictor/model/disease_model.pkl', 'wb') as f:
    pickle.dump(model, f)

# Evaluate the model
print("Evaluating model...")
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
report = classification_report(y_test, y_pred)

print(f"Model accuracy: {accuracy:.4f}")
print("\nClassification Report:")
print(report)

# Save feature names for later use
with open('predictor/model/feature_names.pkl', 'wb') as f:
    pickle.dump(list(symptom_features.columns), f)

print("Model training and evaluation complete!")
