# === Stage 11: Быстрые фильтры ===
# Project: TypingCoach
from datetime import datetime

TODAY = datetime.now()
WEEK_AGO = TODAY - timedelta(days=7)


def _parse_date(value):
    if isinstance(value, datetime):
        return value
    if isinstance(value, str):
        for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%d.%m.%Y"):
            try:
                return datetime.strptime(value, fmt)
            except ValueError:
                continue
    return TODAY


def _days_delta(date):
    return (TODAY - date).days


def exercises_today(exercises):
    result = []
    for exercise in exercises:
        created = _parse_date(getattr(exercise, "created", getattr(exercise, "date", None)))
        if _days_delta(created) == 0:
            result.append(exercise)
    return result


def exercises_this_week(exercises):
    result = []
    for exercise in exercises:
        created = _parse_date(getattr(exercise, "created", getattr(exercise, "date", None)))
        if _days_delta(created) <= 7:
            result.append(exercise)
    return result


def overdue_exercises(exercises):
    result = []
    for exercise in exercises:
        created = _parse_date(getattr(exercise, "created", getattr(exercise, "date", None)))
        if _days_delta(created) > 0:
            result.append(exercise)
    return result


if __name__ == "__main__":
    sample = [
        {"name": "A1", "created": "2024-06-10"},
        {"name": "B2", "created": "2024-06-15"},
        {"name": "C3", "created": "2024-06-20"},
    ]
    print("Сегодня:", len(exercises_today(sample)))
    print("На этой неделе:", len(exercises_this_week(sample)))
    print("Просроченные:", len(overdue_exercises(sample)))
