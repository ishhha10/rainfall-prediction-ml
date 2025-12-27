import pandas as pd
from sklearn.linear_model import LinearRegression

# dataset load
df = pd.read_csv("rainfall_in_india.csv")

# extra columns hatao
df = df.drop(columns=["SUBDIVISION", "YEAR"])

# missing values fill
df = df.fillna(df.mean())

# input aur output
X = df[["JAN","FEB","MAR","APR","MAY","JUN",
        "JUL","AUG","SEP","OCT","NOV","DEC"]]
y = df["ANNUAL"]

# model
model = LinearRegression()
model.fit(X, y)

print("MODEL TRAIN HO GAYA BHAI 🎉")
sample = [[100, 20, 30, 40, 60, 200, 250, 180, 150, 80, 30, 20]]
prediction = model.predict(sample)
print("Predicted Annual Rainfall:", prediction[0])
