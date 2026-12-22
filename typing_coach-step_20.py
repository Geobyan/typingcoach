# === Stage 20: Скорость и точность ===
# Project: TypingCoach
def calculate_metrics(text, typed, elapsed_seconds):
    """Рассчитывает скорость и точность набора.

    Параметры:
        text          — строка исходного упражнения.
        typed         — строка напечатанной пользователем последовательности.
        elapsed_seconds — время выполнения в секундах (float, > 0).

    Возвращает словарь со следующими ключами:
        accuracy      — точность, доля символов, напечатанных верно.
        wpm           — скорость в словах в минуту (WPM).
        errors        — общее число ошибок.
        correct_chars — число корректно набранных символов.

    Скорость считается как количество напечатанных символов в минуту,
    делённое на среднюю длину слова (5 символов), что соответствует
    общепринятой формуле WPM.
    """
    if not text:
        return {
            "accuracy": 0.0,
            "wpm": 0.0,
            "errors": 0,
            "correct_chars": 0,
        }

    correct_chars = sum(1 for c in text if c == typed[c] if c < len(typed))
    errors = sum(1 for i in range(min(len(text), len(typed))) if text[i] != typed[i])

    accuracy = correct_chars / len(text) if len(text) > 0 else 0.0
    wpm = (correct_chars / 5.0) / elapsed_seconds * 60.0 if elapsed_seconds > 0 else 0.0

    return {
        "accuracy": accuracy,
        "wpm": wpm,
        "errors": errors,
        "correct_chars": correct_chars,
    }
