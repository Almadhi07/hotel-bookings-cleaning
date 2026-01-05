import pandas as pd
import numpy as np

df = pd.read_csv('hotel_bookings.csv')

df = df.replace('NULL', np.nan)

numeric_cols = df.select_dtypes(include=[np.number]).columns
for col in numeric_cols:
    if df[col].isnull().sum() > 0:
        df[col] = df[col].fillna(0)

categorical_cols = df.select_dtypes(include=['object']).columns
for col in categorical_cols:
    if df[col].isnull().sum() > 0:
        df[col] = df[col].fillna('Unknown')

df = df.drop_duplicates()

df = df[(df['adults'] + df['children'] + df['babies']) > 0]

df.to_csv('hotel_bookings_cleaned.csv', index=False)

print("Data cleaning complete!")
