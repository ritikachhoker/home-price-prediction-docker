
import streamlit as st
import requests
import os
import pandas as pd
import plotly.express as px

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Ames Housing Dashboard",
    page_icon="🏡",
    layout="wide"
)

API_URL = os.getenv("API_URL", "http://localhost:8000/predict")

# ---------------- CUSTOM DESIGN ----------------
st.markdown("""
<style>
.main {
    background-color: #f7f9fc;
}
[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
}
</style>
""", unsafe_allow_html=True)

# ---------------- DATA LOADING ----------------
@st.cache_data
def load_data(file):
    return pd.read_csv(file)

st.sidebar.title("🏡 Ames Housing")
st.sidebar.caption("House Price Prediction System")

page = st.sidebar.radio(
    "Navigation",
    ["Overview", "Data Analytics", "Price Prediction"]
)

st.sidebar.markdown("---")
st.sidebar.info("Machine Learning Project | Ames Housing Dataset")

# Try loading an existing dataset
dataset = None

possible_files = [
    "data/train.csv",
    "train.csv",
    "data/AmesHousing.csv",
    "AmesHousing.csv",
    "data/ames.csv",
    "ames.csv"
]

for file in possible_files:
    if os.path.exists(file):
        try:
            dataset = load_data(file)
            break
        except Exception:
            pass

# Allow uploading dataset
if dataset is None:
    uploaded_file = st.sidebar.file_uploader(
        "Upload Ames Housing CSV",
        type=["csv"]
    )
    if uploaded_file is not None:
        dataset = pd.read_csv(uploaded_file)

