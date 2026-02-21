import pandas as pd
import joblib
from text_adjustment import adjust_prediction

model = joblib.load("energy_model.pkl")
reverse_map = {0:"Solar",1:"Wind",2:"Hydro",3:"Biomass"}

df = pd.read_csv("udupi_model_input.csv")
df1=pd.read_csv("")

base = reverse_map[model.predict(df)[0]]

report = input("\nEnter area description: ")

final = adjust_prediction(base, report)

print("\nML Prediction:", base)
print("Final Decision:", final)