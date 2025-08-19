class Shape:
    def area(self):
        raise NotImplementedError

    def perimeter(self):
        raise NotImplementedError

    def compare_area(self, other):
        if not isinstance(other, Shape):
            return "Can only compare with another Shape."
        if self.area() > other.area():
            return f"{self.__class__.__name__} has a larger area."
        elif self.area() < other.area():
            return f"{other.__class__.__name__} has a larger area."
        return "Both Shapes have equal area."
    
    def compare_perimeter(self, other):
        if not isinstance(other, Shape):
            return "Can only compare with another Shape."
        if self.perimeter() > other.perimeter():
            return f"{self.__class__.__name__} has a larger perimeter."
        elif self.perimeter() < other.perimeter():
            return f"{other.__class__.__name__} has a larger perimeter."
        return "Both Shapes have equal perimeter."