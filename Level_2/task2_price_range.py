# Step 1: Import required libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 2: Load the dataset
# Make sure zomato.csv is in the SAME folder as this file
df = pd.read_csv(r"C:\Users\Shree\OneDrive\Cognifyz_Data_Science_Project\Dataset\zomato.csv")

# -----------------------------------
# TASK 1: Most common price range
# -----------------------------------

most_common_price = df['Price range'].mode()[0]
print("Most common price range:", most_common_price)

# -----------------------------------
# TASK 2: Average rating for each price range
# -----------------------------------

avg_rating_price = df.groupby('Price range')['Aggregate rating'].mean()

print("\nAverage rating for each price range:")
print(avg_rating_price)

# -----------------------------------
# TASK 3: Price range with highest average rating
# -----------------------------------

highest_rating_price = avg_rating_price.idxmax()
highest_rating_value = avg_rating_price.max()

print(
    "\nPrice range with highest average rating:",
    highest_rating_price,
    "with rating",
    round(highest_rating_value, 2)
)

# -----------------------------------
# Visualization
# -----------------------------------

sns.barplot(
    x=avg_rating_price.index,
    y=avg_rating_price.values
)

plt.title("Average Rating by Price Range")
plt.xlabel("Price Range")
plt.ylabel("Average Rating")
plt.show()
