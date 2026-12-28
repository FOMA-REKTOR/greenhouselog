# === Stage 21: Взвешенный рейтинг ===
# Project: GreenhouseLog
from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class BedHealthScore:
    """Взвешенный рейтинг грядки по нескольким показателям здоровья."""

    temperature: float = 0.0
    humidity: float = 0.0
    soil_moisture: float = 0.0
    light: float = 0.0

    weights: Dict[str, float] = field(default_factory=lambda: {
        "temperature": 0.30,
        "humidity": 0.20,
        "soil_moisture": 0.30,
        "light": 0.20,
    })

    def normalize(self, metrics: Dict[str, float]) -> Dict[str, float]:
        """Приводит сырые метрики к шкале 0..1 с помощью заданных границ."""

        bounds: Dict[str, tuple] = {
            "temperature": (15.0, 28.0),
            "humidity": (40.0, 70.0),
            "soil_moisture": (20.0, 60.0),
            "light": (0.0, 100.0),
        }

        normalized: Dict[str, float] = {}

        for key, value in metrics.items():
            lower, upper = bounds.get(key, (0.0, 1.0))

            if upper == lower:
                normalized[key] = 0.0
                continue

            if value < lower:
                normalized[key] = 0.0
            elif value > upper:
                normalized[key] = 1.0
            else:
                normalized[key] = (value - lower) / (upper - lower)

        return normalized

    def weighted_score(self, metrics: Dict[str, float]) -> float:
        """Вычисляет взвешенную сумму показателей на шкале 0..100."""

        normalized = self.normalize(metrics)

        total_weight = sum(self.weights.values())

        if total_weight <= 0:
            return 0.0

        weighted_sum = 0.0

        for key, weight in self.weights.items():
            contribution = normalized.get(key, 0.0) * weight
            weighted_sum += contribution

        return round(weighted_sum / total_weight * 100.0, 2)


def rank_beds(beds: List["Bed"], metrics: Dict[str, Dict[str, float]]) -> List[("Bed", float)]:
    """Ранжирует грядки по убыванию их здоровья."""

    scores: List[("Bed", float)] = []

    for bed in beds:
        bed_metrics = metrics.get(bed.name, {})
        score = BedHealthScore().weighted_score(bed_metrics)
        scores.append((bed, score))

    return sorted(scores, key=lambda pair: pair[1], reverse=True)


@dataclass
class Bed:
    name: str
    crop: str
    area: float
    planting_date: str
