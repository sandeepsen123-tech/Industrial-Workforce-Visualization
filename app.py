import streamlit as st
import pandas as pd

st.title("Industrial Workforce Dashboard")

st.write("App Started ✅")

try:
    df = pd.read_csv("final_data.csv", encoding='latin1')
    st.write("Data Loaded ✅")
    st.write(df.head())

except Exception as e:
    st.error(f"Error loading data: {e}")

# 📋 Table
st.dataframe(filtered)
st.write("App Started ✅")
st.write(df.head())