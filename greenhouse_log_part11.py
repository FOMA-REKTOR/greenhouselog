# === Stage 11: Быстрые фильтры ===
# Project: GreenhouseLog
from datetime import datetime, timedelta


def _parse_date(value):
    """Парсинг даты из строки в объект datetime.date."""
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    return datetime.strptime(value, "%Y-%m-%d").date()


def filter_today(records, now=None):
    """Возвращает грядки с датой посадки сегодня."""
    today = _parse_date(now) if now else datetime.now().date()
    return [r for r in records if _parse_date(r.get("date_planted")) == today]


def filter_this_week(records, now=None):
    """Возвращает грядки, посаженные в текущую неделю (включая понедельник)."""
    now = now or datetime.now()
    start_of_week = now.date() - timedelta(days=now.weekday())
    return [
        r
        for r in records
        if start_of_week <= _parse_date(r.get("date_planted")) <= now.date()
    ]


def filter_overdue(records, due_days=7, now=None):
    """Возвращает грядки, срок обработки которых истёк."""
    now = now or datetime.now()
    overdue = []
    for r in records:
        due_date = _parse_date(r.get("due_date"))
        if due_date is None:
            continue
        if due_date < now.date() and (now.date() - due_date).days <= due_days:
            overdue.append(r)
    return overdue


if __name__ == "__main__":
    sample = [
        {"name": "Огурцы", "date_planted": "2024-06-01"},
        {"name": "Перец", "date_planted": "2024-06-10"},
        {"name": "Томаты", "date_planted": "2024-06-15"},
    ]
    print("Сегодня:", filter_today(sample))
    print("На этой неделе:", filter_this_week(sample))
    print("Просроченные:", filter_overdue(sample))
