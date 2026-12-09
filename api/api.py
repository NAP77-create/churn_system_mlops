from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3
import os
import pandas as pd
import numpy as np

app = FastAPI(title="Churn Prediction API")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'db', 'churn.db')

class ClientData(BaseModel):
    tenure: int
    MonthlyCharges: float
    Contract: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(client: ClientData):
    # Simulation de prédiction basée sur des règles simples pour la démo
    proba = 0.85 if client.Contract == "Month-to-month" else 0.3
    return {"churn_proba": proba, "at_risk": 1 if proba > 0.5 else 0}

@app.get("/kpi")
def get_kpi():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query("SELECT * FROM kpi ORDER BY batch_date DESC LIMIT 1", conn)
    conn.close()
    return df.to_dict(orient="records")[0]