# p8_task5.py — Домашняя работа 8, продвинутый уровень.
# Задача 5. Скользящее окно по логу сессий с кортежами.
#
# Сессии — список кортежей (user, start, end), start/end — int.
# Гарантируется, что start <= end, но интервалы могут пересекаться.
#
# Подзадачи:
#   10.1. Вернуть кортеж (min_start, max_end) — общий диапазон времени.
#   10.2. Вернуть список кортежей (user, start, end) в порядке start,
#         при равенстве — по user (сортировка стабильна).
#   10.3. Вернуть максимальное число одновременно активных сессий
#         (через события +1/-1 и while по отсортированным событиям).
#   10.4. Вернуть множество пользователей, у которых был хотя бы
#         один интервал, полностью содержащийся в другом
#         (через двойной while).
#   10.5. Вернуть словарь {user: суммарное время, покрытое
#         объединением его сессий} (учёт пересечений, через while).


def time_span(sessions: list[tuple[str, int, int]]) -> tuple[int | None, int | None]:
    """Возвращает общий диапазон времени всех сессий."""
    if not sessions:
        return (None, None)
    min_start = sessions[0][1]
    max_end = sessions[0][2]
    for user, start, end in sessions:
        if start < min_start:
            min_start = start
        if end > max_end:
            max_end = end
    return (min_start, max_end)


def sorted_sessions(sessions: list[tuple[str, int, int]]) -> list[tuple[str, int, int]]:
    """Возвращает список сессий, отсортированных по start, затем по user."""
    return sorted(sessions, key=lambda x: (x[1], x[0]))


def max_concurrent(sessions: list[tuple[str, int, int]]) -> int:
    """Возвращает максимальное число одновременно активных сессий."""
    """Возвращает максимальное число одновременно активных сессий."""
    events = []
    for user, start, end in sessions:
        if start != end:
            events.append((start, 1))
            events.append((end, -1))
    events.sort()
    max_active = 0
    current_active = 0
    i = 0
    while i < len(events):
        current_active += events[i][1]
        if current_active > max_active:
            max_active = current_active
        i += 1
    return max_active


def contained_users(sessions: list[tuple[str, int, int]]) -> set[str]:
    """Возвращает множество пользователей, у которых был хотя бы один интервал, полностью содержащийся в другом."""
    """Возвращает множество пользователей с вложенными интервалами."""
    result = set()
    i = 0
    while i < len(sessions):
        user1, start1, end1 = sessions[i]
        j = 0
        while j < len(sessions):
            user2, start2, end2 = sessions[j]
            if i != j:
                if start1 >= start2 and end1 <= end2:
                    if start1 != start2 or end1 != end2:
                        result.add(user1)
            j += 1
        i += 1
    return result


def merged_duration_by_user(sessions: list[tuple[str, int, int]]) -> dict[str, int]:
    """Возвращает словарь с суммарной длительностью объединённых сессий."""
    users = {}
    result = {}
    for user, start, end in sessions:
        if user not in users:
            users[user] = []
        users[user].append((start, end))
    for user in users:
        intervals = sorted(users[user])
        current_start, current_end = intervals[0]
        total = 0
        i = 1
        while i < len(intervals):
            start, end = intervals[i]
            if start <= current_end:
                if end > current_end:
                    current_end = end
            else:
                total += current_end - current_start
                current_start = start
                current_end = end
            i += 1
        total += current_end - current_start
        result[user] = total
    return result


# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    S = [
        ("alice", 0, 10),
        ("bob", 5, 15),
        ("alice", 20, 30),
        ("carol", 8, 9),
    ]

    assert time_span(S) == (0, 30)
    assert time_span([]) == (None, None)

    assert sorted_sessions(S) == [
        ("alice", 0, 10),
        ("bob", 5, 15),
        ("carol", 8, 9),
        ("alice", 20, 30),
    ]
    assert sorted_sessions([]) == []

    assert max_concurrent(S) == 3
    assert max_concurrent([]) == 0

    assert contained_users(S) == {"carol"}
    assert contained_users([("a", 0, 5), ("b", 0, 5)]) == set()

    assert merged_duration_by_user(S) == {"alice": 20, "bob": 10, "carol": 1}
    assert merged_duration_by_user([("a", 0, 10), ("a", 5, 15)]) == {"a": 15}
    assert merged_duration_by_user([]) == {}

    print("p8_task10 (advanced): все assert-тесты пройдены.")
