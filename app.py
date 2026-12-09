import joblib
from pydantic import BaseModel
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
model = joblib.load("energy_data.pkl")
app = FastAPI(title="energy data",description="data consuming",version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_headers=["*"],
    allow_methods=["*"],

)

class input_data(BaseModel):
    lights: float
    T1: float
    RH_1: float
    T2: float
    RH_2: float
    T3: float
    RH_3: float
    T4: float
    RH_4: float
    T5: float
    RH_5: float
    T6: float
    RH_6: float
    T7: float
    RH_7: float
    T8: float
    RH_8: float
    T9: float
    RH_9: float
    T_out: float
    Press_mm_hg: float
    RH_out: float
    Windspeed: float
    Visibility: float
    Tdewpoint: float
    rv1: float
    rv2: float
@app.get("/")
def energy():
    return{"message": "Energy Consumption Prediction API is running successfully"}
@app.post("/predict")
def predict(data:input_data):
    input_df=pd.DataFrame([data.model_dump()])
    prediction = model.predict(input_df)


    return {
    "message": "Prediction successful",
    "predicted_appliances_consumption": float(prediction[0])
    }