import streamlit as st

st.title("BMI Calculator")
st.write("Calculate Body Mass Index")

col1, col2 = st.columns(2)

height_cm = col1.number_input("Height (cm)", min_value=100, max_value=250, value=170)

weight_kg = col2.number_input("Weight (kg)", min_value=20, max_value=200, value=65)
col3,col4=st.columns(2)
if st.button("Calculate BMI"):
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)

    col3.success(f"BMI is: {bmi:.2f}")
    if bmi<=18.5:
        col4.success("UNDER WEIGHT")
    elif bmi<=22.9:
        col4.success("NORMAL")
    elif bmi<=24.9:
        col4.success("OVERWEIGHT")
    else:
        col4.success("OBESE")