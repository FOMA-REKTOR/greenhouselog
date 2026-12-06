# === Stage 12: Массовое обновление ===
# Project: GreenhouseLog
"""Модуль массового обновления грядок GreenhouseLog с предварительным просмотром.

Работает с коллекцией записей-грядок. Каждая грядка описана словарем с ключами:
название, культура, площадь, дата_посадки. Функции не предполагают наличие других
модулей проекта и могут применяться к любому списку подходящих словарей.
"""

import copy


def preview_changes(records, condition, updates):
    """Сформировать список изменений до применения.

    condition - функция-предикат, принимающая одну грядку и возвращающая True,
    если грядка подходит под обновление. updates - словарь с полями и значениями,
    которые будут применены к подходящим грядкам.

    Возвращает список кортежей (название, список изменённых полей). Порядок
    соответствует порядку исходного списка записей.
    """
    affected = [
        (record, updates)
        for record in records
        if condition(record)
    ]
    return [(record.get("название"), updates) for record, _ in affected]


def apply_updates(records, condition, updates):
    """Применить updates ко всем подходящим грядкам в списке на месте.

    condition и updates имеют такое же значение, как и в preview_changes.
    Функция изменяет переданный список на месте и возвращает его.
    """
    for record in records:
        if condition(record):
            for key, value in updates.items():
                record[key] = value
    return records


def select_records(records, condition):
    """Вернуть список грядок, подходящих под условие, в исходном порядке."""
    return [record for record in records if condition(record)]


def mass_update(records, updates):
    """Применить updates к каждой грядке из списка на месте.

    В отличие от apply_updates, здесь обновление применяется к абсолютно всем
    грядкам в переданном списке, без проверки условия. Возвращает список.
    """
    for record in records:
        for key, value in updates.items():
            record[key] = value
    return records


if __name__ == "__main__":
    sample = [
        {"название": "Рассада томатов", "культура": "томаты",
         "площадь": 0.5, "дата_посадки": "2024-01-10"},
        {"название": "Рассада перцев", "культура": "перцы",
         "площадь": 0.3, "дата_посадки": "2024-01-12"},
        {"название": "Укроп", "культура": "укроп",
         "площадь": 0.2, "дата_посадки": "2024-01-15"},
    ]

    is_seedling = lambda rec: rec.get("культура") in ("томаты", "перцы")

    changes = preview_changes(
        sample,
        is_seedling,
        {"название": "Рассада (томаты/перцы)", "площадь": 1.0},
    )
    for title, updates in changes:
        print(f"Грядка '{title}' изменится:")
        for key, value in updates.items():
            print(f"   {key}: {value!r}")

    print()

    apply_updates(sample, is_seedling, {"название": "Рассада (томаты/перцы)", "площадь": 1.0})
    for record in sample:
        print(record)

    print()

    mass_update(sample, {"площадь": 2.0})
    for record in sample:
        print(record)
