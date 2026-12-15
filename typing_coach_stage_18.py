# === Stage 18: Текстовая гистограмма ===
# Project: TypingCoach
typing_stats.py

from collections import Counter


def build_histogram(values, bins=10):
    """
    Делит диапазон значений на bins и считает, сколько значений попало в каждый
    интервал. Возвращает список кортежей (границы_интервала, количество).
    """
    if not values:
        return []

    minimum = min(values)
    maximum = max(values)

    if minimum == maximum:
        return [(minimum, len(values))]

    span = maximum - minimum
    edges = [minimum + i * span / bins for i in range(bins + 1)]

    counts = [0] * bins
    for value in values:
        index = min(int((value - minimum) / span * bins), bins - 1)
        counts[index] += 1

    return [(round(edges[i], 2), round(edges[i + 1], 2), counts[i]) for i in range(bins)]


def render_histogram_text(values, bins=10, width=40, block="█", empty="░"):
    """
    Рендерит гистограмму в виде строк из символов-блоков.
    Каждая строка описывает один интервал: границы, заполнение и количество.
    """
    histogram = build_histogram(values, bins)
    if not histogram:
        return ["(нет данных)"]

    maximum_count = max(count for _, _, count in histogram) or 1
    lines = []

    for lower, upper, count in histogram:
        filled = int(count / maximum_count * width)
        remaining = width - filled
        bar = block * filled + empty * remaining
        lines.append(f"{lower:>10} | {bar} | {count}")

    return lines


def print_histogram_text(values, bins=10, width=40, block="█", empty="░"):
    """
    Печатает гистограмму распределения значений поля «длина» в текстовом виде.
    """
    print("Распределение по длине:")
    for line in render_histogram_text(values, bins, width, block, empty):
        print(line)
    print(f"Всего значений: {len(values)}")
