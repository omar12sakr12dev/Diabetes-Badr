"""Owner Role: 1 - Data quality
Inputs: data/raw/diabetes.csv
Outputs/Deliverables: results/clean.csv
"""
from pathlib import Path
import pandas as pd
import numpy as np

Path("results").mkdir(exist_ok=True)
df = pd.read_csv("data/raw/diabetes.csv")
print("Rows and columns:", df.shape)
print(df.head())
print(df.dtypes)
print("Duplicates:", df.duplicated().sum())
df = df.drop_duplicates()

# Zero is valid for Pregnancies and Outcome.
measurements = ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]
df[measurements] = df[measurements].replace(0, np.nan)
print("Missing values after cleaning:")
print(df.isna().sum())
df.to_csv("results/clean.csv", index=False)
