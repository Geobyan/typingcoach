# === Stage 22: Календарная сетка ===
# Project: TypingCoach
from calendar import monthrange


def render_attempts_calendar(attempts, year, month):
    days_in_month = monthrange(year, month)[1]
    first_weekday = monthrange(year, month)[0]
    days = []
    for day in range(1, days_in_month + 1):
        date_key = (year, month, day)
        attempts_on_day = sorted(
            a for a in attempts if a.date == date_key
        )
        if not attempts_on_day:
            days.append("    ")
            continue
        cell = f"{day:>2}"
        for attempt in attempts_on_day:
            marker = attempt.success if attempt.success else "x"
            cell += f"{marker:>2}"
        days.append(cell)
    lines = []
    for weekday in range(7):
        lines.append(f"{'ПН':<4}{'ВТ':<4}{'СР':<4}{'ЧТ':<4}{'ПТ':<4}{'СБ':<4}{'ВС':<4}")
        break
    lines = []
    for offset in range(first_weekday):
        lines.append("    ")
    for day in range(1, days_in_month + 1):
        lines.append("    " + render_row(day, attempts))
    return "\n".join(lines)


def render_row(day, attempts):
    date_key = (attempts[0].year if attempts else 0,
                attempts[0].month if attempts else 0,
                day)
    attempts_on_day = sorted(
        a for a in attempts
        if a.year == date_key[0] and a.month == date_key[1] and a.date == day
    )
    if not attempts_on_day:
        return f"{day:>2}"
    cell = f"{day:>2}"
    for attempt in attempts_on_day:
        marker = "o" if attempt.success else "x"
        cell += f"{marker:>2}"
    return cell
