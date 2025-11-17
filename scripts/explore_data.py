import pandas as pd
import numpy as np

# Read the Excel file
df = pd.read_excel('responses.xlsx')

# Display basic information
print("="*80)
print("DATA STRUCTURE")
print("="*80)
print(f"\nTotal responses: {len(df)}")
print(f"\nColumn names:")
print(df.columns.tolist())
print(f"\nData shape: {df.shape}")
print(f"\nFirst few rows:")
print(df.head(10))

print("\n" + "="*80)
print("DATA TYPES")
print("="*80)
print(df.dtypes)

print("\n" + "="*80)
print("MISSING VALUES")
print("="*80)
print(df.isnull().sum())

print("\n" + "="*80)
print("UNIQUE VALUES PER COLUMN")
print("="*80)
for col in df.columns:
    print(f"\n{col}: {df[col].nunique()} unique values")
    if df[col].nunique() < 20:
        print(f"  Values: {df[col].unique()[:20]}")
