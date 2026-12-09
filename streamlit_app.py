
import streamlit as st
import requests

st.title("Energy Consumption Prediction")

st.write("Enter the input values")

# Input Features

lights = st.number_input("Lights")
T1 = st.number_input("T1")
RH_1 = st.number_input("RH_1")
T2 = st.number_input("T2")
RH_2 = st.number_input("RH_2")
T3 = st.number_input("T3")
RH_3 = st.number_input("RH_3")
T4 = st.number_input("T4")
RH_4 = st.number_input("RH_4")
T5 = st.number_input("T5")
RH_5 = st.number_input("RH_5")
T6 = st.number_input("T6")
RH_6 = st.number_input("RH_6")
T7 = st.number_input("T7")
RH_7 = st.number_input("RH_7")
T8 = st.number_input("T8")
RH_8 = st.number_input("RH_8")
T9 = st.number_input("T9")
RH_9 = st.number_input("RH_9")
T_out = st.number_input("T_out")
Press_mm_hg = st.number_input("Press_mm_hg")
RH_out = st.number_input("RH_out")
Windspeed = st.number_input("Windspeed")
Visibility = st.number_input("Visibility")
Tdewpoint = st.number_input("Tdewpoint")
rv1 = st.number_input("rv1")
rv2 = st.number_input("rv2")

# Predict Button

if st.button("Predict"):

    data = {
        "lights": lights,
        "T1": T1,
        "RH_1": RH_1,
        "T2": T2,
        "RH_2": RH_2,
        "T3": T3,
        "RH_3": RH_3,
        "T4": T4,
        "RH_4": RH_4,
        "T5": T5,
        "RH_5": RH_5,
        "T6": T6,
        "RH_6": RH_6,
        "T7": T7,
        "RH_7": RH_7,
        "T8": T8,
        "RH_8": RH_8,
        "T9": T9,
        "RH_9": RH_9,
        "T_out": T_out,
        "Press_mm_hg": Press_mm_hg,
        "RH_out": RH_out,
        "Windspeed": Windspeed,
        "Visibility": Visibility,
        "Tdewpoint": Tdewpoint,
        "rv1": rv1,
        "rv2": rv2
    }

    response = requests.post(
        "http://127.0.0.1:8001/predict",
        json=data
    )

    result = response.json()

    st.success("Prediction Successful!")

    st.write(
        "Appliances Consumption:",
        result["predicted_appliances_consumption"]
    )
