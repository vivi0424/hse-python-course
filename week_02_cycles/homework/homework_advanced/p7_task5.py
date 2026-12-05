"""
Задача 5 (advanced). Таблица оценок: аналитика по студентам.

Таблица — список списков: строки — студенты, столбцы — оценки.
Имена студентов — отдельный список names той же длины.

5.1. Верните плоский список всех оценок.
5.2. Верните список средних оценок по студентам.
5.3. Верните список имён студентов со средним >= 4.5.
5.4. Верните dict: {имя: средняя оценка}.
5.5. Верните список имён студентов, отсортированных
     по средней оценке по убыванию.
"""


def flat(grades):
    """Возвращает плоский список всех оценок."""
    return [grade for student_grades in grades for grade in student_grades]


def averages(grades):
    """Возвращает список средних оценок по студентам."""
    return [sum(student_grades) / len(student_grades) for student_grades in grades]


def top_students(names, grades):
    """Возвращает список имён студентов со средним >= 4.5."""
    return [name for name, avg in zip(names, averages(grades)) if avg >= 4.5]


def name_to_average(names, grades):
    """Возвращает dict: {имя: средняя оценка}."""
    return {name: avg for name, avg in zip(names, averages(grades))}


def sorted_names(names, grades):
    """Возвращает список имён студентов, отсортированных по средней оценке по убыванию."""
    return [name for name, _ in sorted(zip(names, averages(grades)), key=lambda x: x[1], reverse=True)]


if __name__ == "__main__":
    names = ["Ann", "Bob", "Cara"]
    grades = [[5, 5, 4], [3, 3, 4], [5, 5, 5]]
    assert flat(grades) == [5, 5, 4, 3, 3, 4, 5, 5, 5]
    assert averages(grades) == [14 / 3, 10 / 3, 5.0]
    assert top_students(names, grades) == ["Ann", "Cara"]  # добавила Ann, потому что у неё среднее 4.67
    assert name_to_average(names, grades) == {
        "Ann": 14 / 3,
        "Bob": 10 / 3,
        "Cara": 5.0,
    }
    assert sorted_names(names, grades) == ["Cara", "Ann", "Bob"]
    print("task5 (advanced): все тесты пройдены.")
