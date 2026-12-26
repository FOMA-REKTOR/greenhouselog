# === Stage 20: Заморозки ===
# Project: GreenhouseLog
def find_cold_nights(measurements, culture, safe_min, threshold_days=7):
    """Найти ночи, когда температура опускалась ниже безопасной для культуры."""
    cold_nights = []
    for m in measurements:
        if m["culture"] == culture and m["temp"] < safe_min:
            cold_nights.append(m["date"])
    return cold_nights


def find_cold_periods(measurements, culture, safe_min, min_duration=1):
    """Найти периоды (последовательные ночи), когда температура была ниже безопасной."""
    periods = []
    current_period = []
    for m in measurements:
        if m["culture"] == culture and m["temp"] < safe_min:
            current_period.append(m["date"])
        else:
            if len(current_period) >= min_duration:
                periods.append(current_period)
            current_period = []
    if len(current_period) >= min_duration:
        periods.append(current_period)
    return periods


def summarize_cold_periods(periods):
    """Сгенерировать краткое описание периодов с холодными ночами."""
    summary = []
    for period in periods:
        count = len(period)
        start = period[0]
        end = period[-1]
        summary.append(f"С {start} по {end} ({count} ночей)")
    return summary
