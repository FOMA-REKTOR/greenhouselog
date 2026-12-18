# === Stage 17: Скользящее среднее ===
# Project: GreenhouseLog
from datetime import datetime


def moving_average(values, window):
    """Вычисляет скользящее среднее по числовому показателю.

    values: последовательность числовых значений (например, температуры),
        отсортированных по времени (по возрастанию).
    window: размер скользящего окна (число периодов для усреднения).

    Возвращает список средних значений; первый результат — среднее по
    доступным данным (окно может быть меньше window в начале).
    """
    if window <= 0:
        raise ValueError("Размер окна должен быть положительным")
    if not values:
        return []

    result = []
    current_sum = 0.0
    count = 0
    start = 0

    for end in range(len(values)):
        current_sum += values[end]
        count += 1
        if end - start + 1 > window:
            current_sum -= values[start]
            start += 1
        if count >= window or end + 1 == len(values):
            result.append(current_sum / count)

    return result


def moving_average_by_date(records, field, window):
    """Вычисляет скользящее среднее по замерам, привязанным к грядке.

    records: список записей вида
        {'date': datetime, 'value': float, ...}
        для одной грядки, отсортированный по дате.
    field: имя числового поля для усреднения.
    window: размер скользящего окна в количестве замеров.

    Возвращает список словарей, каждый содержит дату окончания окна,
    среднее значение и количество учтённых замеров.
    """
    return [
        {
            'date': start_date,
            'average': sum(r[field] for r in window_slice) / len(window_slice),
            'count': len(window_slice),
        }
        for window_slice, start_date in _sliding_windows(records, window)
    ]


def _sliding_windows(records, window):
    """Генератор окон длиной window по отсортированным записям.

    Выходит пары (окно_записей, дата_начала_окна) для каждой позиции.
    """
    if window <= 0:
        raise ValueError("Размер окна должен быть положительным")
    if not records:
        return

    for start in range(len(records)):
        end = min(start + window, len(records))
        if end - start == window:
            yield records[start:end], records[start]['date']
        else:
            yield records[start:], records[start]['date']
