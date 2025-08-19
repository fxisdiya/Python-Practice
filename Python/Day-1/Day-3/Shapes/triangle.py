import math


class Triangle(Shape):
    def __init__(self, height, base):
        self.height = height
        self.base = base

    def area(self):
        return 0.5 * self.height * self.base

    def perimeter(self):
        hypotenuse = math.sqrt(self.height ** 2 + self.base ** 2)
        return self.height + self.base + hypotenuse

    def description(self):
        return f"A Triangle with base {self.base} and height {self.height}"