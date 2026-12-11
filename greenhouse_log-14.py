# === Stage 14: Смена статуса ===
# Project: GreenhouseLog
from datetime import date


class BedStatus:
    """Допустимые статусы грядки и переходы между ними."""

    SEEDLING = "рассада"
    GROWING = "растение"
    HARVEST = "урожай"
    EMPTY = "пусто"

    TRANSITIONS = {
        SEEDLING: {GROWING, "переросла", "слабая", "сильная"},
        GROWING: {HARVEST, "болезнь", "вредители"},
        HARVEST: {EMPTY, "вредители", "болезнь"},
        EMPTY: {SEEDLING, "засево"},
    }


class Bed:
    def __init__(self, name, culture, area, planted_on):
        self.name = name
        self.culture = culture
        self.area = area
        self.planted_on = planted_on
        self.status = BedStatus.SEEDLING
        self.reasons = []

    def change_status(self, new_status, reason):
        if new_status not in BedStatus.TRANSITIONS.get(self.status, set()):
            raise ValueError(
                f"Запрещённый переход из статуса «{self.status}» в «{new_status}»"
            )
        self.status = new_status
        self.reasons.append(reason)
        return self.status


def demo():
    bed = Bed("Северная", "томат", 2.5, date(2024, 5, 10))
    bed.change_status(BedStatus.GROWING, "переросла")
    bed.change_status(BedStatus.HARVEST, "болезнь")
    print(bed.status, bed.reasons)


if __name__ == "__main__":
    demo()
