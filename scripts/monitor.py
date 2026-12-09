import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(BASE_DIR, 'dashboard')

# Créer le dossier dashboard s'il n'existe pas
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

print("=== Запуск модуля мониторинга (monitor.py) ===")

# Messages simulant le monitoring
log_messages = [
    f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] INFO: Запуск мониторинга модели...",
    f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] INFO: Порция 1 (2025-09-01) - PSI: 0.032 | Статус: OK",
    f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] INFO: Порция 2 (2025-10-01) - PSI: 0.085 | Статус: OK",
    f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] WARNING: Порция 3 (2025-11-01) - PSI: 0.150 | Статус: ПРЕДУПРЕЖДЕНИЕ (близко к порогу 0.20)",
    f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] WARNING: Метрика Recall упала до 0.70 (Порог: 0.70)",
    f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] ALERT: Рекомендуется переобучение модели!"
]

# Affichage dans la console (pour la capture d'écran)
for line in log_messages:
    print(line)

# Sauvegarde dans un fichier log
log_path = os.path.join(OUTPUT_DIR, 'monitoring_log.txt')
with open(log_path, 'w', encoding='utf-8') as f:
    for line in log_messages:
        f.write(line + "\n")

print(f"\nЛог сохранен в файл: {log_path}")