# ДЗ 7. Система управління навчальним центром

#Деталі валідації, які я взяла (в самому тексті ДЗ нови не були вказані):
#   - вік: від 14 до 100 років;
#   - середній бал: від 0 до 100;
#   - рівні доступу адміністратора: 1, 2, 3.
import copy
# 1. Дескриптори для валідації (пояснення роблю для себе, щоб потім нагадати собі деталі)
# Дескриптор - це окремий клас, який перевіряє значення атрибута кожного разу, коли його записуємо (наприклад, student.age = 20).Перевірку пишемо один раз, а використовувати можемо в багатьох класах.

# Базовий дескриптор. В ньому лежить спільна логіка для всіх інших.
class ValidatedField:
# __set_name__ викликається автоматично, коли пишемо в класі наприклад: age = AgeField()
# name - це назва атрибута ("age"). Справжнє значення будемо зберігати в атрибуті з підкресленням ("_age").
    def __set_name__(self, owner, name):
        self.private_name = "_" + name

# __get__ викликається, коли читаємо значення: print(student.age)
    def __get__(self, instance, owner):
# Якщо звертаються через клас (Person.age), а не через об'єкт,повертаємо сам дескриптор
        if instance is None:
            return self
        return getattr(instance, self.private_name)
# __set__ викликається, коли записуємо значення: student.age = 20
    def __set__(self, instance, value):
        self.validate(value)  # спочатку перевіряємо
        setattr(instance, self.private_name, value)  # потім зберігаємо

# Метод перевірки. У базовому класі нічого не перевіряє,а в дочірніх класах ми його перевизначимо.
    def validate(self, value):
        pass

# Ім'я та прізвище: рядок, не порожній
class NameField(ValidatedField):
    def validate(self, value):
        if not isinstance(value, str):
            raise TypeError("Ім'я та прізвище мають бути рядком")
        if value.strip() == "":
            raise ValueError("Ім'я та прізвище не можуть бути порожніми")

# Вік: ціле число від 14 до 100
class AgeField(ValidatedField):
    def validate(self, value):
        if not isinstance(value, int):
            raise TypeError("Вік має бути цілим числом")
        if value < 14 or value > 100:
            raise ValueError("Вік має бути від 14 до 100 років")

# Email: рядок, рівно один символ @ і крапка після @
class EmailField(ValidatedField):
    def validate(self, value):
        if not isinstance(value, str):
            raise TypeError("Email має бути рядком")
        if value.count("@") != 1:
            raise ValueError("Email має містити рівно один символ @")
        # split("@") ділить рядок на дві частини: до @ і після @
        domain = value.split("@")[1]
        if "." not in domain:
            raise ValueError("Email має містити крапку після @ (наприклад, gmail.com)")

