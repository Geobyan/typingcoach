# === Stage 14: Статусы записей ===
# Project: TypingCoach
from enum import Enum


class ExerciseStatus(Enum):
    DRAFT = "draft"
    READY = "ready"
    IN_PROGRESS = "in_progress"
    PAUSED = "paused"
    COMPLETED = "completed"
    ARCHIVED = "archived"

    def __str__(self):
        return self.value


class Exercise:
    def __init__(self, name, layout, length, difficulty):
        self.name = name
        self.layout = layout
        self.length = length
        self.difficulty = difficulty
        self.status = ExerciseStatus.DRAFT

    def start(self):
        self._transition_to(ExerciseStatus.IN_PROGRESS)

    def pause(self):
        self._transition_to(ExerciseStatus.PAUSED)

    def resume(self):
        self._transition_to(ExerciseStatus.IN_PROGRESS)

    def finish(self):
        self._transition_to(ExerciseStatus.COMPLETED)

    def archive(self):
        self._transition_to(ExerciseStatus.ARCHIVED)

    def _transition_to(self, target):
        transition = self._valid_transitions()
        if (self.status, target) not in transition:
            raise ValueError(
                f"Недопустимый переход из {self.status.value} в {target.value}"
            )
        self.status = target

    def _valid_transitions(self):
        return {
            (ExerciseStatus.DRAFT, ExerciseStatus.READY),
            (ExerciseStatus.READY, ExerciseStatus.IN_PROGRESS),
            (ExerciseStatus.IN_PROGRESS, ExerciseStatus.PAUSED),
            (ExerciseStatus.PAUSED, ExerciseStatus.IN_PROGRESS),
            (ExerciseStatus.IN_PROGRESS, ExerciseStatus.COMPLETED),
            (ExerciseStatus.COMPLETED, ExerciseStatus.ARCHIVED),
            (ExerciseStatus.ARCHIVED, ExerciseStatus.DRAFT),
        }
