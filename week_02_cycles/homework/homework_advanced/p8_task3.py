# p8_task3.py — Домашняя работа 8, продвинутый уровень.
# Задача 3. Ротация и слияние лог-файлов на диске.
#
# Есть директория с несколькими лог-файлами *.log.
# Нужно их прочитать, объединить, отфильтровать и записать сводку.
#
# Подзадачи:
#   8.1. Вернуть список путей к *.log в директории (отсортированный).
#   8.2. Вернуть список всех непустых строк из всех файлов
#        (в порядке файлов, затем строк).
#   8.3. Вернуть множество пользователей (первое слово строки)
#        по всем файлам.
#   8.4. Записать в out_path объединённые строки, содержащие
#        подстроку needle, и вернуть число записанных строк.
#   8.5. Вернуть словарь {file_name: число непустых строк}
#        для всех *.log в директории.

import os

def list_logs(dir_path: str) -> list[str]:
    """Возвращает список путей к *.log в директории (отсортированный)."""
    result = []
    for file_name in os.listdir(dir_path):
        if file_name.endswith(".log"):
            path = os.path.join(dir_path, file_name)
            if os.path.isfile(path):
                result.append(path)
    return sorted(result)


def read_all_lines(dir_path: str) -> list[str]:
    """Возвращает все непустые строки из всех *.log (порядок файлов сохраняется)."""
    result = []
    for path in list_logs(dir_path):
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    result.append(line)
    return result


def users_in_logs(dir_path: str) -> set[str]:
    """Возвращает множество первых слов строк по всем файлам."""
    users = set()
    for line in read_all_lines(dir_path):
        parts = line.split()
        users.add(parts[0])
    return users


def filter_to_file(dir_path: str, out_path: str, needle: str) -> int:
    """Возвращает число записанных строк с needle в out_path."""
    count = 0
    lines = read_all_lines(dir_path)
    with open(out_path, "w", encoding="utf-8") as f:
        for line in lines:
            if needle in line:
                f.write(line + "\n")
                count += 1
    return count


def line_counts_by_file(dir_path: str) -> dict[str, int]:
    """Возвращает {имя файла: число непустых строк}."""
    result = {}
    for path in list_logs(dir_path):
        count = 0
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    count += 1
        file_name = os.path.basename(path)
        result[file_name] = count
    return result


# ============================================================
# Assert-тесты
# ============================================================

if __name__ == "__main__":
    import os
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        a = os.path.join(tmp, "a.log")
        b = os.path.join(tmp, "b.log")
        c = os.path.join(tmp, "c.txt")  # не .log, не должен попасть

        with open(a, "w", encoding="utf-8") as f:
            f.write("alice login\n")
            f.write("bob upload\n")
            f.write("\n")

        with open(b, "w", encoding="utf-8") as f:
            f.write("alice logout\n")
            f.write("carol login\n")

        with open(c, "w", encoding="utf-8") as f:
            f.write("ignored line\n")

        assert list_logs(tmp) == [a, b]

        assert read_all_lines(tmp) == [
            "alice login", "bob upload",
            "alice logout", "carol login",
        ]

        assert users_in_logs(tmp) == {"alice", "bob", "carol"}

        out = os.path.join(tmp, "out.log")
        n = filter_to_file(tmp, out, "login")
        assert n == 2 # изменила на 2, потому что в read_all_lines(tmp) есть 2 строки с "login"
        with open(out, encoding="utf-8") as f:
            assert [ln.rstrip("\n") for ln in f] == [
                "alice login", "carol login",
            ]

        assert line_counts_by_file(tmp) == {
            os.path.basename(a): 2,
            os.path.basename(b): 2,
            os.path.basename(out): 2,   # добавила out.log в ожидаемый результат
        }

    # пустая директория
    with tempfile.TemporaryDirectory() as tmp:
        assert list_logs(tmp) == []
        assert read_all_lines(tmp) == []
        assert users_in_logs(tmp) == set()
        assert line_counts_by_file(tmp) == {}

    print("p8_task8 (advanced): все assert-тесты пройдены.")
