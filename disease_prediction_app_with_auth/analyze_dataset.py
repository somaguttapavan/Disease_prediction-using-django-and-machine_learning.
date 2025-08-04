import pandas as pd
import numpy as np

# Load the dataset
df = pd.read_csv('/home/ubuntu/disease_prediction_app/media/datasets/dataset.csv')

# Basic information
print('Dataset shape:', df.shape)
print('\nFirst 5 rows:')
print(df.head())

# Unique diseases
print('\nUnique diseases:')
unique_diseases = df['Disease'].unique()
print(unique_diseases)
print('Number of unique diseases:', len(unique_diseases))

# Unique symptoms
all_symptoms = set()
for col in df.columns[1:]:
    all_symptoms.update(df[col].dropna().unique())

print('\nUnique symptoms:')
print(sorted(list(all_symptoms)))
print('Number of unique symptoms:', len(all_symptoms))

# Missing values analysis
print('\nMissing values per column:')
print(df.isnull().sum())

# Save unique diseases and symptoms for later use
with open('/home/ubuntu/disease_prediction_app/media/datasets/unique_diseases.txt', 'w') as f:
    for disease in sorted(unique_diseases):
        f.write(disease + '\n')

with open('/home/ubuntu/disease_prediction_app/media/datasets/unique_symptoms.txt', 'w') as f:
    for symptom in sorted(list(all_symptoms)):
        f.write(symptom + '\n')

print('\nAnalysis complete. Results saved to unique_diseases.txt and unique_symptoms.txt')
