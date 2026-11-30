from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from pathlib import Path
import joblib
import pandas as pd
import os
import logging

#* set up logging system
os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    filename="logs/predictions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


#* Safe path resolution inside Docker container
DEFAULT_MODEL=Path(__file__).parent / "model" / "credit_risk_final_model.pkl"
MODEL_PATH=Path(os.getenv("MODEL_PATH", DEFAULT_MODEL))

#* if model file not found
if not os.path.exists(MODEL_PATH):
    raise RuntimeError(f"Model file not found at {MODEL_PATH}")

#* load saved model
model = joblib.load(MODEL_PATH)

app = FastAPI(title="Credit Risk Final Model")


class ModelInput(BaseModel):
    income: float = Field(..., gt=0, description="Monthly/Annual income must be positive")
    credit_score: int = Field(..., ge=300, le=900, description="Credit score between 300 and 900")
    existing_loans: int = Field(..., ge=0, description="Number of active loans")

    model_config = {
        "json_schema_extra": {
            "example": {"income": 50000, "credit_score": 600, "existing_loans": 2}
        }
    }


class ModelOutput(BaseModel):
    Prediction: str
    Being_Defaulter_Percentage: float


@app.get("/health")
def health_check():
    return {"status": "healthy", "model_loaded": True}


@app.post("/predict", response_model=ModelOutput)
def prediction(data: ModelInput):
    try:
        input_df = pd.DataFrame(
            [[data.income, data.credit_score, data.existing_loans]],
            columns=["income", "credit_score", "existing_loans"],
        )
        result = model.predict(input_df)[0]
        probability = model.predict_proba(input_df)[0][1]


        pred_label = "Defaulter" if result == 1 else "Normal Person"
        prob_pct = round(float(probability) * 100, 4)

        logger.info(f"Input: {data.model_dump()} | Prediction: {pred_label} | Probability: {prob_pct}%")

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction Failed: {str(e)}")

    return {
        "Prediction": "Defaulter" if result == 1 else "Normal Person",
        "Being_Defaulter_Percentage": round(float(probability) * 100, 4),
    }
