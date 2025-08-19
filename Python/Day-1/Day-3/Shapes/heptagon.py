import math


class Heptagon(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        angle = math.pi / 7
        return (7 / 4) * self.side ** 2 * math.tan(angle)

    def perimeter(self):
        return 7 * self.side

    def description(self):
        return f"A regular Heptagon with side {self.side}"
