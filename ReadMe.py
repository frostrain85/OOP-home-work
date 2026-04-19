class Student:
    def __init__(self, name, surname, courses_in_progress=None):
        self.name = name
        self.surname = surname
        self.courses_in_progress = courses_in_progress if courses_in_progress else []
        self.grades = {}

    def add_grade(self, course, grade):
        if course in self.courses_in_progress:
            if course in self.grades:
                self.grades[course].append(grade)
            else:
                self.grades[course] = [grade]
            print(f"Оценка {grade} добавлена студенту {self.name} {self.surname} за курс {course}")
        else:
            print(f"Студент {self.name} {self.surname} не записан на курс {course}")

    def average_grade(self):
        total_grades = []
        for grades_list in self.grades.values():
            total_grades.extend(grades_list)
        if total_grades:
            return sum(total_grades) / len(total_grades)
        return 0

    def __str__(self):
        return f"Студент: {self.name} {self.surname}, курсы: {', '.join(self.courses_in_progress)}, средняя оценка: {self.average_grade():.2f}"

class Lecturer:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.lecture_grades = {}

    def add_lecture_grade(self, course, grade):
        if course in self.lecture_grades:
            self.lecture_grades[course].append(grade)
        else:
            self.lecture_grades[course] = [grade]
        print(f"Оценка {grade} добавлена лектору {self.name} {self.surname} за курс {course}")

    def average_lecture_grade(self, course=None):
        if course:
            if course in self.lecture_grades and self.lecture_grades[course]:
                return sum(self.lecture_grades[course]) / len(self.lecture_grades[course])
            return 0
        else:
            total_grades = []
            for grades_list in self.lecture_grades.values():
                total_grades.extend(grades_list)
            if total_grades:
                return sum(total_grades) / len(total_grades)
            return 0

    def __str__(self):
        avg_grade = self.average_lecture_grade()
        return f"Лектор: {self.name} {self.surname}, средняя оценка за лекции: {avg_grade:.2f}"

class Reviewer:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname

    def rate_homework(self, student, course, grade):
        if isinstance(student, Student) and course in student.courses_in_progress:
            student.add_grade(course, grade)
        else:
            print("Ошибка: студент не найден или не записан на курс")

    def __str__(self):
        return f"Рецензент: {self.name} {self.surname}"

# Создаём студентов
student1 = Student("Иван", "Петров", ["Python", "Java"])
student2 = Student("Мария", "Сидорова", ["Python", "C++"])

# Создаём лекторов
lecturer1 = Lecturer("Алексей", "Иванов")
lecturer2 = Lecturer("Елена", "Козлова")

# Создаём рецензентов
reviewer1 = Reviewer("Сергей", "Смирнов")
reviewer2 = Reviewer("Ольга", "Васильева")

print("=== ВЫЗОВ МЕТОДОВ ===")

# Методы студентов
print("\nМетоды студентов:")
student1.add_grade("Python", 8)
student1.add_grade("Java", 9)
student2.add_grade("Python", 7)
student2.add_grade("C++", 10)

print(student1)
print(student2)

# Методы лекторов
print("\nМетоды лекторов:")
lecturer1.add_lecture_grade("Python", 9)
lecturer1.add_lecture_grade("Python", 8)
lecturer2.add_lecture_grade("Java", 7)
lecturer2.add_lecture_grade("C++", 9)

print(lecturer1)
print(lecturer2)

# Методы рецензентов
print("\nМетоды рецензентов:")
reviewer1.rate_homework(student1, "Python", 9)
reviewer1.rate_homework(student2, "Python", 8)
reviewer2.rate_homework(student1, "Java", 8)
reviewer2.rate_homework(student2, "C++", 9)

print(reviewer1)
print(reviewer2)

def average_student_grade_by_course(students, course):
    """
    Подсчёт средней оценки за домашние задания по всем студентам в рамках конкретного курса.

    Args:
        students (list): список студентов
        course (str): название курса

    Returns:
        float: средняя оценка по курсу
    """
    total_grades = []
    for student in students:
        if course in student.grades:
            total_grades.extend(student.grades[course])
    if total_grades:
        average = sum(total_grades) / len(total_grades)
        print(f"Средняя оценка за домашние задания по курсу '{course}': {average:.2f}")
        return average
    else:
        print(f"По курсу '{course}' нет оценок")
        return 0

def average_lecturer_grade_by_course(lecturers, course):
    """
    Подсчёт средней оценки за лекции всех лекторов в рамках курса.

    Args:
        lecturers (list): список лекторов
        course (str): название курса

    Returns:
        float: средняя оценка лекторов по курсу
    """
    total_grades = []
    for lecturer in lecturers:
        if course in lecturer.lecture_grades:
            total_grades.extend(lecturer.lecture_grades[course])
    if total_grades:
        average = sum(total_grades) / len(total_grades)
        print(f"Средняя оценка за лекции по курсу '{course}': {average:.2f}")
        return average
    else:
        print(f"По курсу '{course}' нет оценок лекторов")
        return 0
