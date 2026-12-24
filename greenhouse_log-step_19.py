# === Stage 19: Сравнение периодов ===
# Project: GreenhouseLog
from datetime import date


class Period:
    """Период наблюдения за грядкой с ключевыми показателями."""

    def __init__(self, name, plant, planted_on, area, waterings, feedings):
        self.name = name
        self.plant = plant
        self.planted_on = planted_on
        self.area = area
        self.waterings = waterings
        self.feedings = feedings


def _average(value, count):
    if count == 0:
        return 0.0
    return sum(value) / count


def compare_periods(period_a, period_b):
    """Сравнивает два периода по ключевым показателям.

    Возвращает словарь с результатами сравнения средних значений
    температуры, частоты полива и подкормок, а также плотности посадок.
    """
    result = {}

    metrics_a = {
        "avg_waterings": _average(period_a.waterings, len(period_a.waterings)),
        "avg_feedings": _average(period_a.feedings, len(period_a.feedings)),
    }
    metrics_b = {
        "avg_waterings": _average(period_b.waterings, len(period_b.waterings)),
        "avg_feedings": _average(period_b.feedings, len(period_b.feedings)),
    }

    for key in metrics_a:
        if metrics_a[key] > metrics_b[key]:
            result[key] = "period_a"
        elif metrics_b[key] > metrics_a[key]:
            result[key] = "period_b"
        else:
            result[key] = "equal"

    result["planting_density_a"] = _planting_density(period_a)
    result["planting_density_b"] = _planting_density(period_b)

    return result


def _planting_density(period):
    if period.area > 0:
        return round(len(period.waterings) + len(period.feedings), 2) / period.area
    return 0.0
