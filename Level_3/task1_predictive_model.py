# Step 1: Import libraries
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Step 2: Load dataset
df = pd.read_csv(r"C:\Users\Shree\OneDrive\Cognifyz_Data_Science_Project\Dataset\zomato.csv")

# Step 3: Encode categorical features
df['Has_Table_Booking'] = df['Has Table booking'].map({'Yes': 1, 'No': 0})
df['Has_Online_Delivery'] = df['Has Online delivery'].map({'Yes': 1, 'No': 0})

# Step 4: Select features and target
X = df[
    [
        'Price range',
        'Average Cost for two',
        'Has_Table_Booking',
        'Has_Online_Delivery'
    ]
].fillna(0)

y = df['Aggregate rating'].fillna(0)

# Step 5: Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Step 6: Train models
lr = LinearRegression()
dt = DecisionTreeRegressor(random_state=42)
rf = RandomForestRegressor(random_state=42)

lr.fit(X_train, y_train)
dt.fit(X_train, y_train)
rf.fit(X_train, y_train)

lr_pred = lr.predict(X_test)
dt_pred = dt.predict(X_test)
rf_pred = rf.predict(X_test)

# Step 7: Evaluation metrics
models = {
    "Linear Regression": lr_pred,
    "Decision Tree": dt_pred,
    "Random Forest": rf_pred
}

r2_scores = {}

print("\nMODEL PERFORMANCE\n")
for name, preds in models.items():
    mae = mean_absolute_error(y_test, preds)
    mse = mean_squared_error(y_test, preds)
    r2 = r2_score(y_test, preds)
    r2_scores[name] = r2

    print(name)
    print(" MAE:", round(mae, 2))
    print(" MSE:", round(mse, 2))
    print(" R2 :", round(r2, 2))
    print("-" * 30)

# ------------------------------------
# GRAPH 1: Actual vs Predicted (Best Model: Random Forest)
# ------------------------------------
plt.scatter(y_test, rf_pred)
plt.xlabel("Actual Ratings")
plt.ylabel("Predicted Ratings")
plt.title("Actual vs Predicted Ratings (Random Forest)")
plt.show()

# ------------------------------------
# GRAPH 2: R2 Score Comparison
# ------------------------------------
plt.bar(r2_scores.keys(), r2_scores.values())
plt.title("Model Comparison using R2 Score")
plt.xlabel("Model")
plt.ylabel("R2 Score")
plt.show()
