import streamlit as st
import pickle

# ================= Load Models =================
model = {
    "diabetes": pickle.load(open('diabetes_model.sav', "rb")),
    "heart": pickle.load(open('heart_disease_model.sav', "rb")),
    "lungs": pickle.load(open('lungs_disease_model.sav', "rb")),
    "parkinsons": pickle.load(open('parkinsons_model.sav', "rb")),
    "thyroid": pickle.load(open('Thyroid_model.sav', "rb"))
}


def display_input(label, tooltip, key, type="text"):
    if type == "text":
        return st.text_input(label, key=key, help=tooltip)
    elif type == "number":
        return st.number_input(label, key=key, help=tooltip)


selectbox = st.selectbox(
    'Select disease to predict',
    [
        'Diabetes prediction',
        'Heart disease prediction',
        'Lungs disease prediction',
        'Parkinsons prediction',
        'Thyroid prediction'
    ]
)


if selectbox == 'Diabetes prediction':
    st.title("Diabetes Predictor")
    pregnancies = display_input("Number of Pregnancies", "Number of times pregnant", key="pregnancies", type="number")
    glucose = display_input("Glucose Level", "Plasma glucose concentration", key="glucose", type="number")
    bp = display_input("Blood Pressure", "Diastolic blood pressure (mm Hg)", key="bp", type="number")
    skin_thickness = display_input("Skin Thickness", "Triceps skin fold thickness (mm)", key="skin", type="number")
    insulin = display_input("Insulin Level", "2-Hour serum insulin (mu U/ml)", key="insulin", type="number")
    bmi = display_input("BMI", "Body mass index", key="bmi", type="number")
    dpf = display_input("Diabetes Pedigree Function", "Likelihood score from family history", key="dpf", type="number")
    age = display_input("Age", "Age in years", key="age", type="number")

    if st.button("Predict"):
        features = [[pregnancies, glucose, bp, skin_thickness, insulin, bmi, dpf, age]]
        prediction = model["diabetes"].predict(features)
        if prediction[0] == 1:
            st.error("The model predicts that the person **has diabetes**.")
        else:
            st.success("The model predicts that the person **does not have diabetes**.")


elif selectbox == 'Heart disease prediction':
    st.title("Heart Disease Predictor")
    age = display_input("Age", "Age in years", key="h_age", type="number")
    sex = display_input("Sex (0 = Female, 1 = Male)", "Gender", key="sex", type="number")
    cp = display_input("Chest Pain Type (0-3)", "Chest pain type", key="cp", type="number")
    trestbps = display_input("Resting BP", "Resting blood pressure", key="trestbps", type="number")
    chol = display_input("Cholesterol", "Serum cholesterol (mg/dl)", key="chol", type="number")
    fbs = display_input("Fasting Blood Sugar > 120 (1 = Yes, 0 = No)", "FBS", key="fbs", type="number")
    restecg = display_input("Resting ECG (0-2)", "Resting electrocardiographic results", key="restecg", type="number")
    thalach = display_input("Max Heart Rate", "Maximum heart rate achieved", key="thalach", type="number")
    exang = display_input("Exercise Induced Angina (1 = Yes, 0 = No)", "Exang", key="exang", type="number")
    oldpeak = display_input("Oldpeak", "ST depression induced by exercise", key="oldpeak", type="number")
    slope = display_input("Slope (0-2)", "Slope of the peak exercise ST segment", key="slope", type="number")
    ca = display_input("Number of Major Vessels (0-3)", "Ca", key="ca", type="number")
    thal = display_input("Thal (1-3)", "Thalassemia", key="thal", type="number")

    if st.button("Predict"):
        features = [[age, sex, cp, trestbps, chol, fbs, restecg,
                     thalach, exang, oldpeak, slope, ca, thal]]
        prediction = model["heart"].predict(features)
        if prediction[0] == 1:
            st.error("The model predicts that the person **has heart disease**.")
        else:
            st.success("The model predicts that the person **does not have heart disease**.")


elif selectbox == 'Lungs disease prediction':
    st.title("Lungs Disease Predictor")
    cough = display_input("Cough (0 = No, 1 = Yes)", "Cough symptom", key="cough", type="number")
    fever = display_input("Fever (0 = No, 1 = Yes)", "Fever symptom", key="fever", type="number")
    fatigue = display_input("Fatigue (0 = No, 1 = Yes)", "Fatigue symptom", key="fatigue", type="number")
    chest_pain = display_input("Chest Pain (0 = No, 1 = Yes)", "Chest pain", key="chest_pain", type="number")
    shortness_breath = display_input("Shortness of Breath (0 = No, 1 = Yes)", "Breathing difficulty", key="sob", type="number")
    smoking = display_input("Smoking (0 = No, 1 = Yes)", "Smoking habit", key="smoking", type="number")
    wheezing = display_input("Wheezing (0 = No, 1 = Yes)", "Wheezing sound", key="wheezing", type="number")
    weight_loss = display_input("Weight Loss (0 = No, 1 = Yes)", "Weight loss", key="weight_loss", type="number")

    if st.button("Predict"):
        features = [[cough, fever, fatigue, chest_pain, shortness_breath,
                     smoking, wheezing, weight_loss]]
        prediction = model["lungs"].predict(features)
        if prediction[0] == 1:
            st.error("The model predicts that the person **has a lung disease**.")
        else:
            st.success("The model predicts that the person **does not have a lung disease**.")

elif selectbox == 'Parkinsons prediction':
    st.title("Parkinson's Disease Predictor")
    inputs = []
    for i in range(model["parkinsons"].n_features_in_):
        inputs.append(display_input(f"Feature {i+1}", "Enter value", key=f"p{i}", type="number"))

    if st.button("Predict"):
        prediction = model["parkinsons"].predict([inputs])
        if prediction[0] == 1:
            st.error("The model predicts that the person **has Parkinson's disease**.")
        else:
            st.success("The model predicts that the person **does not have Parkinson's disease**.")

elif selectbox == 'Thyroid prediction':
    st.title("Thyroid Disease Predictor")
    inputs = []
    for i in range(model["thyroid"].n_features_in_):
        inputs.append(display_input(f"Feature {i+1}", "Enter value", key=f"t{i}", type="number"))

    if st.button("Predict"):
        prediction = model["thyroid"].predict([inputs])
        if prediction[0] == 1:
            st.error("The model predicts that the person **has thyroid disease**.")
        else:
            st.success("The model predicts that the person **does not have thyroid disease**.")