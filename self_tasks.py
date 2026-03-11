class Rectangle:
    def __init__(self, width, height):
        if width < 0 or height < 0:
            raise ValueError("Стороны не могут быть отрицательными")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height

class Square(Rectangle):
    def __init__(self, side):
        if side < 0:
            raise ValueError("Сторона не может быть отрицательной")
        super().__init__(side, side)

# Демонстрация работы
print("=== Задача 1–3: Rectangle и Square ===")

# Прямоугольник
rect1 = Rectangle(5, 10)
print(f"Прямоугольник: {rect1.width}x{rect1.height}")
print(f"Площадь: {rect1.area()}")
print(f"Периметр: {rect1.perimeter()}")
print(f"Является квадратом? {rect1.is_square()}")

# Квадрат
sq1 = Square(7)
print(f"\nКвадрат: сторона {sq1.width}")
print(f"Площадь: {sq1.area()}")
print(f"Периметр: {sq1.perimeter()}")
print(f"Является квадратом? {sq1.is_square()}")

# Проверка на ошибку
try:
    rect_error = Rectangle(-1, 5)
except ValueError as e:
    print(f"\nОшибка при создании Rectangle: {e}")

try:
    sq_error = Square(-3)
except ValueError as e:
    print(f"Ошибка при создании Square: {e}")