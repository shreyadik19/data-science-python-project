# Step 1: Import required libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 2: Load dataset
# Make sure zomato.csv is in the same folder
df = pd.read_csv(r"C:\Users\Shree\OneDrive\Cognifyz_Data_Science_Project\Dataset\zomato.csv")

# ---------------------------------------------
# DATA PREPARATION
# ---------------------------------------------

# Split cuisines (because one restaurant can have multiple cuisines)
df['Cuisines'] = df['Cuisines'].astype(str)
df_cuisine = df.assign(Cuisine=df['Cuisines'].str.split(', ')).explode('Cuisine')

# Remove missing ratings
df_cuisine = df_cuisine[df_cuisine['Aggregate rating'] > 0]

# ---------------------------------------------
# TASK 1: Cuisine vs Average Rating
# ---------------------------------------------

avg_rating_cuisine = (
    df_cuisine.groupby('Cuisine')['Aggregate rating']
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 cuisines by average rating:\n")
print(avg_rating_cuisine)

# ---------------------------------------------
# TASK 2: Most popular cuisines (by votes)
# ---------------------------------------------

popular_cuisines = (
    df_cuisine.groupby('Cuisine')['Votes']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 most popular cuisines (by votes):\n")
print(popular_cuisines)

# ---------------------------------------------
# GRAPH 1: Average Rating by Cuisine
# ---------------------------------------------

plt.figure(figsize=(10, 5))
avg_rating_cuisine.plot(kind='bar')
plt.title("Top 10 Cuisines by Average Rating")
plt.xlabel("Cuisine")
plt.ylabel("Average Rating")
plt.xticks(rotation=45, ha='right')
plt.show()

# ---------------------------------------------
# GRAPH 2: Most Popular Cuisines by Votes
# ---------------------------------------------

plt.figure(figsize=(10, 5))
popular_cuisines.plot(kind='bar')
plt.title("Top 10 Most Popular Cuisines (Based on Votes)")
plt.xlabel("Cuisine")
plt.ylabel("Total Votes")
plt.xticks(rotation=45, ha='right')
plt.show()

# ---------------------------------------------
# TASK 3: Identify cuisines with higher ratings
# ---------------------------------------------

high_rated_cuisines = avg_rating_cuisine[avg_rating_cuisine >= 4.0]

print("\nCuisines that tend to receive higher ratings (>= 4.0):\n")
print(high_rated_cuisines)
