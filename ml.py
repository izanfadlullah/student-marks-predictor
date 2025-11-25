import streamlit as st
import pickle 
import numpy as np
import warnings
warnings.filterwarnings("ignore")

st.set_page_config(page_title="Marks Prediction",page_icon="0")
st.title("Student Marks Predictor")
st.write("Enter the Number of Hours (1-10) in a  day and **Click Predict** to see the predicted Marks" )

# Load The Model

def load_model(path:str="model.pkl"):
    with open(path,"rb") as f:
        model = pickle.load(f)
    return model

try:
    load_model("model.pkl")
except Exception as e:
    st.write(e)
    st.stop()

hours = st.number_input(label="Hours_studied",
                        min_value=1.0,
                        max_value=10.0,
                        value=1.0,
                        step=0.1,
                        format="%.1f")

# Predict Button
if st. button("Predict Button"):
    try:
        X = np.array([[hours]])
        prediction = model.predict(X)
        st.success("Predicted Marks:{predicted_marks:.1f}")
        st.balloons()
    except Exception as e:
        st.error("Prediction failed : {e}")