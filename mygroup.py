from math import isfinite
from statistics import mean

EXAMS = ("ПИС", "ОС", "Метрология")
STUDENTS = [
    {"name": name, "surname": surname, "exams": EXAMS, "marks": marks}
    for name, surname, marks in [
        ("Лев", "Мельников", (5, 5, 4)),
        ("Вера", "Орлова", (4, 5, 4)),
        ("Нина", "Лебедева", (5, 5, 5)),
        ("Тимур", "Власов", (3, 4, 4)),
        ("Роман", "Зорин", (4, 4, 4)),
        ("Алина", "Соколова", (5, 4, 5)),
    ]
]

def above_threshold(students, threshold):
    return [student for student in students if mean(student["marks"]) > threshold]

def main():
    try:
        threshold = float(input("Порог среднего балла: ").strip().replace(",", "."))
    except (ValueError, EOFError):
        print("Введите число от 0 до 5.")
        return
    if not isfinite(threshold) or not 0 <= threshold <= 5:
        print("Введите число от 0 до 5.")
        return
    selected = above_threshold(STUDENTS, threshold)
    if not selected:
        print("Студентов с баллом выше порога нет.")
        return
    print(f"{'Имя':12} {'Фамилия':14} {'Экзамены':24} {'Оценки':9} Средний балл")
    for student in selected:
        exams = ", ".join(student["exams"])
        marks = ", ".join(map(str, student["marks"]))
        print(f"{student['name']:12} {student['surname']:14} {exams:24} {marks:9} {mean(student['marks']):.2f}")

if __name__ == "__main__":
    main()
