import math


class Octagon(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return 2 * (1 + math.sqrt(2)) * self.side ** 2

    def perimeter(self):
        return 8 * self.side

    def description(self):
        return f"A regular Octagon with side {self.side}"