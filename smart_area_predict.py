import pandas as pd
import joblib
import os
from text_adjustment import adjust_prediction

model = joblib.load("energy_model.pkl")
reverse_map = {0:"Solar",1:"Wind",2:"Hydro",3:"Biomass"}

area = input("Enter area name: ").lower()

# build nasa file path
nasa_file = f"nasa_data/{area}_nasa.csv"

if not os.path.exists(nasa_file):
    print("NASA data file not found for this area")
    exit()

# ---------- convert automatically ----------
with open(nasa_file) as f:
    lines = f.readlines()

start = 0
for i,l in enumerate(lines):
    if l.startswith("PARAMETER"):
        start = i
        break

df = pd.read_csv(nasa_file, skiprows=start)
df = df[['PARAMETER','ANN']]
data = dict(zip(df['PARAMETER'], df['ANN']))

elevation = 300
for l in lines:
    if "Elevation from MERRA-2" in l:
        elevation = float(l.split("=")[-1].split()[0])

sample = pd.DataFrame([{
    "dni": data.get("ALLSKY_SFC_SW_DWN",0),
    "temp": data.get("T2M",25),
    "humidity": data.get("RH2M",60),
    "cloud": 100 - data.get("ALLSKY_SFC_SW_DWN",5)*10,
    "elevation": elevation,
    "gust_speed": data.get("WS10M",2)*3,
    "air_pressure": 1013 - data.get("T2M",25)*0.5
}])

# ---------- ML prediction ----------
ml_pred = reverse_map[model.predict(sample)[0]]

print("\nML Prediction:", ml_pred)

# ---------- NLP adjustment ----------
text = input("\nEnter area description: ")

final_pred = adjust_prediction(ml_pred, text)

print("\nFINAL RECOMMENDED ENERGY:", final_pred)