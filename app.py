import streamlit as st
import numpy as np
from model import train
#title
st.title("Hello World Ai App")
st.subheader("A simple Ai App")

#Train model
model=train()
st.sidebar.header("Import Features")
input_values=st.slider("Choose value of x: ", 1,10,1)

#Prediction
input_array=np.array([[input_values]])
Prediction=model.predict(input_array)

#Display result
st.write(f"###Input values: {input_values}")
st.write(f"###Output values: {Prediction[0]:.2f}")