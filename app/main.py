import logging
import os
from pathlib import Path

import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

#* set up logging system
os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    filename="logs/predictions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

#* create a logger tagged with this module's name
logger = logging.getLogger(__name__)


#* set model path 
MODEL_PATH=Path(__file__).parent / "model" / "credit_risk_final_model.pkl"


#* if model file not found
if not MODEL_PATH.exists():
    raise RuntimeError(f"Model file not found at {MODEL_PATH}")

#* load saved model
model = joblib.load(MODEL_PATH)

app = FastAPI(title="Credit Risk Final Model")

#* validate incoming user input data
class ModelInput(BaseModel):
    income: float = Field(..., gt=0, description="Monthly/Annual income must be positive")
    credit_score: int = Field(..., ge=300, le=900, description="Credit score between 300 and 900")
    existing_loans: int = Field(..., ge=0, description="Number of active loans")

    #* example input for swagger UI 
    model_config = {
        "json_schema_extra": {
            "example": {"income": 50000, "credit_score": 600, "existing_loans": 2}
        }
    }

#* define API prediction response structure
class ModelOutput(BaseModel):
    Prediction: str
    Defaulter_Percentage: float

#* /get endpoint to check api health 
@app.get("/health")
def health_check():
    return {"status": "healthy", "model_loaded": True}

#* /predict endpoint for prediction
@app.post("/predict", response_model=ModelOutput)
def prediction(data: ModelInput):
    try:

        #* convert into dataframe (use 2D array here because scikit learn needs 2D array)
        input_df = pd.DataFrame(
            [[data.income, data.credit_score, data.existing_loans]],
            columns=["income", "credit_score", "existing_loans"],
        )

        #* get first value from prediction array
        result = model.predict(input_df)[0]

        #* get probability of being a defaulter (class 1)
        probability = model.predict_proba(input_df)[0][1]

        #* set up prediction label
        pred_label = "Defaulter" if result == 1 else "Normal Person"

        #* calculate defaulter percentage
        prob_pct = round(float(probability) * 100, 4)

        #* log successful prediction details to prediction.log
        logger.info(f"Input: {data.model_dump()} | Prediction: {pred_label} | Probability: {prob_pct}%")

    except Exception as e: # noqa: BLE001

        #* log prediction error for debugging 
        logger.error(f"Prediction failed :{e!s}")

        raise HTTPException(status_code=500, detail=f"Prediction Failed: {e!s}")

    #* return prediciton and defaulter percentage
    return {
        "Prediction": pred_label,
        "Defaulter_Percentage": prob_pct,
    }
