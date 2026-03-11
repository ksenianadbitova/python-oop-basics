# task5.py
# Задание 5: Полиморфизм, список объектов

from task1_3 import Person
from task4 import Student

def greet_all(people):
    for person in people:
        person.introduce()

print("=== Задание 5 ===")

# Создаём список объектов
people_list = [
    Person("Ольга", 28),
    Student("Дмитрий", 22, "S67890"),
    Person("Сергей", 35),
    Student("Елена", 19, "S11111")
]

greet_all(people_list)

# Добавляем ещё одного студента (пункт 3 задания)
print("\nПосле добавления ещё одного студента:")
people_list.append(Student("Максим", 21, "S99999"))
greet_all(people_list)