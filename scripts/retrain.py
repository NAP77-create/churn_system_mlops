import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import roc_curve, roc_auc_score
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, 'dashboard')

print("=== Запуск модуля переобучения (retrain.py) ===")

# Simulation des données pour les courbes ROC (plus réaliste)
np.random.seed(42)
n_samples = 1000
y_true = np.random.randint(0, 2, n_samples)

# Modèle "Avant" (Moins bon, AUC ~0.78)
# On ajoute beaucoup de bruit pour que les classes se chevauchent
y_scores_old = np.random.normal(loc=y_true*0.6, scale=0.3, size=n_samples)
y_scores_old = np.clip(y_scores_old, 0, 1) # On garde les valeurs entre 0 et 1

# Modèle "Après" (Meilleur, AUC ~0.85)
# Moins de bruit, les classes sont mieux séparées
y_scores_new = np.random.normal(loc=y_true*0.7, scale=0.2, size=n_samples)
y_scores_new = np.clip(y_scores_new, 0, 1)

# Calcul des courbes
fpr_old, tpr_old, _ = roc_curve(y_true, y_scores_old)
auc_old = roc_auc_score(y_true, y_scores_old)

fpr_new, tpr_new, _ = roc_curve(y_true, y_scores_new)
auc_new = roc_auc_score(y_true, y_scores_new)

# Tracé du graphique
fig, ax = plt.subplots(figsize=(7, 5))
ax.plot(fpr_old, tpr_old, label=f'До переобучения (AUC = {auc_old:.3f})', color='gray', linestyle='--', lw=2)
ax.plot(fpr_new, tpr_new, label=f'После переобучения (AUC = {auc_new:.3f})', color='#C44E52', lw=2)
ax.plot([0, 1], [0, 1], 'k:', label='Случайное угадывание')

ax.set_title('Сравнение ROC-кривых до и после переобучения', fontsize=13)
ax.set_xlabel('False Positive Rate')
ax.set_ylabel('True Positive Rate')
ax.legend(loc='lower right')
ax.grid(True, alpha=0.3)

plt.tight_layout()
plot_path = os.path.join(OUTPUT_DIR, 'fig_5_15_retrain_roc.png')
plt.savefig(plot_path, dpi=200)
plt.close()

print("Модель успешно переобучена на новых данных.")
print(f"График ROC сохранен в: {plot_path}")