import streamlit as st
import pandas as pd
import plotly.express as px

model = pickle.load(open("Disease_Diagnosis.pkl", "rb"))
le = pickle.load(open("label_encoder.pkl", "rb"))

# for title/heading
st.title("Disease Prediction App")

## dropdown for Disease (d=from Labelencoder Class)
Disease_Diagnosis = st.selectbox("Input Resting Bp Level", le.classes_)

## User inputs
Cholesterol = st.number_input("Enter Cholesterol Level", min_value=126)
age = st.slider("Patient age (year)",29,77)

## Selected Desease to encode value fo prediction
encoded_model = le.transform([Disease_Diagnosis])

if st.button("Predict Disease"):
    input_data = [[encoded_model, Cholesterol,age]]
    Predicted_Disease = model.predict(input_data)
    st.success(f"Disease Diagnosed:{Predicted_Disease[]}")