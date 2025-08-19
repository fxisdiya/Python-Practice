import math


class Pentagon(Shape):
    def __init__(self, side):
        self.side = side

    def perimeter(self):
        return 5 * self.side

    def area(self):
        factor = math.sqrt(5 * (5 + 2 * math.sqrt(5)))
        return 0.25 * factor * self.side ** 2

    def description(self):
        return f"A regular Pentagon with side {self.side}"