
from pathlib import Path
import pickle

import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field


app = FastAPI(title="Ames Housing Price Prediction API")

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "model.pkl"

with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)


# Input validation
class HouseFeatures(BaseModel):
    LotFrontage: float = Field(gt=0)
    LotArea: float = Field(gt=0)
    OverallQual: int = Field(ge=1, le=10)
    OverallCond: int = Field(ge=1, le=10)
    YearBuilt: int = Field(ge=1800, le=2026)
    YearRemodAdd: int = Field(ge=1800, le=2026)
    TotalBsmtSF: float = Field(ge=0)
    GrLivArea: float = Field(gt=0)
    FullBath: int = Field(ge=0)
    GarageArea: float = Field(ge=0)
    FirstFlrSF: float = Field(gt=0, alias="1stFlrSF")
    Neighborhood: str


@app.get("/")
def home():
    return {"message": "Ames Housing API is running!"}


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "model_loaded": model is not None
    }


@app.post("/predict")
def predict(data: HouseFeatures):
    input_data = pd.DataFrame(
        [data.model_dump(by_alias=True)]
    )

    prediction = model.predict(input_data)[0]

    return {
        "predicted_price": round(float(prediction), 2)
    }


