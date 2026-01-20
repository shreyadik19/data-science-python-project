# Step 1: Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 2: Load dataset
df = pd.read_csv(r"C:\Users\Shree\OneDrive\Cognifyz_Data_Science_Project\Dataset\zomato.csv")

# -------------------------------
# TASK 1: Percentage calculation
# -------------------------------

total_restaurants = len(df)

table_booking_yes = len(df[df['Has Table booking'] == 'Yes'])
online_delivery_yes = len(df[df['Has Online delivery'] == 'Yes'])

table_booking_percent = (table_booking_yes / total_restaurants) * 100
online_delivery_percent = (online_delivery_yes / total_restaurants) * 100

print("Percentage of restaurants with Table Booking:", round(table_booking_percent, 2), "%")
print("Percentage of restaurants with Online Delivery:", round(online_delivery_percent, 2), "%")

# ---------------------------------------------
# TASK 2: Average rating comparison
# ---------------------------------------------

avg_rating_table = df[df['Has Table booking'] == 'Yes']['Aggregate rating'].mean()
avg_rating_no_table = df[df['Has Table booking'] == 'No']['Aggregate rating'].mean()

print("\nAverage Rating (With Table Booking):", round(avg_rating_table, 2))
print("Average Rating (Without Table Booking):", round(avg_rating_no_table, 2))

# ---------------------------------------------
# TASK 3: Online delivery vs price range
# ---------------------------------------------

delivery_price = df.groupby('Price range')['Has Online delivery'].value_counts().unstack()

print("\nOnline Delivery availability by Price Range:")
print(delivery_price)

# ---------------------------------------------
# Visualization
# ---------------------------------------------

sns.countplot(x='Price range', hue='Has Online delivery', data=df)
plt.title("Online Delivery Availability by Price Range")
plt.xlabel("Price Range")
plt.ylabel("Number of Restaurants")
plt.show()
