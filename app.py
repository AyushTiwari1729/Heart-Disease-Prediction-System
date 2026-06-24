import streamlit as st
import pandas as pd
import numpy as np
import pickle 
import base64

st.title("Heart Disease Prediction App")
tab1, tab2, tab3 = st.tabs(["Predict", "Bulk Predict", " Model info"])

with tab1:
    Age = st.number_input("Age(years)", min_value=0, max_value=150)
    Sex = st.selectbox("Sex", ["Male", "Female"])
    ChestPainType = st.selectbox("Chest Pain Type", ["Typical Angina", "Atypical Angina", "Non-anginal Pain", "Asymptomatic"])
    RestingBP = st.number_input("Resting Blood Pressure(mm Hg)", min_value=0, max_value=300)

    Cholesterol = st.number_input("Serum Cholesterol(mg/dl)", min_value=0)
    FastingBS = st.selectbox("Fasting Blood Sugar > 120 mg/dl", ["Yes", "No"])

    RestingECG = st.selectbox("Resting Electrocardiographic Results", ["Normal", "ST-T wave abnormality", "Left ventricular hypertrophy"])
    MaxHR = st.number_input("Maximum Heart Rate Achieved", min_value=60, max_value=220)

    ExerciseAngina = st.selectbox("Exercise Induced Angina", ["Yes", "No"])
    Oldpeak = st.number_input("Oldpeak", min_value=0.0, max_value=10.0)
    ST_Slope = st.selectbox("ST_Slope of the peak exercise ST segment", ["Upsloping", "Flat", "Downsloping"])

    # convert categorical variables to numerical
    Sex = 0 if Sex == " Male" else 1
    ChestPainType = {"Typical Angina": 0, "Atypical Angina": 1, "Non-anginal Pain": 2, "Asymptomatic": 3}[ChestPainType]
    FastingBS = 1 if FastingBS == "Yes" else 0

    RestingECG = {"Normal": 0, "ST-T wave abnormality": 1, "Left ventricular hypertrophy": 2}[RestingECG]
    ExerciseAngina = 1 if ExerciseAngina == "Yes" else 0
    ST_Slope = {"Upsloping": 0, "Flat": 1, "Downsloping": 2}[ST_Slope]        

    # create a dataframe for the input data
    input_data = pd.DataFrame({
        "Age": [Age],
        "Sex": [Sex],
        "ChestPainType": [ChestPainType],
        "RestingBP": [RestingBP],
        "Cholesterol": [Cholesterol],
        "FastingBS": [FastingBS],
        "RestingECG": [RestingECG],
        "MaxHR": [MaxHR],
        "ExerciseAngina": [ExerciseAngina],
        "Oldpeak": [Oldpeak],
        "ST_Slope": [ST_Slope]
    })

    algonames = ["Decision Tree", "Logistic Regression", "Random Forest", "Support Vector Machine"]
    modelnames = ["tree.pkl", "LogisticR.pkl", "RandomForest.pkl", "SVM.pkl"]

    predictions = []
    def predict_heart_disease(data):
        for modelname in modelnames:
            model = pickle.load(open(modelname, "rb"))
            prediction = model.predict(data)
            predictions.append(prediction)
        return predictions
    
    # create a button to make predictions
    if st.button("Predict"):
        st.subheader("Results:")
        st.markdown("-----------------------------------")

        result = predict_heart_disease(input_data)

        for i in range(len(predictions)):
            st.subheader(algonames[i])
            if result[i][0] == 0:
                st.write("No Heart Disease Detected")
            else:
                st.write("Heart Disease Detected")
            st.markdown("-----------------------------------")

            

