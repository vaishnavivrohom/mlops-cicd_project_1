<<<<<<< HEAD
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
=======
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
>>>>>>> eabb34a0856627b270eee574876c73914931ded1
