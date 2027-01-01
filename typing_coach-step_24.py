# === Stage 24: Экспорт в CSV ===
# Project: TypingCoach
import csv
import io


def exercise_to_row(exercise):
    return [
        exercise.get("name", ""),
        exercise.get("layout", ""),
        exercise.get("length", 0),
        exercise.get("difficulty", ""),
    ]


def attempt_to_row(attempt):
    return [
        attempt.get("id", ""),
        attempt.get("exercise", ""),
        attempt.get("duration", 0),
        attempt.get("words_per_minute", 0),
        attempt.get("errors", 0),
        attempt.get("accuracy", 0.0),
    ]


def export_csv(exercises, attempts):
    buffer = io.StringIO()
    writer = csv.writer(buffer)

    writer.writerow(
        [
            "name",
            "layout",
            "length",
            "difficulty",
            "id",
            "exercise",
            "duration",
            "words_per_minute",
            "errors",
            "accuracy",
        ]
    )

    for exercise in exercises:
        writer.writerow(exercise_to_row(exercise))

    for attempt in attempts:
        writer.writerow(attempt_to_row(attempt))

    return buffer.getvalue()
