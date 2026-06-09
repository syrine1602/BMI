#BMI calculator 
import streamlit as st
st.set_page_config(page_title="BMI",layout='wide')
st.title("Welcome to BMI calculator")
weight=st.number_input("Enter your weight in (kg)",step=0.5)
metric=st.radio("Select your height format",['cms','meters','feet'])
if metric=="cms":
    height=st.number_input(f"Enter your height in {metric}",step=0.5)
    height*=0.01
elif metric=="meters":
    height=st.number_input(f"Enter your height in {metric}",step=0.5)
else:
    height=st.number_input(f"Enter your height in {metric}",step=0.5)
    height*=0.3048
if height:
    BMI=weight/height**2
    st.text(f"Your BMI index is{BMI}")
    if BMI<16:
        st.error("Your re Extremely underweight")
    elif BMI>=16 and BMI<=18.5:
        st.warning("Your are underweight")
    elif BMI>=18.5 and BMI<=25:
        st.success("healthy")
    elif BMI>=25 and BMI<=30:
        st.warning("Your are overweight")
    else:
        st.error("Extremly overweight")
