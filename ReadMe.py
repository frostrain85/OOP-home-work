class Reviewer:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"



class Lecturer:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.grades = []  # список оценок за лекции

    def get_average_grade(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        avg_grade = self.get_average_grade()
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {avg_grade:.1f}")



class Student:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_in_progress = []
        self.finished_courses = []
        self.homework_grades = []  # оценки за домашние задания

    def get_average_homework_grade(self):
        if not self.homework_grades:
            return 0
        return sum(self.homework_grades) / len(self.homework_grades)

    def __str__(self):
        avg_hw_grade = self.get_average_homework_grade()
        courses_in_progress_str = ', '.join(self.courses_in_progress) if self.courses_in_progress else 'нет'
        finished_courses_str = ', '.join(self.finished_courses) if self.finished_courses else 'нет'

        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg_hw_grade:.1f}\n"
                f"Курсы в процессе изучения: {courses_in_progress_str}\n"
                f"Завершенные курсы: {finished_courses_str}")

class Lecturer(Lecturer):  # наследуем от ранее определённого класса
    def __lt__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_grade() < other.get_average_grade()
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_grade() <= other.get_average_grade()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_grade() == other.get_average_grade()
        return NotImplemented

    def __ne__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_grade() != other.get_average_grade()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_grade() > other.get_average_grade()
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Lecturer):
            return self.get_average_grade() >= other.get_average_grade()
        return NotImplemented



class Student(Student):  # аналогично наследуем
    def __lt__(self, other):
        if isinstance(other, Student):
            return self.get_average_homework_grade() < other.get_average_homework_grade()
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, Student):
            return self.get_average_homework_grade() <= other.get_average_homework_grade()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Student):
            return self.get_average_homework_grade() == other.get_average_homework_grade()
        return NotImplemented

    def __ne__(self, other):
        if isinstance(other, Student):
            return self.get_average_homework_grade() != other.get_average_homework_grade()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Student):
            return self.get_average_homework_grade() > other.get_average_homework_grade()
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Student):
            return self.get_average_homework_grade() >= other.get_average_homework_grade()
        return NotImplemented

# Создаём объекты
reviewer = Reviewer("Some", "Buddy")
lecturer1 = Lecturer("Some", "Buddy")
lecturer2 = Lecturer("John", "Doe")
student1 = Student("Ruoy", "Eman")
student2 = Student("Alice", "Smith")

# Заполняем данные
lecturer1.grades = [9, 10, 10]  # средняя 9.7
lecturer2.grades = [8, 9, 9]     # средняя 8.7

student1.homework_grades = [10, 9, 10]  # средняя 9.7
student1.courses_in_progress = ["Python", "Git"]
student1.finished_courses = ["Введение в программирование"]

student2.homework_grades = [8, 8, 9]  # средняя 8.3

# Проверяем вывод
print(reviewer)
print("\n" + str(lecturer1))
print("\n" + str(lecturer2))
print("\n" + str(student1))
print("\n" + str(student2))

# Проверяем сравнение
print(f"\nLecturer1 > Lecturer2: {lecturer1 > lecturer2}")
print(f"Student1 > Student2: {student1 > student2}")
