# === Stage 10: Постраничный вывод ===
# Project: GreenhouseLog
"""Самодостаточный модуль пагинации списка «грядка» для GreenhouseLog."""

import math


def page_size_options(current_count: int, default: int = 20) -> list[int]:
    """Формирует список доступных размеров страницы для выпадающего меню."""
    candidates = {default}
    candidates.add(5)
    candidates.add(10)
    candidates.add(25)
    candidates.add(50)
    candidates.add(100)
    candidates.add(max(1, math.ceil(current_count / default)))
    return sorted(candidates)


def total_pages(count: int, page_size: int) -> int:
    """Возвращает количество страниц для данного количества записей."""
    if page_size <= 0:
        raise ValueError("Размер страницы должен быть положительным")
    return math.ceil(count / page_size)


def build_pagination_url(base: str, page: int, page_size: int) -> str:
    """Собирает ссылку на конкретную страницу с параметрами query."""
    page = max(1, int(page))
    page_size = max(1, int(page_size))
    params = f"page={page}&page_size={page_size}"
    separator = "&" if "?" in base else "?"
    return f"{base}{separator}{params}"
