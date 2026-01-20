# Step 1: Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 2: Load dataset
df = pd.read_csv(r"C:\Users\Shree\OneDrive\Cognifyz_Data_Science_Project\Dataset\zomato.csv")

# ------------------------------------
# FEATURE 1: Length of restaurant name
# ------------------------------------
df['Restaurant_Name_Length'] = df['Restaurant Name'].astype(str).apply(len)

# ------------------------------------
# FEATURE 2: Length of address
# ------------------------------------
df['Address_Length'] = df['Address'].astype(str).apply(len)

# ------------------------------------
# FEATURE 3: Encode Table Booking
# ------------------------------------
df['Has_Table_Booking_Encoded'] = df['Has Table booking'].map({
    'Yes': 1,
    'No': 0
})

# ------------------------------------
# FEATURE 4: Encode Online Delivery
# ------------------------------------
df['Has_Online_Delivery_Encoded'] = df['Has Online delivery'].map({
    'Yes': 1,
    'No': 0
})

# ------------------------------------
# GRAPH 1: Average Rating vs Table Booking
# ------------------------------------
sns.barplot(
    x='Has_Table_Booking_Encoded',
    y='Aggregate rating',
    data=df
)
plt.title("Average Rating vs Table Booking")
plt.xlabel("Table Booking (0 = No, 1 = Yes)")
plt.ylabel("Average Rating")
plt.show()

# ------------------------------------
# GRAPH 2: Average Rating vs Online Delivery
# ------------------------------------
sns.barplot(
    x='Has_Online_Delivery_Encoded',
    y='Aggregate rating',
    data=df
)
plt.title("Average Rating vs Online Delivery")
plt.xlabel("Online Delivery (0 = No, 1 = Yes)")
plt.ylabel("Average Rating")
plt.show()

# ------------------------------------
# GRAPH 3: Restaurant Name Length Distribution
# ------------------------------------
plt.hist(df['Restaurant_Name_Length'], bins=20)
plt.title("Restaurant Name Length Distribution")
plt.xlabel("Length of Restaurant Name")
plt.ylabel("Count")
plt.show()

# ------------------------------------
# Save new dataset
# ------------------------------------
df.to_csv("zomato_feature_engineered.csv", index=False)

print("Feature engineering completed with graph outputs.")
print("New file saved as 'zomato_feature_engineered.csv'")
