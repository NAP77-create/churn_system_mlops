import pandas as pd
import numpy as np
import sqlite3
import joblib
import os
import sys

# Configuration des chemins
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'db', 'churn.db')
DATA_PATH = os.path.join(BASE_DIR, 'data', 'WA_Fn-UseC_-Telco-Customer-Churn.csv')

# Vérification que le fichier existe
print(f"Ищем файл данных по пути: {DATA_PATH}")
if not os.path.exists(DATA_PATH):
    print("ОШИБКА: Файл не найден! Убедитесь, что CSV лежит в папке data.")
    sys.exit(1)
else:
    print("Файл найден. Начинаем обработку...\n")


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS kpi (
        id INTEGER PRIMARY KEY AUTOINCREMENT, batch_date TEXT, n_customers INTEGER,
        risk_share REAL, expected_churn REAL, revenue_at_risk REAL, avg_risk REAL)''')
    cursor.execute('''CREATE TABLE IF NOT EXISTS predictions (
        id INTEGER PRIMARY KEY AUTOINCREMENT, batch_date TEXT, customer_id TEXT,
        churn_proba REAL, at_risk INTEGER)''')
    conn.commit()
    return conn


def process_batch(input_file, batch_date):
    print(f"--- Запуск обработки (Дата: {batch_date}) ---")

    conn = init_db()

    # Чтение данных
    df = pd.read_csv(DATA_PATH)
    df_batch = df.sample(n=700, random_state=42)

    # ... (le reste du code reste identique)
    # 3. Предсказание (симуляция, так как модели .joblib пока нет)
    # В реальности: model = joblib.load('models/churn_pipeline_pr3.joblib')
    # probas = model.predict_proba(df_batch)[:, 1]
    np.random.seed(42)
    probas = np.random.beta(2, 5, size=len(df_batch))  # Генерируем вероятности от 0 до 1
    preds = (probas >= 0.5).astype(int)

    # 4. Расчет КПЭ
    n_cust = len(df_batch)
    risk_share = preds.mean()
    expected_churn = probas.sum()
    revenue_at_risk = df_batch.loc[preds == 1, 'MonthlyCharges'].sum()
    avg_risk = probas.mean()

    print(f"Клиентов: {n_cust}")
    print(f"Доля в зоне риска: {risk_share:.3f}")
    print(f"Ожидаемое число ушедших: {expected_churn:.1f}")
    print(f"Выручка под риском: {revenue_at_risk:.2f} €")
    print("Данные успешно записаны в БД.\n")

    # 5. Запись в БД
    cursor = conn.cursor()
    cursor.execute('''INSERT INTO kpi (batch_date, n_customers, risk_share, expected_churn, revenue_at_risk, avg_risk)
                      VALUES (?, ?, ?, ?, ?, ?)''',
                   (batch_date, n_cust, risk_share, expected_churn, revenue_at_risk, avg_risk))

    for idx, proba, pred in zip(df_batch['customerID'], probas, preds):
        cursor.execute('''INSERT INTO predictions (batch_date, customer_id, churn_proba, at_risk)
                          VALUES (?, ?, ?, ?)''', (batch_date, idx, proba, pred))
    conn.commit()
    conn.close()


if __name__ == "__main__":
    # Симуляция запуска из командной строки
    # В реальности: python scripts/process_batch.py --input data/portion.csv --date 2025-11-01
    dates = ['2025-08-01', '2025-09-01', '2025-10-01', '2025-11-01']
    for dt in dates:
        process_batch('simulated_data.csv', dt)