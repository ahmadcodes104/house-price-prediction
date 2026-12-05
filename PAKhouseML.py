import pandas as pd
import numpy as np
import pickle
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score


df = pd.read_csv('PakHousee.csv')
print(df.columns.tolist())  
print("Original Shape:", df.shape)
print(df.head())


df = df.drop_duplicates()
print("\nAfter removing duplicates:", df.shape)



df = df.drop(columns=['purpose'])  
print(df.head())


df = df[(df['bedrooms'] >= 1) & (df['bedrooms'] <= 10)]
df = df[(df['baths']    >= 1) & (df['baths']    <= 10)]
df = df[(df['price']    >= 500000) & (df['price'] <= 200000000)]
df = df[(df['Total_Area'] > 0)    & (df['Total_Area'] <= 50000)]

df = df.reset_index(drop=True)
print("\nAfter removing outliers:", df.shape)


print("\nMissing values:")
print(df.isnull().sum())
df = df.dropna()
print("After dropping nulls:", df.shape)


le_city          = LabelEncoder()
le_property_type = LabelEncoder()
le_location      = LabelEncoder()

df['city'] = le_city.fit_transform(df['city'])
df['property_type'] = le_property_type.fit_transform(df['property_type'])
df['location'] = le_location.fit_transform(df['location'])

print("\nAfter Label Encoding:")
print(df.head())


X = df.drop(columns=['price'])
y = df['price']               

print("\nX shape:", X.shape)
print("y shape:", y.shape)
print("\nFeatures used:", X.columns.tolist())


scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print("\nAfter Scaling :")
print(X_scaled[:2])

# print(X_scaled)       


X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

print("\nTraining set size:", X_train.shape)
print("Testing set size: ", X_test.shape)

# prepocessing complete



print("Training Linear Regression...")
lr_model = LinearRegression()
lr_model.fit(X_train, y_train)

lr_predictions = lr_model.predict(X_test)
lr_r2   = r2_score(y_test, lr_predictions)
lr_rmse = np.sqrt(mean_squared_error(y_test, lr_predictions))

print(f"  R2 Score : {lr_r2:.4f}")
print(f"  RMSE     : {lr_rmse:,.0f}")


print("\nTraining Random Forest...")
rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)

rf_predictions = rf_model.predict(X_test)
rf_r2   = r2_score(y_test, rf_predictions)
rf_rmse = np.sqrt(mean_squared_error(y_test, rf_predictions))

print(f"  R2 Score : {rf_r2:.4f}")
print(f"  RMSE     : {rf_rmse:,.0f}")


print("\nModel Comparison:")
print(f"  Linear Regression → R2: {lr_r2:.4f}  RMSE: {lr_rmse:,.0f}")
print(f"  Random Forest     → R2: {rf_r2:.4f}  RMSE: {rf_rmse:,.0f}")

if rf_r2 > lr_r2:
    best_model = rf_model
    print("\nBest Model: Random Forest")
else:
    best_model = lr_model
    print("\nBest Model: Linear Regression")

with open('model.pkl', 'wb') as f:
    pickle.dump(best_model, f)

with open('scaler.pkl', 'wb') as f:
    pickle.dump(scaler, f)

with open('encoders.pkl', 'wb') as f:
    pickle.dump({
        'city': le_city,
        'property_type': le_property_type,
        'location': le_location
    }, f)

print("\nmodel.pkl saved!")
print("scaler.pkl saved!")
print("encoders.pkl saved!")
# model training complete


