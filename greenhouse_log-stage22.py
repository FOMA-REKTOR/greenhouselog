# === Stage 22: Активность по дням недели ===
# Project: GreenhouseLog
import collections


def activity_map(records, fields=("temp", "watered", "seedling", "fertilized")):
    """Формирует текстовую карту активности по дням недели.

    records — список замеров, каждый содержит ключи из fields.
    Каждый день недели отображается суммой активных событий.
    Возвращает строку-таблицу для вывода в консоль.
    """
    day_names = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
    totals = collections.Counter()

    for record in records:
        day = record.get("day")
        if day is None:
            continue
        if day < 1 or day > 7:
            continue
        active = sum(1 for f in fields if record.get(f))
        totals[day] += active

    width = max((len(day_names[d]) for d in range(7)), default=2)
    lines = []
    lines.append(" ".join(day_names[d].ljust(width) for d in range(7)))
    lines.append(" ".join("-" * (width + 1) for _ in range(7)))
    for day in range(1, 8):
        lines.append(f"{day}: {totals.get(day, 0)}")

    return "\n".join(lines)
