# === Stage 21: Сравнение периодов ===
# Project: TypingCoach
def compare_periods(period_a, period_b, metrics=None):
    """Сравнивает два периода печати по ключевым показателям.

    Период — это объект с полями: wpm, accuracy, errors, characters, attempts.
    Метрика — строка, по которой идёт сравнение:
    "wpm", "accuracy", "errors", "characters", "attempts".

    Возвращает словарь с результатами сравнения.
    """
    if metrics is None:
        metrics = ["wpm", "accuracy", "errors", "characters", "attempts"]

    comparison = {}
    for metric in metrics:
        value_a = getattr(period_a, metric, None)
        value_b = getattr(period_b, metric, None)

        if value_a is None or value_b is None:
            comparison[metric] = None
            continue

        if value_a > value_b:
            comparison[metric] = "up"
        elif value_a < value_b:
            comparison[metric] = "down"
        else:
            comparison[metric] = "same"

    return comparison


def summarize_comparison(period_a, period_b, metrics=None):
    """Формирует текстовое резюме сравнения двух периодов.

    Возвращает строку с описанием динамики каждого показателя.
    """
    comparison = compare_periods(period_a, period_b, metrics)
    parts = []
    for metric, result in comparison.items():
        if result is None:
            parts.append(f"{metric}: недоступно")
        elif result == "up":
            parts.append(f"{metric}: рост")
        elif result == "down":
            parts.append(f"{metric}: спад")
        else:
            parts.append(f"{metric}: без изменений")

    return "Сравнение периодов: " + ", ".join(parts) + "."


def find_improvements(period_a, period_b, metrics=None):
    """Находит показатели, улучшившиеся между двумя периодами.

    Показатель считается улучшенным, если скорость и точность выросли,
    а количество ошибок и символов — снизилось.
    """
    comparison = compare_periods(period_a, period_b, metrics)
    improvements = []

    if (
        comparison.get("wpm") == "up"
        and comparison.get("accuracy") == "up"
        and comparison.get("errors") == "down"
    ):
        improvements.append("общая эффективность")

    if comparison.get("wpm") == "up":
        improvements.append("скорость")

    if comparison.get("accuracy") == "up":
        improvements.append("точность")

    if comparison.get("errors") == "down":
        improvements.append("стабильность")

    return improvements


class Period:
    """Базовая структура для хранения статистики по периоду печати."""

    def __init__(self, name, wpm=0.0, accuracy=0.0, errors=0, characters=0, attempts=0):
        self.name = name
        self.wpm = wpm
        self.accuracy = accuracy
        self.errors
