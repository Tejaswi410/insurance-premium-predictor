import streamlit as st
import requests

API_URL = "https://insurance-premium-predictor-api-xr8x.onrender.com/predict/" 

st.title("🏥🛡️Insurance Premium Category Predictor")
st.markdown("Enter your details below:")

# Input fields
age = st.number_input("Age", min_value=1, max_value=119, value=30)
weight = st.number_input("Weight (kg)", min_value=1.0, value=65.0)
height = st.number_input("Height (m)", min_value=0.5, max_value=2.5, value=1.7)
gender = st.selectbox("Gender(Sex)", options= ['Male', 'Female'])
smoker = st.selectbox("Are you a smoker?", options=[True, False])
children = st.number_input("no. of children??", min_value=0, max_value=15,value=0)
region = st.selectbox(
    "Region",
    ['southwest', 'southeast', 'northwest', 'northeast']
)

if st.button("Predict Premium Category"):
    input_data = {
        "age": age,
        "weight": weight,
        "height": height,
        "gender": gender.lower(),
        "smoker": smoker,
        "children": children,
        "region": region
    }

    try:
        response = requests.post(API_URL, json=input_data)
        result = response.json()

        if response.status_code == 200 and "response" in result:
            prediction = result["response"]
            st.success(f"Predicted Insurance Premium Category: **{prediction['predicted_category']}**")
            st.write("🔎Confidence : ", prediction["confidence"])
            st.write("📊Class Probabilities: ")
            st.json(prediction["class_probabilities"])
        else:
            st.error(f"API Error: {response.status_code}")
            st.write(result)

    except requests.exceptions.ConnectionError:
        st.error("❌ Could not connect to the FastAPI server. Make sure it's running.")


st.markdown("---")
st.caption("Built with FastAPI and Streamlit. [View API Docs](https://insurance-premium-predictor-api-xr8x.onrender.com/docs)")