# Середній бал: число від 0 до 100
class GradeField(ValidatedField):
    def validate(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError("Середній бал має бути числом")
        if value < 0 or value > 100:
            raise ValueError("Середній бал має бути від 0 до 100")

# Погодинна ставка: число більше за 0
class RateField(ValidatedField):
    def validate(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError("Погодинна ставка має бути числом")
        if value <= 0:
            raise ValueError("Погодинна ставка має бути більшою за 0")

# 2. Базовий класс Person
class Person:
# Підключаємо дескриптори. Тепер кожен запис self.age = ... або self.email = ... буде перевірятись.
    first_name = NameField()
    last_name = NameField()
    age = AgeField()
    email = EmailField()

    def __init__(self, first_name, last_name, age, email):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email

    def __str__(self):
        return f"{self.first_name} {self.last_name}, {self.age} р., {self.email}"

# 3. Дочірні класи
#Студент
class Student(Person):
    average_grade = GradeField()
    def __init__(self, first_name, last_name, age, email,
                 group_number, courses, average_grade):
        # Викликаємо конструктор Person, щоб не писати ще раз ім'я, вік і т.д.
        super().__init__(first_name, last_name, age, email)
        self.group_number = group_number
        self.courses = courses  # список курсів
        self.average_grade = average_grade

    def __str__(self):
        return (f"Студент: {super().__str__()} | група: {self.group_number} | "
                f"курси: {self.courses} | середній бал: {self.average_grade}")

    # student1 < student2 -> порівнюємо за середнім балом.
    def __lt__(self, other):
        return self.average_grade < other.average_grade

#Викладач
class Teacher(Person):
    hourly_rate = RateField()
    def __init__(self, first_name, last_name, age, email,
                 specialization, experience, hourly_rate):
        super().__init__(first_name, last_name, age, email)

    # Досвід перевіряємо звичайним if (без дескриптора)
        if not isinstance(experience, int):
            raise TypeError("Досвід роботи має бути цілим числом (років)")
        if experience < 0:
            raise ValueError("Досвід роботи не може бути від'ємним")

        self.specialization = specialization
        self.experience = experience  # досвід у роках
        self.hourly_rate = hourly_rate

    def __str__(self):
        return (f"Викладач: {super().__str__()} | спеціалізація: {self.specialization} | "
                f"досвід: {self.experience} р. | ставка: {self.hourly_rate} грн/год")

    # teacher1 < teacher2 -> порівнюємо за досвідом роботи
    def __lt__(self, other):
        return self.experience < other.experience


# Адміністратор
class Administrator(Person):
    allowed_access_levels = [1, 2, 3] # Дозволені рівні доступу
    def __init__(self, first_name, last_name, age, email,
                 position, access_level):
        super().__init__(first_name, last_name, age, email)
        if access_level not in Administrator.allowed_access_levels:
            raise ValueError("Рівень доступу має бути 1, 2 або 3")
        self.position = position
        self.access_level = access_level

    def __str__(self):
        return (f"Адміністратор: {super().__str__()} | посада: {self.position} | "
                f"рівень доступу: {self.access_level}")

# 4. PROTOTYPE (КЛОНУВАННЯ)
# Базовий клас з методом clone().
# copy.deepcopy робить глибоку копію: копіюються і всі списки та об'єкти всередині, тому копія повністю незалежна від оригіналу.
class Prototype:
    def clone(self):
        return copy.deepcopy(self)


# Навчальна група
class StudyGroup(Prototype):
    def __init__(self, name, students):
        self.name = name
        self.students = students  # список об'єктів Student
    def __str__(self):
        names = []
        for student in self.students:
            names.append(student.first_name + " " + student.last_name)
        return f"Група {self.name}: {names}"

# Шаблон курсу
class CourseTemplate(Prototype):
    def __init__(self, title, topics, hours):
        self.title = title
        self.topics = topics  # список тем
        self.hours = hours

    def __str__(self):
        return f"Курс '{self.title}' ({self.hours} год): {self.topics}"


# Навчальний план
class StudyPlan(Prototype):
    def __init__(self, name, courses):
        self.name = name
        self.courses = courses  # список об'єктів CourseTemplate

    def __str__(self):
        titles = []
        for course in self.courses:
            titles.append(course.title)
        return f"Навчальний план '{self.name}': {titles}"

# 5. Тестування

print("========== Створення людей ==========")
student1 = Student("Анна", "Коваленко", 20, "anna@gmail.com", "PY-01", ["Python", "SQL"], 88)
student2 = Student("Олег", "Петренко", 22, "oleg@gmail.com", "PY-01", ["Python"], 75)
teacher1 = Teacher("Євген", "Арефа", 35, "evgen@hillel.ua", "Python", 10, 500)
teacher2 = Teacher("Ірина", "Шевченко", 30, "iryna@hillel.ua", "SQL", 5, 400)
admin = Administrator("Марія", "Бондар", 40, "maria@hillel.ua", "Менеджер", 2)

print(student1)
print(student2)
print(teacher1)
print(teacher2)
print(admin)

print()
print("========== Порівняння ==========")
print("student1 > student2 (за балом):", student1 > student2)
print("student1 < student2 (за балом):", student1 < student2)
print("teacher1 > teacher2 (за досвідом):", teacher1 > teacher2)
print("teacher1 < teacher2 (за досвідом):", teacher1 < teacher2)

print()
print("========== Невалідні дані ==========")
# try / except: пробуємо створити об'єкт з поганими даними. Якщо виникне помилка - ловимо її і виводимо повідомлення,щоб програма не зупинилась.

try:
    Person("", "Іваненко", 25, "test@gmail.com")
except ValueError as error:
    print("ValueError:", error)

try:
    Person("Іван", "Іваненко", "двадцять", "test@gmail.com")
except TypeError as error:
    print("TypeError:", error)

try:
    Person("Іван", "Іваненко", 5, "test@gmail.com")
except ValueError as error:
    print("ValueError:", error)

try:
    Person("Іван", "Іваненко", 25, "testgmail.com")
except ValueError as error:
    print("ValueError:", error)

try:
    Person("Іван", "Іваненко", 25, "test@gmail")
except ValueError as error:
    print("ValueError:", error)

try:
    Student("Іван", "Іваненко", 20, "ivan@gmail.com", "PY-02", ["Python"], 150)
except ValueError as error:
    print("ValueError:", error)

try:
    Teacher("Петро", "Сидоренко", 40, "petro@gmail.com", "Java", 7, -100)
except ValueError as error:
    print("ValueError:", error)

try:
    Teacher("Петро", "Сидоренко", 40, "petro@gmail.com", "Java", -3, 300)
except ValueError as error:
    print("ValueError:", error)

try:
    Administrator("Ольга", "Мельник", 45, "olga@gmail.com", "Директор", 10)
except ValueError as error:
    print("ValueError:", error)

# Дескриптор перевіряє значення не тільки при створенні, а й при зміні
try:
    student1.age = 200
except ValueError as error:
    print("ValueError (зміна віку):", error)

print("Вік student1 залишився:", student1.age)

print()
print("========== Prototype: навчальна група ==========")
group = StudyGroup("PY-01", [student1, student2])
group_copy = group.clone()

# Змінюємо тільки копію
group_copy.name = "PY-02"
group_copy.students[0].first_name = "Ганна"
group_copy.students.pop()  # видаляємо останнього студента з копії

print("Оригінал:", group)
print("Копія:   ", group_copy)
print("Це різні об'єкти?", group is not group_copy)

print()
print("========== Prototype: шаблон курсу ==========")
python_course = CourseTemplate("Python Basic", ["Змінні", "Цикли", "Функції"], 40)
python_pro = python_course.clone()

python_pro.title = "Python Pro"
python_pro.topics.append("ООП")
python_pro.hours = 60

print("Оригінал:", python_course)
print("Копія:   ", python_pro)

print()
print("========== Prototype: навчальний план ==========")
sql_course = CourseTemplate("SQL", ["SELECT", "JOIN"], 20)
plan = StudyPlan("Backend-розробник", [python_course, sql_course])
plan_copy = plan.clone()

plan_copy.name = "Data Analyst"
plan_copy.courses[0].title = "Python для аналітики"
plan_copy.courses.append(CourseTemplate("Excel", ["Формули"], 10))

print("Оригінал:", plan)
print("Копія:   ", plan_copy)
print("Перший курс в оригіналі не змінився:", plan.courses[0].title)