# ---------------- OVERVIEW PAGE ----------------
if page == "Overview":

    st.title("🏡 Ames Housing Dashboard")
    st.markdown(
        "### Welcome to the Ames House Price Prediction System"
    )

    st.write(
        "This project uses Machine Learning to estimate house "
        "prices based on different property features."
    )

    if dataset is not None:

        st.subheader("📊 Dataset Overview")

        total_houses = len(dataset)
        total_features = len(dataset.columns)

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Total Houses", f"{total_houses:,}")
        c2.metric("Total Features", total_features)

        if "SalePrice" in dataset.columns:
            c3.metric(
                "Average Price",
                f"${dataset['SalePrice'].mean():,.0f}"
            )
            c4.metric(
                "Median Price",
                f"${dataset['SalePrice'].median():,.0f}"
            )
        else:
            c3.metric("Average Price", "N/A")
            c4.metric("Median Price", "N/A")

        st.markdown("---")

        st.subheader("📋 Dataset Preview")
        st.dataframe(dataset.head(10), use_container_width=True)

        st.subheader("📌 Dataset Information")

        col1, col2 = st.columns(2)

        with col1:
            st.write("**Dataset Shape**")
            st.write(f"Rows: {dataset.shape[0]}")
            st.write(f"Columns: {dataset.shape[1]}")

        with col2:
            st.write("**Missing Values**")
            st.write(f"Total Missing Values: {dataset.isnull().sum().sum()}")

    else:
        st.warning(
            "Upload your Ames Housing CSV from the sidebar "
            "to display actual dataset statistics."
        )

    st.markdown("---")

    st.subheader("⚙️ Project Information")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        **Technologies Used**

        - Python
        - Pandas and NumPy
        - Scikit-learn
        - FastAPI
        - Streamlit
        - Machine Learning
        """)

    with col2:
        st.markdown("""
        **Project Workflow**

        1. Data Collection
        2. Exploratory Data Analysis
        3. Data Preprocessing
        4. Model Training
        5. Model Evaluation
        6. Price Prediction through API
        """)

# ---------------- DATA ANALYTICS PAGE ----------------
elif page == "Data Analytics":

    st.title("📈 Data Analytics")
    st.markdown("### Explore housing data through interactive charts")

    if dataset is not None:

        if "SalePrice" not in dataset.columns:
            st.error("The uploaded dataset must contain a SalePrice column.")
            st.stop()

        # Price distribution
        st.subheader("1. Sale Price Distribution")

        fig1 = px.histogram(
            dataset,
            x="SalePrice",
            nbins=40,
            title="Distribution of House Prices",
            labels={"SalePrice": "Sale Price"},
            color_discrete_sequence=["#3498db"]
        )

        st.plotly_chart(fig1, use_container_width=True)

        # Living area vs price
        st.subheader("2. Living Area vs Sale Price")

        if "GrLivArea" in dataset.columns:

            fig2 = px.scatter(
                dataset,
                x="GrLivArea",
                y="SalePrice",
                title="Living Area vs House Price",
                labels={
                    "GrLivArea": "Living Area (sq ft)",
                    "SalePrice": "Sale Price"
                },
                color="SalePrice",
                color_continuous_scale="Blues"
            )

            st.plotly_chart(fig2, use_container_width=True)

        # Quality vs average price
        st.subheader("3. Overall Quality vs Average Price")

        if "OverallQual" in dataset.columns:

            quality_data = (
                dataset.groupby("OverallQual")["SalePrice"]
                .mean()
                .reset_index()
            )

            fig3 = px.bar(
                quality_data,
                x="OverallQual",
                y="SalePrice",
                title="Average House Price by Overall Quality",
                labels={
                    "OverallQual": "House Quality",
                    "SalePrice": "Average Price"
                },
                color="SalePrice",
                color_continuous_scale="Blues"
            )

            st.plotly_chart(fig3, use_container_width=True)

        # Correlation heatmap
        st.subheader("4. Feature Correlation Heatmap")

        numeric_data = dataset.select_dtypes(include="number")

        if not numeric_data.empty:

            corr = numeric_data.corr()

            fig4 = px.imshow(
                corr,
                text_auto=".2f",
                aspect="auto",
                color_continuous_scale="RdBu_r",
                title="Correlation Between Numerical Features"
            )

            st.plotly_chart(fig4, use_container_width=True)

    else:
        st.warning(
            "Please upload your Ames Housing CSV using the sidebar "
            "to display the analytics charts."
        )

# ---------------- PRICE PREDICTION PAGE ----------------
elif page == "Price Prediction":

    st.title("🏠 House Price Prediction")

    st.markdown(
        "Enter the house details below to estimate its market price."
    )

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("📐 Property Details")

        LotFrontage = st.number_input(
            "Lot Frontage",
            min_value=0,
            value=200
        )

        LotArea = st.number_input(
            "Lot Area",
            min_value=0,
            value=500
        )

        OverallQual = st.number_input(
            "Overall Quality (3-9)",
            min_value=3,
            max_value=9,
            value=4
        )

        OverallCond = st.number_input(
            "Overall Condition (3-9)",
            min_value=3,
            max_value=9,
            value=4
        )

        YearBuilt = st.number_input(
            "Year Built",
            min_value=1800,
            max_value=2025,
            value=2000
        )

        YearRemodAdd = st.number_input(
            "Year Remodeled",
            min_value=1800,
            max_value=2025,
            value=2000
        )

    with col2:

        st.subheader("🏡 House Features")

        TotalBsmtSF = st.number_input(
            "Total Basement Square Feet",
            min_value=0,
            value=0
        )

        GrLivArea = st.number_input(
            "Ground Living Area",
            min_value=0,
            value=0
        )

        FullBath = st.number_input(
            "Full Bathrooms",
            min_value=0,
            value=0
        )

        GarageArea = st.number_input(
            "Garage Area",
            min_value=0,
            value=0
        )

        FirstFlrSF = st.number_input(
            "First Floor Square Feet",
            min_value=0,
            value=0
        )

        Neighborhood = st.selectbox(
            "Neighborhood",
            options=[
                'CollgCr', 'Veenker', 'Crawfor', 'NoRidge',
                'Mitchel', 'Somerst', 'NWAmes', 'OldTown',
                'BrkSide', 'Sawyer', 'NridgHt', 'NAmes',
                'SawyerW', 'IDOTRR', 'MeadowV', 'Edwards',
                'Timber', 'Gilbert', 'StoneBr', 'ClearCr',
                'NPkVill', 'Blmngtn', 'BrDale', 'SWISU',
                'Blueste'
            ]
        )

    st.markdown("---")

    if st.button("🔍 Predict House Price", use_container_width=True):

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

            with st.spinner("Predicting house price..."):

                response = requests.post(
                    API_URL,
                    json=input_data,
                    timeout=30
                )

            if response.status_code == 200:

                result = response.json()
                price = float(result["predicted_price"])

                st.success("Prediction Completed Successfully!")

                st.subheader("Estimated House Price")

                st.metric(
                    "Predicted Price",
                    f"${price:,.2f}"
                )

                st.balloons()

            else:
                st.error(
                    f"Error: {response.status_code} - {response.text}"
                )

        except requests.RequestException as e:

            st.error(f"API Connection Error: {e}")

    st.markdown("---")

    st.caption(
        "Note: This prediction is an estimated value generated "
        "by the trained Machine Learning model."
    )