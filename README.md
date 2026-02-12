# Lab 4: DVC + MLflow + FastAPI + Email Alerts

## Objective

Build an end-to-end MLOps pipeline that:

- Versions dataset using DVC
- Tracks experiments using MLflow
- Serves model via FastAPI
- Sends email alerts on failures or poor performance
- Pushes project to GitHub

---

## Project Structure

lab4_dvc_mlflow_fastapi_email/
│
├── data/
│ ├── data.csv
│ └── data.csv.dvc
│
├── models/ (ignored)
├── mlruns/ (ignored)
├── train.py
├── api.py
├── notify.py
├── requirements.txt
├── .env (ignored)
├── .gitignore
└── README.md


---

## 1️⃣ Setup Environment

Install dependencies:
pip install -r requirements.txt


---

## 2️⃣ Initialize Git + DVC
git init
dvc init


Track dataset:

dvc add data/data.csv
git add data/data.csv.dvc .gitignore
git commit -m "Track dataset with DVC"


---

## 3️⃣ Run MLflow UI

Start MLflow tracking server:
mlflow ui --workers 1

Open in browser:
http://127.0.0.1:5000

---

## 4️⃣ Train Model (MLflow Tracking)

Run training:
python train.py

This logs:

- Parameters
- R2 Score
- Model artifact (`model.pkl`)

Run twice to compare experiments:
python train.py
python train.py


Verify in MLflow UI:
- 2 runs visible
- Metrics logged
- Artifact available

---

## 5️⃣ FastAPI Model Serving

Start API:
python -m uvicorn api:app --reload
http://127.0.0.1:8000/docs


Test prediction:

{
"feature1": 1500,
"feature2": 3,
"feature3": 7
}

---

## 6️⃣ Email Alert Setup

Create `.env` file:
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your_email@gmail.com

SMTP_PASS=your_app_password
ALERT_EMAIL=receiver_email@gmail.com


Install dotenv:
pip install python-dotenv

Email alerts trigger when:

- R2 score < threshold (training alert)
- API runtime error occurs

---

## 7️⃣ Simulating Alerts

### Training Alert

Temporarily modify:

if r2 < 1.0:

Run:

python train.py


Email will trigger.

---

### API Runtime Alert

Send invalid input:

{
"feature1": "wrong",
"feature2": 3,
"feature3": 7
}

---

## 8️⃣ GitHub Push

git add .
git commit -m "Final Lab 4 Submission"
git remote add origin <repo_url>
git branch -M main
git push -u origin main


---

## Technologies Used

- Python
- DVC
- MLflow
- FastAPI
- Scikit-learn
- Gmail SMTP

---

## Key Concepts Demonstrated

- Data versioning
- Experiment tracking
- Model artifact logging
- REST API deployment
- Production-style monitoring
- Secure credential handling

---

## Screenshots Included

- DVC tracking
- MLflow runs
- Model artifact
- FastAPI prediction
- Email alerts
- GitHub repository

---

## Author

Ankit Pandey
BSc Data Science



