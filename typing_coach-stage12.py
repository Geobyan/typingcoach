# === Stage 12: Поиск дубликатов ===
# Project: TypingCoach
from typing import Iterable, Tuple

Exercise = dict


def normalize(value: object) -> str:
    if value is None:
        return ""
    return str(value).strip().lower()


def make_key(exercise: Exercise) -> Tuple[str, str, str, str]:
    return (
        normalize(exercise.get("title")),
        normalize(exercise.get("layout")),
        normalize(exercise.get("length")),
        normalize(exercise.get("difficulty")),
    )


def find_duplicates(exercises: Iterable[Exercise]) -> Tuple[Exercise, ...]:
    exercises = list(exercises)
    seen: dict = {}
    duplicates: list = []
    for exercise in exercises:
        key = make_key(exercise)
        if key in seen:
            duplicates.append(exercise)
        else:
            seen[key] = exercise
    return tuple(duplicates)
