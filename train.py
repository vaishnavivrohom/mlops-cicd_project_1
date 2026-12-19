import pandas as pd
import joblib
from sklearn.linear_model import LinearRegression


df = pd.read_csv("data.csv")
x = df[['hours']]
y = df['marks']

model = LinearRegression()

model.fit(x,y)

#joblib = it saves the  model in file.
joblib.dump(model,"model.pkl")
print("Model trained Successfully!")
