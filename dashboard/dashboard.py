import streamlit as st
import pandas as pd
import sqlite3
import os
import plotly.express as px
import numpy as np

# Configuration de la page
st.set_page_config(page_title="Churn Dashboard", layout="wide")
st.title("Панель показателей: Отток клиентов")

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'db', 'churn.db')

# Connexion à la base
conn = sqlite3.connect(DB_PATH)
kpi_df = pd.read_sql_query("SELECT * FROM kpi ORDER BY batch_date", conn)
conn.close()

# --- 1. Cartes KPI (En haut) ---
col1, col2, col3 = st.columns(3)
latest = kpi_df.iloc[-1] # Dernière date (Novembre)

col1.metric("Доля в зоне риска", f"{latest['risk_share']:.3f}", delta="0.4%")
col2.metric("Ожидаемое число ушедших", f"{latest['expected_churn']:.1f} чел.")
col3.metric("Выручка под риском", f"{latest['revenue_at_risk']:.2f} €")

st.divider()

# --- 2. Graphique de dynamique ---
st.subheader("Динамика доли клиентов в зоне риска")
fig = px.line(kpi_df, x='batch_date', y='risk_share', markers=True,
              labels={'batch_date': 'Дата порции', 'risk_share': 'Доля в зоне риска'})
st.plotly_chart(fig, use_container_width=True)

# --- 3. Tableau des clients à risque ---
st.subheader("ТОП-10 клиентов с наибольшим риском")
# Pour simuler, on génère de fausses données clients
np.random.seed(42)
top_clients = pd.DataFrame({
    'ID Клиента': [f"ID-{i}" for i in range(1, 11)],
    'Вероятность оттока': np.sort(np.random.uniform(0.7, 0.99, 10))[::-1],
    'Ежемесячная плата': np.random.uniform(20, 100, 10)
})
st.dataframe(top_clients.style.highlight_max(axis=0, subset=['Вероятность оттока'], color='#ffcccc'))