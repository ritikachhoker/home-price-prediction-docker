import streamlit as st
import requests
import os

API_URL = os.getenv("API_URL", "http://localhost:8000/predict")

st.title("Ames Housing Price Prediction")
st.markdown("Enter house details below: ")

# Input fields
LotFrontage= st.number_input("Lot Frontage",value=200)
LotArea= st.number_input("Lot Area",value=500)
OverallQual= st.number_input("Overall Quality between 3-9",value=4)
OverallCond= st.number_input("Overall Condition between 3-9",value=4)
YearBuilt= st.number_input("Year Built",value=2000,max_value=2025)
YearRemodAdd= st.number_input("Year Remodeled",value=2000,max_value=2025)
TotalBsmtSF= st.number_input("Total Basement Square Feet",value=0)
GrLivArea= st.number_input("Ground Living Area",value=0)
FullBath= st.number_input("Full Baths",value=0)
GarageArea= st.number_input("Garage Area",value=0)
FirstFlrSF= st.number_input("First Floor Square Feet",value=0)
Neighborhood= st.selectbox("Neighbourhood",options=['CollgCr', 'Veenker', 'Crawfor', 'NoRidge', 'Mitchel', 'Somerst',  'NWAmes','OldTown', 'BrkSide',  'Sawyer', 'NridgHt',   'NAmes', 'SawyerW',  'IDOTRR','MeadowV', 'Edwards',  'Timber', 'Gilbert', 'StoneBr', 'ClearCr', 'NPkVill','Blmngtn',  'BrDale',   'SWISU', 'Blueste'])

if st.button("Predict Price"):
    input_data = {
        "LotFrontage": LotFrontage,
        "LotArea": LotArea,
        "OverallQual": OverallQual,
        "OverallCond": OverallCond,
        "YearBuilt": YearBuilt,
        "YearRemodAdd": YearRemodAdd,
        "TotalBsmtSF": TotalBsmtSF,
        "GrLivArea": GrLivArea,
        "FullBath": FullBath,
        "GarageArea": GarageArea,
        "1stFlrSF": FirstFlrSF,
        "Neighborhood": Neighborhood
    }
    try:
        response = requests.post(API_URL, json=input_data)

        if response.status_code == 200:
            result = response.json()
            st.success(f"Predicted House Price: ${result['predicted_price']}")
        else:
            st.error(f"Error: {response.status_code} - {response.text}")
    except requests.RequestException as e:
        st.error(f"Error occurred while making the API request: {e}")