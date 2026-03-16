def get_avg_grade(grades_dict):
    """функция вычисления средней оценки чтобы не повторяться в классах"""
    if not grades_dict:
        return 0
    else:
        all_grades = []
        for grades_list in grades_dict.values():
            for grade in grades_list:
                all_grades.append(grade)
    if len(all_grades) > 0:
        result = sum(all_grades) / len(all_grades)
    else:
        result = 0
    return result

def avg_grade_students_by_course(student_list, course_name):
    """функция для подсчета средней оценки за домашние задания
       по всем студентам в рамках конкретного курса
       (в качестве аргументов принимаем список студентов и название курса);"""
    all_grades = []
    for student in student_list:
        if course_name in student.grades:
            all_grades.extend(student.grades[course_name])
    if not all_grades:
        return 0
    return sum(all_grades) / len(all_grades)

def avg_grade_lecturers_by_course(lecturer_list, course_name):
    """Функция для подсчета средней оценки за лекции всех лекторов в рамках курса
       (в качестве аргумента принимаем список лекторов и название курса)."""
    all_grades = []
    for lecturer in lecturer_list:
       if course_name in lecturer.grades:
           all_grades.extend(lecturer.grades[course_name])

    if not all_grades:
        return 0
    return sum(all_grades) / len(all_grades)


class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if not (isinstance(lecturer, Lecturer) and course in lecturer.courses_attached
                and course in self.courses_in_progress and 0 <= grade <= 10):
            return ('Или такого лектора нет, или курса у него такого нет,'
                    ' или у студента такого курса нет либо оценка вне диапазона')
        else:
            lecturer.grades.setdefault(course, []).append(grade)

    def __str__(self):
        сourse_in_progress = ", ".join(self.courses_in_progress)
        finished_courses = ", ".join(self.finished_courses)
        avg_grade = get_avg_grade(self.grades)
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg_grade}\n"
                f"Курсы в процессе изучения: {сourse_in_progress}\n"
                f"Завершенные курсы: {finished_courses}")

    def __lt__(self, not_self):
        if not isinstance(not_self, Student):
            return 'должен быть в классе Student'
        else:
            return get_avg_grade(self.grades) < get_avg_grade(not_self.grades)

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def __str__(self):
        avg_grade = get_avg_grade(self.grades)
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {avg_grade}")

    def __lt__(self, not_self):
        if not isinstance(not_self, Lecturer):
            return 'Должен быть в классе Lecturer'
        return get_avg_grade(self.grades) < get_avg_grade(not_self.grades)

class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course].append(grade)
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


best_student = Student('Ruoy', 'Eman', 'your_gender')
best_student.finished_courses += ['Git']
best_student.courses_in_progress += ['Python']
# best_student.grades['Git'] = [10,10,10,10,10]
# best_student.grades['Python'] = [10,10]
# print(best_student.finished_courses)
# print(best_student.courses_in_progress)
# print(best_student.grades)

cool_mentor = Reviewer('Some', 'Buddy')
cool_mentor.courses_attached += ['Python']

# print(cool_mentor.courses_attached)

cool_mentor.rate_hw(best_student, 'Python', 10)
cool_mentor.rate_hw(best_student, 'Python', 10)
cool_mentor.rate_hw(best_student, 'Python', 10)

# print(best_student.grades)

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')

print(isinstance(lecturer, Mentor))  # True
print(isinstance(reviewer, Mentor))  # True
print(lecturer.courses_attached)  # []
print(reviewer.courses_attached)  # []

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
student = Student('Алёхина', 'Ольга', 'Ж')

student.courses_in_progress += ['Python', 'Java']
lecturer.courses_attached += ['Python', 'C++']
reviewer.courses_attached += ['Python', 'C++']

##  Блок проверочного кода из заданий
print(student.rate_lecture(lecturer, 'Python', 7))  # None
print(student.rate_lecture(lecturer, 'Java', 8))  # Ошибка
print(student.rate_lecture(lecturer, 'С++', 8))  # Ошибка
print(student.rate_lecture(reviewer, 'Python', 6))  # Ошибка

print(lecturer.grades)  # {'Python': [7]}

print(reviewer)
print(lecturer)
print(student)

## Блок полевых испытаний

## Создайте по 2 экземпляра каждого класса

student_1 = Student('Сёмен', 'Алексеев', 'М')
student_2 = Student('Мария', 'Константинова', 'Ж')

lecturer_1 = Lecturer('Галина', 'Гусакова')
lecturer_2 = Lecturer('Прокопий', 'Эммануилов')

reviewer_1 = Reviewer('Геннадий', 'Ермолов')
reviewer_2 = Reviewer('Зинаида', 'Шашечкина')

## Задаем всем курсы
student_1.courses_in_progress += ['Python', 'Git']
student_2.courses_in_progress += ['Python']

student_1.finished_courses += ['Введение в программирование']
student_2.finished_courses += ['Java']

lecturer_1.courses_attached += ['Python']
lecturer_2.courses_attached += ['Python', 'Git']

reviewer_1.courses_attached += ['Python']
reviewer_2.courses_attached += ['Git']

## Вызываем все созданные методы(rate_lecture, rate_hw)

student_1.rate_lecture(lecturer_1,'Python', 7)
student_2.rate_lecture(lecturer_1,'Python', 3)

student_1.rate_lecture(lecturer_2, 'Git', 6)
student_2.rate_lecture(lecturer_2, 'Python', 10)

reviewer_1.rate_hw(student_1, 'Python', 10)
reviewer_1.rate_hw(student_2, 'Python', 4)
reviewer_2.rate_hw(student_1, 'Git', 10)
reviewer_2.rate_hw(student_2, 'Git', 4)

## вызываем переназначенный __str__ и смотрим что покажет в каждом экземпляре:

print(student_1, '\n')
print(student_2, '\n')
print(lecturer_1, '\n')
print(lecturer_2, '\n')
print(reviewer_1, '\n')
print(reviewer_2, '\n')

## смотрим сравнение

print(f"Студент 1 < Студент 2: {student_1 < student_2}\n")
print(f"Лектор 1 > Лектор 2: {lecturer_1 > lecturer_2}\n")

## вызываем функцию подсчета средней оценки за домашние задания по всем студентам в рамках курса:

avg_grade_stud_1_stud_2 = avg_grade_students_by_course([student_1,student_2], 'Python')

print(f'Cредняя оценка всех студентов по курсу Python: {avg_grade_stud_1_stud_2:.1f}')

## вызываем функцию подсчета средней оценки за лекции всех лекторов в рамках курса

avg_grade_lect_1_lect_2 = avg_grade_lecturers_by_course([lecturer_1,lecturer_2],'Python')

print(f'Cредняя оценка всех лекторов по курсу Python: {avg_grade_lect_1_lect_2:.1f}')

