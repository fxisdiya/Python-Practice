user_str = input("Enter a string: ")
print("The string is:", user_str)


class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


user_name = input("Enter your name: ")
user_age = int(input("Enter your age: "))
User(user_name, user_age).display()
