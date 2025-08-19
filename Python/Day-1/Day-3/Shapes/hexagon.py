import math


class Hexagon(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return (3 * math.sqrt(3) / 2) * self.side ** 2

    def perimeter(self):
        return 6 * self.side

    def description(self):
        return f"A regular Hexagon with side {self.side}"