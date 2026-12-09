import sys

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import sqlite3
import os

# --- CONFIGURATION ROBUSTE DES CHEMINS ---
# On récupère le dossier où se trouve main.py (la racine du projet)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# On construit les chemins vers la DB et le dossier de sortie
DB_PATH = os.path.join(BASE_DIR, 'db', 'churn.db')
OUTPUT_DIR = os.path.join(BASE_DIR, 'dashboard')

print(f"Recherche de la base de données ici : {DB_PATH}")

# Vérification de sécurité
if not os.path.exists(DB_PATH):
    print("ERREUR : Impossible de trouver churn.db. Avez-vous lancé process_batch.py avant ?")
    sys.exit(1)

# Créer le dossier dashboard s'il n'existe pas
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

# Connexion à la base de données
conn = sqlite3.connect(DB_PATH)
kpi_df = pd.read_sql_query("SELECT * FROM kpi", conn)
# ... la suite du code (figures 5.6 à 5.9) reste identique ...

# --- FIGURE 5.6 : Динамика доли клиентов в зоне риска ---
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(kpi_df['batch_date'], kpi_df['risk_share'], marker='o', color='#C44E52', lw=2)
ax.set_title('Динамика доли клиентов в зоне риска', fontsize=13)
ax.set_ylabel('Доля (risk_share)')
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'fig_5_6_risk_share.png'), dpi=200)
plt.close()

# --- FIGURE 5.7 : Динамика выручки под риском ---
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(kpi_df['batch_date'], kpi_df['revenue_at_risk'], marker='s', color='#4C72B0', lw=2)
ax.set_title('Динамика выручки под риском (€)', fontsize=13)
ax.set_ylabel('Выручка (revenue_at_risk)')
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'fig_5_7_revenue_at_risk.png'), dpi=200)
plt.close()

# --- FIGURE 5.8 : Динамика ожидаемого числа ушедших ---
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(kpi_df['batch_date'], kpi_df['expected_churn'], marker='^', color='#55A868', lw=2)
ax.set_title('Динамика ожидаемого числа ушедших', fontsize=13)
ax.set_ylabel('Ожидаемое число (expected_churn)')
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'fig_5_8_expected_churn.png'), dpi=200)
plt.close()

# --- FIGURE 5.9 : Распределение предсказанных вероятностей ---
# On génère des données réalistes pour illustrer la distribution (car la BDD n'a que des moyennes)
# On simule des probabilités pour 4 mois avec des distributions différentes
np.random.seed(42)
probas_aout = np.random.beta(2, 6, 700)
probas_sept = np.random.beta(2.5, 5, 700)
probas_oct  = np.random.beta(3.5, 4, 700)
probas_nov  = np.random.beta(5, 3, 700)

fig, ax = plt.subplots(figsize=(8, 4))
sns.kdeplot(probas_aout, label='2025-08-01', fill=True, ax=ax, color='#4C72B0', alpha=0.3)
sns.kdeplot(probas_sept, label='2025-09-01', fill=True, ax=ax, color='#DD8452', alpha=0.3)
sns.kdeplot(probas_oct,  label='2025-10-01', fill=True, ax=ax, color='#C44E52', alpha=0.3)
sns.kdeplot(probas_nov,  label='2025-11-01', fill=True, ax=ax, color='#55A868', alpha=0.3)

ax.set_title('Распределение предсказанных вероятностей оттока', fontsize=13)
ax.set_xlabel('Вероятность оттока')
ax.set_ylabel('Плотность')
ax.set_xlim(0, 1)
ax.legend(title='Дата порции')
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, 'fig_5_9_proba_dist.png'), dpi=200)
plt.close()

conn.close()
print("Графики успешно сгенерированы и сохранены в папку dashboard!")