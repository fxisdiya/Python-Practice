# implement a destructor of the objects which voids the object of the Class

class Rectangle:
    def __init__(self , length , side):
        self.length =length
        self.side =side
    
    def __del__(self):
        print("Object Destroyed")

    def area(self):
        return self.length*self.side
    

# create an object of the class
rect = Rectangle(7 , 8)
print(rect.area())