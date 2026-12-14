# === Stage 15: Недельный отчёт ===
# Project: GreenhouseLog
def build_week_report(growbeds, measurements):
    """
    greenlog_weekly_report

    Формирует недельный отчёт по грядкам и замерам температуры.
    greenbeds: список объектов с полями name, crop, area, planted_date.
    measurements: список объектов с полями growbed_name, timestamp, temperature.

    Возвращает строку с текстовой таблицей.
    """
    from datetime import datetime, timedelta

    if not measurements:
        return "Нет данных за неделю."

    start = max(m.timestamp for m in measurements) - timedelta(days=7)
    end = datetime.now()

    groups = {}
    for m in measurements:
        if start <= m.timestamp <= end:
            groups.setdefault(m.growbed_name, []).append(m.temperature)

    def fmt_ts(dt):
        return dt.strftime("%Y-%m-%d %H:%M")

    lines = []
    header = "Грядка\tКультура\tТемпература (°C)\tСр. за неделю\tМин\tМакс\tЧисло замеров"
    lines.append(header)
    lines.append("-" * len(header))

    for name in sorted(groups):
        temps = groups[name]
        avg = sum(temps) / len(temps)
        g = next((g for g in growbeds if g.name == name), None)
        crop = g.crop if g else "-"
        lines.append(
            f"{name}\t\t{crop}\t{g.area}\t{avg:.1f}\t{min(temps):.1f}\t{max(temps):.1f}\t{len(temps)}"
        )

    lines.append("")
    lines.append(f"Период отчёта: {fmt_ts(start)} — {fmt_ts(end)}")
    return "\n".join(lines)
