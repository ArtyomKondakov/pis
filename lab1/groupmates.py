groupmates = [
    {
        "name": "Василий",
        "group": "912-2",
        "age": 19,
        "marks": [4, 3, 5, 5, 4]
    },
    {
        "name": "Анна",
        "group": "912-1",
        "age": 18,
        "marks": [3, 2, 3, 4, 3]
    },
    {
        "name": "Георгий",
        "group": "912-2",
        "age": 19,
        "marks": [3, 5, 4, 3, 5]
    },
    {
        "name": "Валентина",
        "group": "912-1",
        "age": 18,
        "marks": [5, 5, 5, 4, 5]
    }
]


def print_students(students):
    print(
        "Имя студента".ljust(15),
        "Группа".ljust(8),
        "Возраст".ljust(8),
        "Оценки".ljust(20)
    )

    for student in students:
        print(
            student["name"].ljust(15),
            student["group"].ljust(8),
            str(student["age"]).ljust(8),
            str(student["marks"]).ljust(20)
        )

    print("\n")


# print_students(groupmates)


def filter_students_by_avg(students, min_avg):
    selected = []

    for st in students:
        marks = st["marks"]

        s = 0
        count = 0

        for m in marks:
            s += m
            count += 1

        avg = s / count

        if avg > min_avg:
            selected.append(st)

    return selected


students = filter_students_by_avg(groupmates, 3)

print("Студенты со средним баллом выше 3:")
print_students(students)
