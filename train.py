# train.py

import pandas as pd
import joblib
import mlflow
import mlflow.sklearn
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from notify import send_email
import logging
import os

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

def main():
    logging.info("=== Lab 4: Training Started ===")

    # Optional: enable MLflow UI
    # mlflow.set_tracking_uri("http://127.0.0.1:5000")

    mlflow.set_experiment("Lab4_Experiment")

    with mlflow.start_run():

        # Load dataset
        data_path = "data/data.csv"
        df = pd.read_csv(data_path)

        X = df[["feature1", "feature2", "feature3"]]
        y = df["price"]

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )

        model = LinearRegression()
        model.fit(X_train, y_train)

        preds = model.predict(X_test)
        r2 = r2_score(y_test, preds)

        logging.info(f"R2 Score: {r2:.4f}")

        # Log to MLflow
        mlflow.log_param("model_type", "LinearRegression")
        mlflow.log_param("test_size", 0.2)
        mlflow.log_metric("r2_score", r2)

        # Save model
        os.makedirs("models", exist_ok=True)
        model_path = "models/model.pkl"
        joblib.dump(model, model_path)
        mlflow.log_artifact(model_path)

        # Email alert condition
        if r2 < 0.5:
            send_email(
                "🚨 Lab4 Training Alert",
                f"Model performance below threshold.\nR2 Score: {r2:.4f}"
            )

    logging.info("=== Lab 4: Training Completed ===")

if __name__ == "__main__":
    main()
