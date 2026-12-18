# === Stage 19: Прогноз сроков ===
# Project: TypingCoach
from datetime import datetime


def parse_interval(text: str) -> tuple[datetime, datetime] | None:
    start = datetime.strptime(text.split("->")[0].strip(), "%Y-%m-%d")
    end = datetime.strptime(text.split("->")[1].strip(), "%Y-%m-%d")
    return start, end


def parse_intervals(records: list[str]) -> list[tuple[datetime, datetime]]:
    return [parse_interval(r) for r in records if parse_interval(r)]


def average_gap(intervals: list[tuple[datetime, datetime]]) -> float:
    if not intervals:
        return 0.0
    return sum((end - start).days for start, end in intervals) / len(intervals)


def predict_next_due(exercise: dict) -> datetime | None:
    last_attempt = max((a["date"] for a in exercise["attempts"]), default=None)
    if last_attempt is None:
        return None
    gap = average_gap(exercise.get("intervals", []))
    return last_attempt + datetime.timedelta(days=gap)
