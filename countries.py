# ============================================
# Countries Dataset - Data Reading & Exploration
# ============================================

# Import Libraries
import pandas as pd
import numpy as np

# Load Dataset
df = pd.read_csv("countries.csv")

# Display First 5 Rows
print("\n========== First 5 Rows ==========")
print(df.head())

# Display Last 5 Rows
print("\n========== Last 5 Rows ==========")
print(df.tail())

# Display Shape
print("\n========== Shape of Dataset ==========")
print(df.shape)

# Display Column Names
print("\n========== Column Names ==========")
print(df.columns)

# Display Dataset Information
print("\n========== Dataset Information ==========")
df.info()

# Display Summary Statistics
print("\n========== Summary Statistics ==========")
print(df.describe())

# Display Data Types
print("\n========== Data Types ==========")
print(df.dtypes)

# Display Missing Values
print("\n========== Missing Values ==========")
print(df.isnull().sum())

# Display Number of Unique Values
print("\n========== Unique Values ==========")
print(df.nunique())

# Display 5 Random Rows
print("\n========== Random 5 Rows ==========")
print(df.sample(5))

# Display Value Counts of First Column
first_column = df.columns[0]

print(f"\n========== Value Counts of '{first_column}' ==========")
print(df[first_column].value_counts())