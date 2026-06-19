# Pandas Data Analysis Project
# Author: Your Name

import pandas as pd

# Load CSV file
df = pd.read_csv("students.csv")

# Inspect data
print("First 5 rows:")
print(df.head())

print("\nData Info:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Handle missing data
df['Marks'].fillna(df['Marks'].mean(), inplace=True)
df['Age'].fillna(df['Age'].median(), inplace=True)

# Filtering
print("\nStudents with marks > 80:")
print(df[df['Marks'] > 80])

# Grouping & Aggregation
print("\nAverage Marks City-wise:")
print(df.groupby('City')['Marks'].mean())

print("\nStudent count per city:")
print(df.groupby('City')['Name'].count())

print("\nData analysis completed successfully.")