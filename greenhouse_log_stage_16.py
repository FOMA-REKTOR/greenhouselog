# === Stage 16: Месячный отчёт ===
# Project: GreenhouseLog
def build_month_report(records, current_month, reference_records=None, reference_month=None):
    days_in_month = calendar.monthrange(current_month[0], current_month[1])[1]
    current_days = [d for d in range(1, days_in_month + 1)]

    def filter_records(records, month):
        return [r for r in records if r.get("date", "").startswith(str(month[0]) + "-")]

    def day_to_index(day):
        return day - 1

    current_records = filter_records(records, current_month)
    reference_records = reference_records if reference_records is not None else filter_records(records, reference_month)

    def sum_values(records):
        return sum(r.get("value", 0) for r in records)

    def avg_values(records):
        if not records:
            return 0.0
        return sum_values(records) / len(records)

    def max_values(records):
        return max((r.get("value", 0) for r in records), default=0)

    def min_values(records):
        return min((r.get("value", 0) for r in records), default=0)

    current_sum = sum_values(current_records)
    current_avg = avg_values(current_records)
    current_max = max_values(current_records)
    current_min = min_values(current_records)

    reference_sum = sum_values(reference_records)
    reference_avg = avg_values(reference_records)
    reference_max = max_values(reference_records)
    reference_min = min_values(reference_records)

    def pct_change(current, reference):
        if reference == 0:
            return 0.0 if current == 0 else 100.0
        return (current - reference) / reference * 100.0

    report = {
        "month": current_month,
        "days_in_month": days_in_month,
        "records_count": len(current_records),
        "sum": current_sum,
        "average": current_avg,
        "max": current_max,
        "min": current_min,
        "reference_sum": reference_sum,
        "reference_average": reference_avg,
        "reference_max": reference_max,
        "reference_min": reference_min,
        "sum_change": pct_change(current_sum, reference_sum),
        "average_change": pct_change(current_avg, reference_avg),
        "max_change": pct_change(current_max, reference_max),
        "min_change": pct_change(current_min, reference_min),
    }
    return report


def summarize_garden_month(garden, records, current_month, reference_month=None, reference_records=None):
    if reference_month is None:
        reference_month = (current_month[0], current_month[1] - 1)
    garden_records = [r for r in records if r.get("garden") == garden]
    current_garden_records = filter_records(garden_records, current_month)
    reference_garden_records = filter_records(garden_records, reference_month)
    garden_report = build_month_report(current_garden_records, current_month, reference_garden_records, reference_month)
    return garden_report


def build_overall_report(records, current_month, reference_month=None, reference_records=None):
    if reference_month is None:
        reference_month = (current_month[0], current_month[1] - 1)
    return build_month_report(records, current_month, reference_records, reference_month)


def format_month_report(report):
    month_name = calendar.month_name[report["month"][1]]
    line = "Отчёт за {month} {year}: {count} замеров, сумма {sum:.1f}, среднее {avg:.1f}, макс {max:.1f}, мин {min:.1f}".format(
        month=month_name,
        year=report["month"][0],
        count=report["records_count"],
        sum=report["sum"],
        avg=report["average"],
        max=report["max"],
        min=report["min"],
    )
    if report["reference_sum"] != 0:
        line += " | изменение суммы: {change:+.1f}%".format(change=report["sum_change"])
    return line


def print_month_report(report):
    print(format_month_report(report))
    print("Среднее прошлый месяц: {avg:.1f}, макс прошлый: {max:.1f}, мин прошлый: {min:.1f}".format(
        avg=report["reference_average"],
        max=report["reference_max"],
        min=report["reference_min"],
    ))
