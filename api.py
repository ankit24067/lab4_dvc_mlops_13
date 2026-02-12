# api.py

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import logging
from notify import send_email

app = FastAPI(title="Lab 4 Model API")

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

MODEL_PATH = "models/model.pkl"

try:
    model = joblib.load(MODEL_PATH)
    logging.info("Model loaded successfully")
except Exception as e:
    model = None
    logging.error("Model loading failed")
    send_email(
        "🚨 Lab4 API Alert",
        f"Failed to load model.\nError: {e}"
    )

class InputData(BaseModel):
    feature1: float
    feature2: float
    feature3: float

@app.post("/predict")
def predict(data: InputData):
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")

    try:
        X = [[data.feature1, data.feature2, data.feature3]]
        prediction = model.predict(X)

        return {"prediction": prediction.tolist()}

    except Exception as e:
        logging.exception("Prediction failed")
        send_email(
            "🚨 Lab4 API Runtime Alert",
            f"Prediction error occurred.\nError: {e}"
        )
        raise HTTPException(status_code=500, detail="Prediction failed")

@app.get("/health")
def health():
    return {"status": "running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
