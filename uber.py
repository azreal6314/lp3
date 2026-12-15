
# Uber Fare Prediction using Machine Learning

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error

# 1. Load Dataset
df = pd.read_csv("uber.csv")

print("Original Dataset:")
print(df.head())

print("\nDataset Information:")
print(df.info())

# 2. Data Preprocessing
df = df.drop(['Unnamed: 0', 'key'], axis=1, errors='ignore')
df = df.dropna()

# Convert pickup_datetime
df['pickup_datetime'] = pd.to_datetime(
    df['pickup_datetime'], errors='coerce', utc=True
)

df = df.dropna()

# Extract date and time features
df['hour'] = df['pickup_datetime'].dt.hour
df['day'] = df['pickup_datetime'].dt.day
df['month'] = df['pickup_datetime'].dt.month
df['year'] = df['pickup_datetime'].dt.year
df['weekday'] = df['pickup_datetime'].dt.day_of_week

df = df.drop('pickup_datetime', axis=1)

# Remove invalid values
df = df[
    (df['passenger_count'] > 0) &
    (df['passenger_count'] <= 6) &
    (df['pickup_latitude'].between(-90, 90)) &
    (df['dropoff_latitude'].between(-90, 90)) &
    (df['pickup_longitude'].between(-180, 180)) &
    (df['dropoff_longitude'].between(-180, 180))
]

print("\nPreprocessed Dataset:")
print(df.head())

# 3. Identify and Remove Outliers using IQR
Q1 = df['fare_amount'].quantile(0.25)
Q3 = df['fare_amount'].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

print("\nLower Limit:", lower)
print("Upper Limit:", upper)

df = df[
    (df['fare_amount'] >= lower) &
    (df['fare_amount'] <= upper) &
    (df['fare_amount'] > 0)
]

print("\nDataset after removing outliers:")
print(df.shape)

# Visualize Outliers
sns.boxplot(x=df['fare_amount'])
plt.title("Fare Amount Outliers")
plt.show()

# 4. Correlation Analysis
plt.figure(figsize=(10, 6))

sns.heatmap(
    df.corr(numeric_only=True),
    annot=True,
    cmap='coolwarm',
    fmt='.2f'
)

plt.title("Correlation Heatmap")
plt.show()

print("\nCorrelation with Fare Amount:")
print(
    df.corr(numeric_only=True)['fare_amount']
    .sort_values(ascending=False)
)

# 5. Select Features and Target
X = df.drop('fare_amount', axis=1)
y = df['fare_amount']

# Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 6. Linear Regression
lr = LinearRegression()
lr.fit(X_train, y_train)

lr_pred = lr.predict(X_test)

lr_r2 = r2_score(y_test, lr_pred)
lr_rmse = np.sqrt(mean_squared_error(y_test, lr_pred))
lr_mae = mean_absolute_error(y_test, lr_pred)

print("\n--- Linear Regression Results ---")
print("R2 Score:", lr_r2)
print("RMSE:", lr_rmse)
print("MAE:", lr_mae)

# 7. Random Forest Regression
rf = RandomForestRegressor(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

rf.fit(X_train, y_train)

rf_pred = rf.predict(X_test)

rf_r2 = r2_score(y_test, rf_pred)
rf_rmse = np.sqrt(mean_squared_error(y_test, rf_pred))
rf_mae = mean_absolute_error(y_test, rf_pred)

print("\n--- Random Forest Results ---")
print("R2 Score:", rf_r2)
print("RMSE:", rf_rmse)
print("MAE:", rf_mae)

# 8. Model Comparison
results = pd.DataFrame({
    'Model': ['Linear Regression', 'Random Forest'],
    'R2 Score': [lr_r2, rf_r2],
    'RMSE': [lr_rmse, rf_rmse],
    'MAE': [lr_mae, rf_mae]
})

print("\n--- Model Comparison ---")
print(results.to_string(index=False))

# 9. Visualize Model Comparison
results.set_index('Model').plot(
    kind='bar', figsize=(9, 5)
)

plt.title("Model Performance Comparison")
plt.ylabel("Score")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# 10. Final Result
if rf_r2 > lr_r2:
    print("\nRandom Forest Regression performs better.")
else:
    print("\nLinear Regression performs better.")
