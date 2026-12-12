# === Stage 16: Недельный отчёт ===
# Project: TypingCoach
from datetime import datetime


def _format_row(values):
    return " | ".join(str(value).strip() for value in values) + " |"


def _format_cell(value):
    return f" {value:<10} "


def weekly_report(exercises, attempts):
    if not attempts:
        return "Отчёт за неделю: нет данных о попытках."

    start = datetime.now()
    end = start - datetime.timedelta(days=7)

    grouped = {}
    for attempt in attempts:
        key = attempt.exercise_id
        if key not in grouped:
            grouped[key] = {
                "name": attempt.exercise.name,
                "layout": attempt.exercise.layout,
                "length": attempt.exercise.length,
                "difficulty": attempt.exercise.difficulty,
                "count": 0,
                "total_chars": 0,
                "correct_chars": 0,
                "error_count": 0,
            }
        group = grouped[key]
        group["count"] += 1
        group["total_chars"] += attempt.correct_chars + attempt.error_count
        group["correct_chars"] += attempt.correct_chars
        group["error_count"] += attempt.error_count

    rows = []
    for key in sorted(grouped):
        group = grouped[key]
        wpm = round(group["correct_chars"] / 5 / 60, 1) if group["count"] else 0.0
        acc = round(group["correct_chars"] / group["total_chars"] * 100, 1) if group["total_chars"] else 0.0
        rows.append({
            "name": group["name"],
            "layout": group["layout"],
            "length": group["length"],
            "difficulty": group["difficulty"],
            "attempts": group["count"],
            "wpm": wpm,
            "accuracy": acc,
            "errors": group["error_count"],
        })

    header = [
        "Упражнение", "Раскладка", "Длина", "Сложность",
        "Попыток", "Скорость", "Точность", "Ошибки",
    ]
    widths = [len(h) for h in header]
    for row in rows:
        for i, value in enumerate(row.values()):
            widths[i] = max(widths[i], len(str(value)))

    lines = []
    lines.append("Отчёт за неделю")
    lines.append("Дата: " + datetime.now().strftime("%Y-%m-%d"))
    lines.append("")
    lines.append(_format_row(header))
    for i, width in enumerate(widths):
        lines.append(" " + " " * (width - len(header[i])) + header[i] + " ")
    lines.append(" " + " " * (widths[0] - len(header[0])) + "-" * (sum(widths) - len(header[0])) + " ")
    lines.append("")
    for row in rows:
        line = ""
        for i, value in enumerate(row.values()):
            if i > 0:
                line += " " + " " * (widths[i] - len(str(value))) + str(value) + " "
            else:
                line += str(value) + " "
        lines.append(line)
    lines.append("")

    return "\n".join(lines)
