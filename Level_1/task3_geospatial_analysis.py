# ------------------------------------
# Level 1 - Task 3
# Geospatial Analysis
# ------------------------------------

import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("../Dataset/zomato.csv")
print("Dataset Loaded Successfully")

# Remove rows with missing latitude or longitude
df = df.dropna(subset=['Latitude', 'Longitude'])

# ------------------------------------
# Scatter Plot - Restaurant Locations
# ------------------------------------
plt.figure(figsize=(10,6))

plt.scatter(
    df['Longitude'],
    df['Latitude'],
    alpha=0.4,
    s=10
)

plt.title("Geographical Distribution of Restaurants", fontsize=14, weight='bold')
plt.xlabel("Longitude")
plt.ylabel("Latitude")

plt.tight_layout()
plt.show()
