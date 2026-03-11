class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age if age >= 0 else self.__raise_age_error()
    
    @staticmethod
    def __raise_age_error():
        raise ValueError("Возраст не может быть отрицательным")

    def introduce(self):
        print(f"Меня зовут {self.name}, мне {self.__age} лет")

    def have_birthday(self):
        self.__age += 1
        print(f"{self.name}, с днём рождения! Теперь вам {self.__age} лет")

    # Геттер для возраста
    def get_age(self):
        return self.__age

    # Сеттер для возраста
    def set_age(self, new_age):
        if new_age >= 0:
            self.__age = new_age
        else:
            print("Ошибка: возраст не может быть отрицательным")

# Задание 1
print("=== Задание 1 ===")
person1 = Person("Анна", 25)
person2 = Person("Иван", 30)
person1.introduce()
person2.introduce()

# Задание 2
print("\n=== Задание 2 ===")
person3 = Person("Мария", 20)
person3.have_birthday()
person3.have_birthday()

# Попытка создать объект с отрицательным возрастом
try:
    person_error = Person("Ошибка", -5)
except ValueError as e:
    print(f"Ошибка при создании объекта: {e}")

# Задание 3
print("\n=== Задание 3 ===")
person4 = Person("Петр", 40)
print(f"Возраст через get_age: {person4.get_age()}")
person4.set_age(45)
print(f"Новый возраст: {person4.get_age()}")
person4.set_age(-10)  # Попытка установить отрицательный возраст