# === Stage 23: Импорт из JSON ===
# Project: TypingCoach
import json


class Exercise:
    def __init__(self, name, layout, length, difficulty):
        self.name = name
        self.layout = layout
        self.length = length
        self.difficulty = difficulty


class Attempt:
    def __init__(self, exercise, text, wpm, errors, time):
        self.exercise = exercise
        self.text = text
        self.wpm = wpm
        self.errors = errors
        self.time = time


class ImportReport:
    def __init__(self):
        self.accepted = []
        self.rejected = []

    def add_accepted(self, record):
        self.accepted.append(record)

    def add_rejected(self, source_index, reason):
        self.rejected.append((source_index, reason))

    def summary(self):
        return {
            "accepted": len(self.accepted),
            "rejected": len(self.rejected),
            "errors": [
                {"index": idx, "reason": reason}
                for idx, reason in self.rejected
            ],
        }


def _coerce(value, expected_type):
    if isinstance(value, expected_type):
        return value
    if isinstance(value, str) and expected_type is float:
        try:
            return float(value)
        except ValueError:
            return None
    if isinstance(value, str) and expected_type is int:
        try:
            return int(float(value))
        except ValueError:
            return None
    return None


def import_exercises_from_json(json_string):
    report = ImportReport()

    try:
        data = json.loads(json_string)
    except json.JSONDecodeError as error:
        report.summary()
        return report, "invalid_json", str(error)

    if not isinstance(data, list):
        report.summary()
        return report, "not_a_list", "expected a JSON array"

    for index, item in enumerate(data):
        if not isinstance(item, dict):
            report.add_rejected(index, "not_an_object")
            continue

        name = _coerce(item.get("name"), str)
        layout = _coerce(item.get("layout"), str)
        difficulty = _coerce(item.get("difficulty"), str)
        length = _coerce(item.get("length"), int)

        if name is None:
            report.add_rejected(index, "missing_name")
            continue
        if length is None:
            report.add_rejected(index, "missing_or_invalid_length")
            continue
        if layout is None:
            layout = "default"
        if difficulty is None:
            difficulty = "normal"

        exercise = Exercise(
            name=name,
            layout=layout,
            length=length,
            difficulty=difficulty,
        )
        report.add_accepted(exercise)

    return report, "ok", None
