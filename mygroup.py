exams = ["ПИС", "ОС", "Метрология"]
students = [
    {"name": "Лев", "surname": "Мельников", "exams": exams, "marks": [5, 5, 4]},
    {"name": "Вера", "surname": "Орлова", "exams": exams, "marks": [4, 5, 4]},
    {"name": "Нина", "surname": "Лебедева", "exams": exams, "marks": [5, 5, 5]},
    {"name": "Тимур", "surname": "Власов", "exams": exams, "marks": [3, 4, 4]},
    {"name": "Роман", "surname": "Зорин", "exams": exams, "marks": [4, 4, 4]},
    {"name": "Алина", "surname": "Соколова", "exams": exams, "marks": [5, 4, 5]},
]


def above_threshold(students, threshold):
    result = []
    for student in students:
        marks = student["marks"]
        average = sum(marks) / len(marks)
        if average > threshold:
            result.append(student)
    return result


def main():
    try:
        threshold = float(input("Порог среднего балла: ").replace(",", "."))
    except (ValueError, EOFError):
        print("Введите число от 0 до 5.")
        return

    if not 0 <= threshold <= 5:
        print("Введите число от 0 до 5.")
        return

    selected = above_threshold(students, threshold)
    if not selected:
        print("Студентов с баллом выше порога нет.")

    for student in selected:
        marks = student["marks"]
        average = sum(marks) / len(marks)
        print(student["name"], student["surname"], student["exams"], marks, round(average, 2))


if __name__ == "__main__":
    main()
