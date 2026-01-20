# ------------------------------------
# Level 1 - Task 2
# Descriptive Analysis
# ------------------------------------

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("../Dataset/zomato.csv")

print("✅ Dataset Loaded Successfully\n")

# -------------------------------
# 1. Statistical Summary
# -------------------------------
print("🔹 Statistical Measures (Numeric Columns):\n")
print(df.describe())

# -------------------------------
# 2. Categorical Distribution
# -------------------------------
print("\n🔹 Country Code Distribution:")
print(df['Country Code'].value_counts().head())

print("\n🔹 Top Cities:")
print(df['City'].value_counts().head())

print("\n🔹 Top Cuisines:")
print(df['Cuisines'].value_counts().head())

# -------------------------------
# 3. Visualization - Top Cities
# -------------------------------
plt.figure(figsize=(8,5))
df['City'].value_counts().head(10).plot(kind='bar')
plt.title("Top 10 Cities with Highest Restaurants")
plt.xlabel("City")
plt.ylabel("Number of Restaurants")
plt.show()

# -------------------------------
# 4. Visualization - Top Cuisines
# -------------------------------
plt.figure(figsize=(8,5))
df['Cuisines'].value_counts().head(10).plot(kind='bar')
plt.title("Top 10 Cuisines")
plt.xlabel("Cuisine")
plt.ylabel("Count")
plt.show()
print("\n✅ Descriptive Analysis Completed")

#how to run 
# python task2_descriptive_analysis.py