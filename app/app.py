import streamlit as st
import joblib
import numpy as np
import pandas as pd

model = joblib.load("models/insurance_model.pkl")

st.title("Insurance Detection")
st.markdown("Enter the details below to estimate the insurance.")

age = st.number_input(
    "Enter Age",
    min_value=18,
    max_value=65
)

weight = st.number_input(
    "Enter Weight (kg)",
    min_value=20.0,
    max_value=300.0,
    value=70.0,
    step=0.5
)

height = st.number_input(
    "Enter Height (cm)",
    min_value=100.0,
    max_value=250.0,
    value=170.0,
    step=0.5
)

height_m = height / 100

bmi = weight / (height_m ** 2)

children = st.number_input(
    "No of children",
    min_value=0,
    max_value=5,
)

smoke = st.pills("Do you smoke?", 
    ['Yes', 'No'],
    selection_mode="single")
if smoke == 'Yes':
    smoker = 1
else:
    smoker = 0

sex = st.pills("Gender", 
    ['Male', 'Female'],
    selection_mode="single")

if sex == 'Male':
    gender = 1
else:
    gender = 0

location = st.selectbox(
    "Location/Region",
    ["southwest", "southeast", "northwest", "northeast"]
)

location_southwest = 1 if location == "southwest" else 0
location_southeast = 1 if location == "southeast" else 0
location_northwest = 1 if location == "northwest" else 0
location_northeast = 1 if location == "northeast" else 0

input_data = pd.DataFrame({
    "age": [age],
    "bmi": [bmi],
    "children": [children],
    "smoker": [smoker],
    "sex": [gender],
    "southwest": [location_southwest],
    "southeast": [location_southeast],
    "northwest": [location_northwest],
    "northeast": [location_northeast]
})

input_data = input_data[model.feature_names_in_]

def indian_format(number):
    s = f"{number:.2f}"
    whole, decimal = s.split(".")

    if len(whole) > 3:
        last_three = whole[-3:]
        remaining = whole[:-3]

        remaining = ",".join(
            [remaining[max(0, i-2):i]
             for i in range(len(remaining), 0, -2)][::-1]
        )

        whole = remaining + "," + last_three

    return whole + "." + decimal


if st.button("Predict Price"):

    prediction_log = model.predict(input_data)[0]
    predicted_charge = np.expm1(prediction_log)

    st.metric(
        label="Predicted Charges",
        value=f"₹ {indian_format(predicted_charge)}"
    )