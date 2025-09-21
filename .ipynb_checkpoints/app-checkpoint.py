import streamlit as st
import numpy as np
from sklearn.preprocessing import StandardScaler
import joblib

scaler = StandardScaler()

st.title("Restaurant Rating Prediction App")
st.set_page_config(layout = "wide")

st.caption("This app helps you to predict a restaurants review calss")

st.divider()
averagecost = st.number_input("Please enter the estimated average cost for two", min_value=50, max_value=99999, value= 1000, step = 200)

tablebooking = st.selectbox("Restaurant has table booking?", ["Yes", "No"])
onlinedelivery = st.selectbox("Restaurant has online booking?", ["Yes", "No"])

pricerange = st.selectbox("What is the price range (1 cheapest , 4 Most expansive")