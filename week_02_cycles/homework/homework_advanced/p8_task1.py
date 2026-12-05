# p8_task1.py — Домашняя работа 8, продвинутый уровень.
# Задача 1. Инкрементальный агрегатор логов из файла.
#
# Файл лога содержит строки вида:
#     "<timestamp> <user> <action>"
# Нужно прочитать файл построчно, не загружая всё в память,
# и построить сводку.
#
# Подзадачи:
#   6.1. Вернуть словарь {user: количество строк}, читая файл итеративно
#        (через for line in f, без readlines).
#   6.2. Вернуть множество действий (третий столбец) из файла.
#   6.3. Вернуть словарь {user: множество действий} — какие действия
#        делал каждый пользователь (без дубликатов).
#   6.4. Вернуть кортеж (user, action, count) — самая частая пара
#        (пользователь, действие); при равенстве — лексикографически
#        меньшая пара. Считать через while по списку пар.
#   6.5. Вернуть список пользователей, у которых есть действие "login",
#        но нет "logout" (в порядке первого появления в файле).
#        Использовать enumerate и множества.


def user_line_counts(path: str) -> dict[str, int]:
    """Возвращает словарь {user: количество строк}, читая файл итеративно."""
    counts = {}
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) >= 3:
                user = parts[1]
                if user not in counts:
                    counts[user] = 0
                counts[user] += 1
    return counts


def all_actions(path: str) -> set[str]:
    """Возвращает множество всех действий из файла."""
    actions = set()
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) >= 3:
                actions.add(parts[2])
    return actions


def actions_by_user(path: str) -> dict[str, set[str]]:
    """Возвращает словарь {user: множество действий}."""
    user_actions = {}
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) >= 3:
                user = parts[1]
                action = parts[2]
                if user not in user_actions:
                    user_actions[user] = set()
                user_actions[user].add(action)
    return user_actions


def top_user_action(path: str) -> tuple[str | None, str | None, int]:
    """Возвращает кортеж (user, action, count) — самая частая пара (пользователь, действие)."""
    counts = {}
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.split()
            if len(parts) >= 3:
                pair = (parts[1], parts[2])
                if pair not in counts:
                    counts[pair] = 0
                counts[pair] += 1
    if not counts:
        return (None, None, 0)
    pairs = sorted(counts)
    top_pair = pairs[0]
    top_count = counts[top_pair]
    i = 0
    while i < len(pairs):
        pair = pairs[i]
        if counts[pair] > top_count:
            top_pair = pair
            top_count = counts[pair]
        i += 1
    return (top_pair[0], top_pair[1], top_count)


def logged_in_not_out(path: str) -> list[str]:
    """Возвращает список пользователей, у которых есть действие "login", но нет "logout"."""
    login_users = set()
    logout_users = set()
    user_order = {}
    with open(path, "r", encoding="utf-8") as f:
        for i, line in enumerate(f):
            parts = line.split()
            if len(parts) >= 3:
                user = parts[1]
                action = parts[2]
                if user not in user_order:
                    user_order[user] = i
                if action == "login":
                    login_users.add(user)
                if action == "logout":
                    logout_users.add(user)
    result = []
    for user in user_order:
        if user in login_users and user not in logout_users:
            result.append(user)
    return result

# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    import os
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "app.log")
        with open(path, "w", encoding="utf-8") as f:
            f.write("10:00 alice login\n")
            f.write("10:01 bob login\n")
            f.write("10:02 alice upload\n")
            f.write("10:03 alice login\n")
            f.write("10:04 carol login\n")
            f.write("10:05 bob logout\n")
            f.write("10:06 carol upload\n")

        assert user_line_counts(path) == {"alice": 3, "bob": 2, "carol": 2}

        assert all_actions(path) == {"login", "upload", "logout"}

        assert actions_by_user(path) == {
            "alice": {"login", "upload"},
            "bob": {"login", "logout"},
            "carol": {"login", "upload"},
        }

        assert top_user_action(path) == ("alice", "login", 2)

        # login есть у всех, logout только у bob -> alice и carol
        assert logged_in_not_out(path) == ["alice", "carol"]

    # пустой файл
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "empty.log")
        open(path, "w", encoding="utf-8").close()

        assert user_line_counts(path) == {}
        assert all_actions(path) == set()
        assert actions_by_user(path) == {}
        assert top_user_action(path) == (None, None, 0)
        assert logged_in_not_out(path) == []

    print("p8_task6 (advanced): все assert-тесты пройдены.")
