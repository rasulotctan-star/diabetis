import streamlit as st
import numpy as np
import pickle

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Diabetes Prediction App",
    page_icon="🩺",
    layout="centered"
)

# ---------------- MODEL LOAD ----------------
# model.pkl faylı training kodundan pickle ilə saxlanmalıdır
model = pickle.load(open("model.pkl", "rb"))

# ---------------- TITLE ----------------
st.title("🩺 Diabetes Prediction App")
st.write("Xəstədə diabet olub-olmadığını təxmin edir.")

# ---------------- INPUT FIELDS ----------------
pregnancies = st.number_input(
    "Pregnancies (Hamiləlik sayı)",
    min_value=0,
    max_value=20,
    value=1
)

glucose = st.number_input(
    "Glucose (Qlükoza səviyyəsi)",
    min_value=1,
    max_value=300,
    value=120
)

blood_pressure = st.number_input(
    "Blood Pressure (Qan təzyiqi)",
    min_value=1,
    max_value=200,
    value=70
)

skin_thickness = st.number_input(
    "Skin Thickness (Dəri qalınlığı)",
    min_value=1,
    max_value=100,
    value=20
)

insulin = st.number_input(
    "Insulin (İnsulin səviyyəsi)",
    min_value=1,
    max_value=900,
    value=80
)

bmi = st.number_input(
    "BMI (Bədən Kütlə İndeksi)",
    min_value=1.0,
    max_value=70.0,
    value=25.0,
    step=0.1
)

diabetes_pedigree = st.number_input(
    "Diabetes Pedigree Function",
    min_value=0.0,
    max_value=3.0,
    value=0.5,
    step=0.01
)

age = st.number_input(
    "Age (Yaş)",
    min_value=1,
    max_value=120,
    value=30
)

# ---------------- PREDICTION ----------------
if st.button("🔍 Predict"):
    # Modelə veriləcək məlumat
    input_data = np.array([[
        pregnancies,
        glucose,
        blood_pressure,
        skin_thickness,
        insulin,
        bmi,
        diabetes_pedigree,
        age
    ]])

    # Proqnoz
    prediction = model.predict(input_data)[0]

    # Ehtimal (probability)
    probability = model.predict_proba(input_data)[0][1]

    # Nəticə
    if prediction == 1:
        st.error("⚠️ Nəticə: Şəxs diabet ola bilər.")
    else:
        st.success("✅ Nəticə: Şəxs diabet deyil.")

    # Ehtimal faizi
    st.write(f"📊 Diabetes ehtimalı: **{probability * 100:.2f}%**")
