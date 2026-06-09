import requests
import streamlit as st

st.title("Penguin Species Prediction")
st.subheader("Enter penguin parameters:")
bill_length_mm = st.number_input("Bill length, mm", value=39.1)
bill_depth_mm = st.number_input("Bill depth, mm", value=18.7)
flipper_length_mm = st.number_input("Flipper length, mm", value=181.0)
body_mass_g = st.number_input("Body mass, g", value=3750.0)
island = st.selectbox("Island", ["Biscoe", "Dream", "Torgersen"])

if st.button("Predict"):
    data = {
        "bill_length_mm": bill_length_mm,
        "bill_depth_mm": bill_depth_mm,
        "flipper_length_mm": flipper_length_mm,
        "body_mass_g": body_mass_g,
        "island_Biscoe": island == "Biscoe",
        "island_Dream": island == "Dream",
        "island_Torgersen": island == "Torgersen"
        }
    try:
        response = requests.post("http://127.0.0.1:5000/predict_model", json=data)
        result = response.json()
        st.success(f"Predicted species: {result['prediction']}")
    except Exception:
        st.error("API connection error")

st.write("")
st.write("")

st.subheader("Prediction History")
try:
    history_response = requests.get("http://127.0.0.1:5000/history")
    if history_response.status_code == 200:
        history_data = history_response.json()
        if len(history_data) > 0:
            st.dataframe(history_data)
        else:
            st.write("No predictions")
    else:
        st.error("Load history error")
except Exception:
    st.error("API connection error")