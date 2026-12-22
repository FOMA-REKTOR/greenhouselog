# === Stage 18: Аномальные значения ===
# Project: GreenhouseLog
from statistics import mean, stdev


def detect_anomalies(records, field, k=2):
    """Выявляет аномальные значения числового поля методом Z-оценки.

    records - список словарей с числовыми значениями поля.
    field - имя числового поля.
    k - порог (в единицах стандартного отклонения).
    Возвращает список словарей {index, value, zscore, deviation}.
    """
    values = [record[field] for record in records]
    if len(values) < 2:
        return []

    avg = mean(values)
    sd = stdev(values)
    if sd == 0:
        return []

    anomalies = []
    for index, value in enumerate(values):
        zscore = (value - avg) / sd
        if abs(zscore) > k:
            anomalies.append({
                "index": index,
                "value": value,
                "zscore": zscore,
                "deviation": zscore * sd,
            })

    return anomalies


if __name__ == "__main__":
    sample = [
        {"temperature": 21.0},
        {"temperature": 22.5},
        {"temperature": 20.8},
        {"temperature": 21.7},
        {"temperature": 23.1},
        {"temperature": 22.0},
        {"temperature": 35.9},
        {"temperature": 21.2},
        {"temperature": 20.5},
        {"temperature": 22.8},
    ]

    for anomaly in detect_anomalies(sample, "temperature", k=2):
        print(f"Аномалия в записи {anomaly['index']}: "
              f"{anomaly['value']} (z={anomaly['zscore']:.2f})")
