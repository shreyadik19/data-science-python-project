# Step 1: Import required libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 2: Load dataset
# Ensure zomato.csv is in the same folder
df = pd.read_csv(r"C:\Users\Shree\OneDrive\Cognifyz_Data_Science_Project\Dataset\zomato.csv")

# Remove restaurants with zero rating
df = df[df['Aggregate rating'] > 0]

# ---------------------------------------------
# GRAPH 1: Distribution of Ratings (Histogram)
# ---------------------------------------------
plt.figure(figsize=(8, 5))
plt.hist(df['Aggregate rating'], bins=20)
plt.title("Distribution of Restaurant Ratings")
plt.xlabel("Aggregate Rating")
plt.ylabel("Number of Restaurants")
plt.show()

# ---------------------------------------------
# GRAPH 2: Rating Count (Bar Plot)
# ---------------------------------------------
rating_counts = df['Aggregate rating'].round(1).value_counts().sort_index()

plt.figure(figsize=(8, 5))
rating_counts.plot(kind='bar')
plt.title("Count of Restaurants by Rating")
plt.xlabel("Rating")
plt.ylabel("Count")
plt.show()

# ---------------------------------------------
# GRAPH 3: Average Rating by Cuisine
# ---------------------------------------------
df['Cuisines'] = df['Cuisines'].astype(str)
df_cuisine = df.assign(Cuisine=df['Cuisines'].str.split(', ')).explode('Cuisine')

avg_rating_cuisine = (
    df_cuisine.groupby('Cuisine')['Aggregate rating']
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 5))
avg_rating_cuisine.plot(kind='bar')
plt.title("Top 10 Cuisines by Average Rating")
plt.xlabel("Cuisine")
plt.ylabel("Average Rating")
plt.xticks(rotation=45, ha='right')
plt.show()

# ---------------------------------------------
# GRAPH 4: Average Rating by City
# ---------------------------------------------
avg_rating_city = (
    df.groupby('City')['Aggregate rating']
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10, 5))
avg_rating_city.plot(kind='bar')
plt.title("Top 10 Cities by Average Rating")
plt.xlabel("City")
plt.ylabel("Average Rating")
plt.xticks(rotation=45, ha='right')
plt.show()

# ---------------------------------------------
# GRAPH 5: Price Range vs Rating (Scatter Plot)
# ---------------------------------------------
plt.figure(figsize=(8, 5))
plt.scatter(df['Price range'], df['Aggregate rating'])
plt.title("Price Range vs Restaurant Rating")
plt.xlabel("Price Range")
plt.ylabel("Aggregate Rating")
plt.show()

# ---------------------------------------------
# GRAPH 6: Votes vs Rating (Scatter Plot)
# ---------------------------------------------
plt.figure(figsize=(8, 5))
plt.scatter(df['Votes'], df['Aggregate rating'])
plt.title("Votes vs Restaurant Rating")
plt.xlabel("Number of Votes")
plt.ylabel("Aggregate Rating")
plt.show()
