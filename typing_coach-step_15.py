# === Stage 15: Общая сводка ===
# Project: TypingCoach
from collections import Counter


class ExerciseSummary:
    def __init__(self, exercises, attempts):
        self.exercises = exercises
        self.attempts = attempts

    def total_exercises(self):
        return len(self.exercises)

    def distribution_by_layout(self):
        return Counter(exercise.layout for exercise in self.exercises)

    def latest_attempts(self, limit=10):
        recent = sorted(
            self.attempts,
            key=lambda attempt: attempt.timestamp,
            reverse=True,
        )
        return recent[:limit]
