import streamlit as st
import pickle 

model={
    "diabetes":pickle.load(open('diabetes_model.sav',"rb")),
    "heart":pickle.load(open('heart_disease_model.sav',"rb")),
    "lungs":pickle.load(open('lungs_disease_model.sav',"rb")),
    "parkinsons":pickle.load(open('parkinsons_model.sav',"rb")),
    "Thyroid":pickle.load(open('Thyroid_model.sav',"rb")) 
}


selectbox=st.selectbox(
    'select disease to predict',
    [
        'Diabetes prediction',
        'heart disease prediction',
        'lungs disease prediction',
        'parkinsons prediction',
        'thyroid prediction'
    ]
)


def display_input(label,tooltip,key,type="text"):
    if type=="text":
        return st.text_input(label, key=key,help=tooltip)
    elif type=="number":
        return st.number_input(label,key=key,help=tooltip)
    
if selectbox == 'Diabetes prediction':
    st.title("Diabetes Predictor")
    st.write("Enter the details below:")

    pregnancies = display_input("Number of Pregnancies", "Number of times pregnant", key="pregnancies", type="number")
    glucose = display_input("Glucose Level", "Plasma glucose concentration", key="glucose", type="number")
    bp = display_input("Blood Pressure", "Diastolic blood pressure (mm Hg)", key="bp", type="number")
    skin_thickness = display_input("Skin Thickness", "Triceps skin fold thickness (mm)", key="skin", type="number")
    insulin = display_input("Insulin Level", "2-Hour serum insulin (mu U/ml)", key="insulin", type="number")
    bmi = display_input("BMI", "Body mass index", key="bmi", type="number")
    dpf = display_input("Diabetes Pedigree Function", "Function that scores likelihood based on family history", key="dpf", type="number")
    age = display_input("Age", "Age in years", key="age", type="number")

    if st.button("Predict"):
        features = [[pregnancies, glucose, bp, skin_thickness, insulin, bmi, dpf, age]]
        prediction = model["diabetes"].predict(features)
        if prediction[0] == 1:
            st.error("The model predicts that the person **has diabetes**.")
        else:
            st.success("The model predicts that the person **does not have diabetes**.")