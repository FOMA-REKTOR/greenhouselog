# === Stage 23: Рекомендации ===
# Project: GreenhouseLog
from datetime import datetime, timedelta

RECOMMENDATION = {
    "temperature": "Повысьте температуру в теплице",
    "water": "Полейте рассаду",
    "feed": "Внесите подкормку",
    "transplant": "Рассада готова к пересадке",
}

def recommend_next_action(records, current_time=None):
    current_time = current_time or datetime.now()
    actions = []
    for rec in records:
        if rec["temperature"] < 15:
            actions.append(RECOMMENDATION["temperature"])
        if rec["last_watered"] and (current_time - rec["last_watered"]) > timedelta(days=3):
            actions.append(RECOMMENDATION["water"])
        if rec["last_fed"] and (current_time - rec["last_fed"]) > timedelta(days=7):
            actions.append(RECOMMENDATION["feed"])
        if rec["planted"] and (current_time - rec["planted"]) > timedelta(days=60):
            actions.append(RECOMMENDATION["transplant"])
    return actions

def main():
    records = [
        {"name": "Грядка 1", "culture": "Томаты", "area": 2.5, "planted": "2024-01-01",
         "temperature": 12, "last_watered": "2024-01-05", "last_fed": "2024-01-01"},
        {"name": "Грядка 2", "culture": "Перец", "area": 1.8, "planted": "2024-01-02",
         "temperature": 20, "last_watered": "2024-01-06", "last_fed": "2024-01-02"},
    ]
    for action in recommend_next_action(records):
        print(action)

if __name__ == "__main__":
    main()
