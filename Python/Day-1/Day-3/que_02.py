import math


class Shape:
    def area(self):
        raise NotImplementedError

    def perimeter(self):
        raise NotImplementedError

    def description(self):
        raise NotImplementedError

    def compare_area(self, other):
        if not isinstance(other, Shape):
            return "Can only compare with another Shape."
        if self.area() > other.area():
            return f"{self.__class__.__name__} has a larger area."
        elif self.area() < other.area():
            return f"{other.__class__.__name__} has a larger area."
        return "Both shapes have equal area."

    def compare_perimeter(self, other):
        if not isinstance(other, Shape):
            return "Can only compare with another Shape."
        if self.perimeter() > other.perimeter():
            return f"{self.__class__.__name__} has a larger perimeter."
        elif self.perimeter() < other.perimeter():
            return f"{other.__class__.__name__} has a larger perimeter."
        return "Both shapes have equal perimeter."


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def perimeter(self):
        return 2 * math.pi * self.radius

    def area(self):
        return math.pi * self.radius**2

    def description(self):
        return f"A Circle with radius {self.radius}"


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def perimeter(self):
        return 2 * (self.length + self.width)

    def area(self):
        return self.length * self.width

    def description(self):
        return f"A Rectangle with length {self.length} and width {self.width}"


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def perimeter(self):
        return 4 * self.side

    def area(self):
        return self.side**2

    def description(self):
        return f"A Square with side {self.side}"


class Triangle(Shape):
    def __init__(self, height, base):
        self.height = height
        self.base = base

    def area(self):
        return 0.5 * self.height * self.base

    def perimeter(self):
        hypotenuse = math.sqrt(self.height**2 + self.base**2)
        return self.height + self.base + hypotenuse

    def description(self):
        return f"A Triangle with base {self.base} and height {self.height}"


class Pentagon(Shape):
    def __init__(self, side):
        self.side = side

    def perimeter(self):
        return 5 * self.side

    def area(self):
        factor = math.sqrt(5 * (5 + 2 * math.sqrt(5)))
        return 0.25 * factor * self.side**2

    def description(self):
        return f"A regular Pentagon with side {self.side}"


class Hexagon(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return (3 * math.sqrt(3) / 2) * self.side**2

    def perimeter(self):
        return 6 * self.side

    def description(self):
        return f"A regular Hexagon with side {self.side}"


class Heptagon(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        angle = math.pi / 7
        return (7 / 4) * self.side**2 * math.tan(angle)

    def perimeter(self):
        return 7 * self.side

    def description(self):
        return f"A regular Heptagon with side {self.side}"


class Octagon(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return 2 * (1 + math.sqrt(2)) * self.side**2

    def perimeter(self):
        return 8 * self.side

    def description(self):
        return f"A regular Octagon with side {self.side}"


# Function to get valid user choice
def get_shape_choice():
    while True:
        try:
            choice = int(input(
                "Enter 1 for Circle, 2 for Rectangle, 3 for Square, "
                "4 for Triangle, 5 for Pentagon, 6 for Hexagon, "
                "7 for Heptagon, 8 for Octagon: "
            ))
            if 1 <= choice <= 8:
                return choice
            else:
                print(" Please enter a number between 1 and 8.")
        except ValueError:
            print("Invalid input. Please enter a number.")


# Ask for a valid shape choice
user_input = get_shape_choice()

# ---- Your existing shape creation code ----
if user_input == 1:
    radius = float(input("Enter the radius of the circle: "))
    circle = Circle(radius)
    print(circle.description())
    print(f"Area: {circle.area()}")
    print(f"Perimeter: {circle.perimeter()}")

elif user_input == 2:
    length = float(input("Enter the length of the rectangle: "))
    width = float(input("Enter the width of the rectangle: "))
    rectangle = Rectangle(length, width)
    print(rectangle.description())
    print(f"Area: {rectangle.area()}")
    print(f"Perimeter: {rectangle.perimeter()}")

elif user_input == 3:
    side = float(input("Enter the side of the square: "))
    square = Square(side)
    print(square.description())
    print(f"Area: {square.area()}")
    print(f"Perimeter: {square.perimeter()}")

elif user_input == 4:
    height = float(input("Enter the height of the triangle: "))
    base = float(input("Enter the base of the triangle: "))
    triangle = Triangle(height, base)
    print(triangle.description())
    print(f"Area: {triangle.area()}")
    print(f"Perimeter: {triangle.perimeter()}")

elif user_input == 5:
    side = float(input("Enter the side of the pentagon: "))
    pentagon = Pentagon(side)
    print(pentagon.description())
    print(f"Area: {pentagon.area()}")
    print(f"Perimeter: {pentagon.perimeter()}")

elif user_input == 6:
    side = float(input("Enter the side of the hexagon: "))
    hexagon = Hexagon(side)
    print(hexagon.description())
    print(f"Area: {hexagon.area()}")
    print(f"Perimeter: {hexagon.perimeter()}")

elif user_input == 7:
    side = float(input("Enter the side of the heptagon: "))
    heptagon = Heptagon(side)
    print(heptagon.description())
    print(f"Area: {heptagon.area()}")
    print(f"Perimeter: {heptagon.perimeter()}")

elif user_input == 8:
    side = float(input("Enter the side of the octagon: "))
    octagon = Octagon(side)
    print(octagon.description())
    print(f"Area: {octagon.area()}")
    print(f"Perimeter: {octagon.perimeter()}")