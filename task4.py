# task4.py
# Задание 4: Наследование, класс Student

from task1_3 import Person

class Student(Person):
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id

    def introduce(self):
        print(f"Я студент {self.name}, мой ID: {self.student_id}, мне {self.get_age()} лет")

print("=== Задание 4 ===")
student1 = Student("Алексей", 20, "S12345")
student1.introduce()
student1.have_birthday()
print(f"Возраст студента: {student1.get_age()}")