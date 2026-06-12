class Teacher:
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = set(can_teach_subjects)
        self.assigned_subjects = set()


def create_schedule(subjects, teachers):
    uncovered = set(subjects)
    schedule = []

    remaining_teachers = teachers[:]

    while uncovered:

        best_teacher = None
        best_score = 0
        best_age = 10**9

        for teacher in remaining_teachers:
            covered = teacher.can_teach_subjects & uncovered
            score = len(covered)

            if score == 0:
                continue

            if (
                score > best_score or
                (score == best_score and teacher.age < best_age)
            ):
                best_teacher = teacher
                best_score = score
                best_age = teacher.age

        if best_teacher is None:
            print("Неможливо покрити всі предмети наявними викладачами.")
            return None

        assigned = best_teacher.can_teach_subjects & uncovered
        best_teacher.assigned_subjects = assigned

        uncovered -= assigned
        schedule.append(best_teacher)
        remaining_teachers.remove(best_teacher)

    return schedule


if __name__ == '__main__':
    # 🎓 Реалистичные университетские предметы (CS / IT)
    subjects = {
        'Лінійна алгебра',
        'Дискретна математика',
        'Алгоритми та структури даних',
        'Бази даних',
        'Операційні системи',
        'Комп’ютерні мережі',
        'Машинне навчання',
        'Штучний інтелект',
        'Кібербезпека',
        'Програмування на Python'
    }

    # 👨‍🏫 Реалистичные преподаватели
    teachers = [
        Teacher(
            "Олександр", "Кириленко", 48,
            "o.kyrylenko@university.edu",
            {"Лінійна алгебра", "Дискретна математика"}
        ),

        Teacher(
            "Марина", "Савченко", 39,
            "m.savchenko@university.edu",
            {"Бази даних"}
        ),

        Teacher(
            "Ігор", "Дяченко", 55,
            "i.diachenko@university.edu",
            {"Операційні системи", "Комп’ютерні мережі"}
        ),

        Teacher(
            "Анна", "Ковальчук", 34,
            "a.kovalchuk@university.edu",
            {"Алгоритми та структури даних", "Дискретна математика"}
        ),

        Teacher(
            "Дмитро", "Романенко", 41,
            "d.romanenko@university.edu",
            {"Машинне навчання", "Штучний інтелект"}
        ),

        Teacher(
            "Світлана", "Мельник", 30,
            "s.melnyk@university.edu",
            {"Програмування на Python", "Алгоритми та структури даних"}
        ),

        Teacher(
            "Віктор", "Бондар", 46,
            "v.bondar@university.edu",
            {"Комп’ютерні мережі", "Кібербезпека"}
        )
    ]

    schedule = create_schedule(subjects, teachers)

    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(teacher.assigned_subjects)}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")