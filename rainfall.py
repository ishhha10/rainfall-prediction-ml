import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

# Load dataset
df = pd.read_csv("rainfall_in_india.csv")

# Drop non-numeric columns
df = df.drop(columns=["SUBDIVISION", "YEAR"])

# Handle missing values
df = df.fillna(df.mean())

# Features (months)
X = df[["JAN","FEB","MAR","APR","MAY","JUN",
        "JUL","AUG","SEP","OCT","NOV","DEC"]]

# Target (annual rainfall)
y = df["ANNUAL"]

# Train Linear Regression
model = LinearRegression()
model.fit(X, y)

# Save model
pickle.dump(model, open("rain_model.pkl", "wb"))

print("✅ Rainfall model trained successfully")

