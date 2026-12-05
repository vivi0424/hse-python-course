"""
Задача 3 (advanced). Обработка логов с уровнями.

Лог — список строк "LEVEL:message".

3.1. Верните dict: {уровень: количество записей}.
3.2. Верните список сообщений уровня "ERROR".
3.3. Верните список уровней, отсортированных по
     убыванию частоты (key=lambda).
3.4. Верните True, если есть и "ERROR", и "WARN".
3.5. Верните список сообщений длиной > 4 в верхнем регистре.
"""


def level_counts(logs):
    """Возвращает dict: {уровень: количество записей}."""
    counts = {}
    for log in logs:
        level, _ = log.split(":", 1)
        counts[level] = counts.get(level, 0) + 1
    return counts


def error_messages(logs):
    """Возвращает список сообщений уровня "ERROR"."""
    return [log.split(":", 1)[1] for log in logs if log.startswith("ERROR:")]


def levels_by_frequency(logs):
    """Возвращает список уровней, отсортированных по убыванию частоты."""
    counts = level_counts(logs)
    return sorted(counts.keys(), key=lambda level: counts[level], reverse=True)


def has_error_and_warn(logs):
    """Возвращает True, если есть и "ERROR", и "WARN"."""
    levels = set(log.split(":", 1)[0] for log in logs)
    return "ERROR" in levels and "WARN" in levels


def long_messages_upper(logs):
    """Возвращает список сообщений длиной > 4 в верхнем регистре."""
    return [log.split(":", 1)[1].upper() for log in logs if len(log.split(":", 1)[1]) > 4]


if __name__ == "__main__":
    logs = ["INFO:start", "WARN:slow", "ERROR:fail", "INFO:done", "ERROR:crash"]
    assert level_counts(logs) == {"INFO": 2, "WARN": 1, "ERROR": 2}
    assert error_messages(logs) == ["fail", "crash"]
    assert levels_by_frequency(logs) == ["INFO", "ERROR", "WARN"]
    assert has_error_and_warn(logs) is True
    assert long_messages_upper(logs) == ["START", "CRASH"]
    print("task3 (advanced): все тесты пройдены.")
