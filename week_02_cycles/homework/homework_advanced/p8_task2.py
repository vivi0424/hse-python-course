# p8_task2.py — Домашняя работа 8, продвинутый уровень.
# Задача 2. Дедупликация событий с приоритетом.
#
# События — список кортежей (event_id, priority, payload).
# Одинаковые event_id считаются дубликатами; нужно оставить
# одно событие на id — с максимальным приоритетом
# (при равенстве — первое встреченное).
#
# Подзадачи:
#   7.1. Вернуть множество всех event_id.
#   7.2. Вернуть словарь {event_id: лучший приоритет}.
#   7.3. Вернуть список уникальных событий (по одному на id)
#        в порядке первого появления id, с лучшим приоритетом.
#   7.4. Вернуть кортеж (event_id, payload) события с максимальным
#        приоритетом среди уникальных; при равенстве — меньший event_id.
#        Если событий нет — (None, None).
#   7.5. Вернуть словарь {payload: количество уникальных id},
#        у которых этот payload; порядок ключей — по первому появлению.


def all_ids(events: list[tuple[int, int, str]]) -> set[int]:
    """Возвращает множество всех event_id."""
    return {event[0] for event in events}


def best_priority(events: list[tuple[int, int, str]]) -> dict[int, int]:
    """Возвращает словарь {event_id: лучший приоритет}."""
    result = {}
    for event_id, priority, payload in events:
        if event_id not in result:
            result[event_id] = priority
        elif priority > result[event_id]:
            result[event_id] = priority
    return result


def unique_events(events: list[tuple[int, int, str]]) -> list[tuple[int, int, str]]:
    """Возвращает список уникальных событий с лучшим приоритетом в порядке первого появления."""
    seen = {}
    for event in events:
        event_id, priority, payload = event
        if event_id not in seen or seen[event_id][0] < priority:
            seen[event_id] = (priority, payload)
    return [(event_id, priority, payload) for event_id, (priority, payload) in seen.items()]


def top_event(events: list[tuple[int, int, str]]) -> tuple[int | None, str | None]:
    """Возвращает кортеж (event_id, payload) события с максимальным приоритетом среди уникальных; при равенстве — меньший event_id. Если событий нет — (None, None)."""
    if not events:
        return (None, None)
    max_event = max(events, key=lambda e: (e[1], -e[0]))
    return (max_event[0], max_event[2])


def payload_id_counts(events: list[tuple[int, int, str]]) -> dict[str, int]:
    """Возвращает словарь {payload: количество уникальных id}, у которых этот payload; порядок ключей — по первому появлению."""
    unique = unique_events(events)
    counts = {}
    for event_id, priority, payload in unique:
        if payload not in counts:
            counts[payload] = 0
        counts[payload] += 1
    return counts


# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    EVENTS = [
        (1, 5, "a"),
        (2, 3, "b"),
        (1, 7, "a"),
        (3, 7, "c"),
        (2, 3, "b"),
        (1, 2, "a"),
    ]

    assert all_ids(EVENTS) == {1, 2, 3}
    assert all_ids([]) == set()

    assert best_priority(EVENTS) == {1: 7, 2: 3, 3: 7}
    assert best_priority([]) == {}

    assert unique_events(EVENTS) == [(1, 7, "a"), (2, 3, "b"), (3, 7, "c")]
    assert unique_events([]) == []

    assert top_event(EVENTS) == (1, "a")
    assert top_event([(2, 1, "x"), (1, 1, "y")]) == (1, "y")
    assert top_event([]) == (None, None)

    assert payload_id_counts(EVENTS) == {"a": 1, "b": 1, "c": 1}
    assert payload_id_counts([(1, 1, "x"), (2, 1, "x"), (3, 1, "y")]) == {"x": 2, "y": 1}
    assert payload_id_counts([]) == {}

    print("p8_task7 (advanced): все assert-тесты пройдены.")
