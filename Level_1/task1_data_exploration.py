# -----------------------------
# Level 1 - Task 1
# Data Exploration & Preprocessing
# -----------------------------

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load Dataset
df = pd.read_csv("../Dataset/zomato.csv")

print("✅ Dataset Loaded Successfully\n")

# 2. Number of Rows & Columns
print("🔹 Dataset Shape (Rows, Columns):")
print(df.shape)

# 3. Column Names
print("\n🔹 Column Names:")
print(df.columns)

# 4. Check Missing Values
print("\n🔹 Missing Values in Each Column:")
print(df.isnull().sum())

# 5. Handle Missing Values
# Fill numeric columns with mean
df.fillna(df.mean(numeric_only=True), inplace=True)

# Fill categorical columns with mode
for col in df.select_dtypes(include='object'):
    df[col].fillna(df[col].mode()[0], inplace=True)

print("\n✅ Missing Values Handled")

# 6. Data Types
print("\n🔹 Data Types:")
print(df.dtypes)

# 7. Aggregate Rating Distribution
print("\n🔹 Aggregate Rating Distribution:")
print(df['Aggregate rating'].value_counts())

# 8. Visualization
plt.figure(figsize=(8,5))
sns.countplot(x='Aggregate rating', data=df)
plt.title("Aggregate Rating Distribution")
plt.xlabel("Aggregate Rating")
plt.ylabel("Count")
plt.show()
print("\n✅ Visualization Displayed")

#how to run 
#python task1_data_exploration.py