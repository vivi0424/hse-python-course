# p8_task4.py — Домашняя работа 4, продвинутый уровень.
# Задача 4. Валидатор пакетов зависимостей.
#
# Пакеты описаны словарём {пакет: множество зависимостей}.
# Зависимости — имена других пакетов.
#
# Подзадачи:
#   9.1. Вернуть множество пакетов, от которых никто не зависит
#        (листья: нет входящих рёбер).
#   9.2. Вернуть множество пакетов, у которых нет зависимостей
#        (корни: пустое множество зависимостей).
#   9.3. Вернуть True, если есть цикл зависимостей
#        (простой DFS с while и множеством visited/stack).
#   9.4. Вернуть список пакетов в порядке топологической сортировки
#        (Kahn: while + словарь входящих степеней + множество готовых).
#        Если есть цикл — вернуть пустой список.
#   9.5. Вернуть словарь {пакет: число транзитивных зависимостей}
#        (все достижимые пакеты, без самого пакета).


def leaf_packages(graph: dict[str, set[str]]) -> set[str]:
    """Возвращает множество пакетов, от которых никто не зависит."""
    dependencies = set()
    for package in graph:
        for dep in graph[package]:
            dependencies.add(dep)
    return set(graph) - dependencies


def root_packages(graph: dict[str, set[str]]) -> set[str]:
    """Возвращает множество пакетов без зависимостей."""
    result = set()
    for package in graph:
        if not graph[package]:
            result.add(package)
    return result


def has_cycle(graph: dict[str, set[str]]) -> bool:
    """Возвращает True, если есть цикл зависимостей."""
    visited = set()
    stack = set()
    for package in graph:
        if package in visited:
            continue
        queue = [(package, False)]
        while queue:
            node, finished = queue.pop()
            if finished:
                stack.remove(node)
                visited.add(node)
            else:
                if node in stack:
                    return True
                if node in visited:
                    continue
                stack.add(node)
                queue.append((node, True))
                for dep in graph.get(node, set()):
                    queue.append((dep, False))
    return False


def topo_order(graph: dict[str, set[str]]) -> list[str]:
    """Возвращает топологический порядок или [] при цикле."""
    """Возвращает топологический порядок или пустой список при цикле."""
    degrees = {}
    ready = set()
    result = []
    for package in graph:
        degrees[package] = len(graph[package])
        if degrees[package] == 0:
            ready.add(package)
    while ready:
        package = ready.pop()
        result.append(package)
        for other in graph:
            if package in graph[other]:
                degrees[other] -= 1
                if degrees[other] == 0:
                    ready.add(other)
    if len(result) != len(graph):
        return []
    return result


def transitive_counts(graph: dict[str, set[str]]) -> dict[str, int]:
    """Возвращает словарь с количеством всех достижимых зависимостей."""
    result = {}
    for package in graph:
        visited = set()
        stack = list(graph[package])
        while stack:
            dep = stack.pop()
            if dep not in visited:
                visited.add(dep)
                for other in graph.get(dep, set()):
                    stack.append(other)
        visited.discard(package)
        result[package] = len(visited)
    return result


# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    G = {
        "app": {"lib", "utils"},
        "lib": {"utils"},
        "utils": set(),
    }

    assert leaf_packages(G) == {"app"}
    assert leaf_packages({}) == set()

    assert root_packages(G) == {"utils"}
    assert root_packages({}) == set()

    assert has_cycle(G) is False
    assert has_cycle({"a": {"b"}, "b": {"a"}}) is True
    assert has_cycle({"a": {"b"}, "b": {"c"}, "c": set()}) is False
    assert has_cycle({}) is False

    order = topo_order(G)
    assert order.index("utils") < order.index("lib") < order.index("app")
    assert topo_order({"a": {"b"}, "b": {"a"}}) == []
    assert topo_order({}) == []

    assert transitive_counts(G) == {"app": 2, "lib": 1, "utils": 0}
    assert transitive_counts({"a": {"b"}, "b": {"a"}}) == {"a": 1, "b": 1}
    assert transitive_counts({}) == {}

    print("p8_task9 (advanced): все assert-тесты пройдены.")
