# Serialization & Deserialization
# Create a simple class(e.g. Employee) with some attributes(e.g. name, age, gender) and serialize-deserialize objects using JSON and Pickle and compare both of these methods. (Take values from user as inputs at the first time)

import pickle
import json

class Employee:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def __repr__(self):
        return f"Employee(name={self.name}, age={self.age}, gender={self.gender})"

# ====== Take user input ======
name = input("Enter the name: ")
age = int(input("Enter the age: "))
gender = input("Enter the gender: ")

emp = Employee(name, age, gender)

#JSON Serialization 
with open("emp.json", "w") as f:
    json.dump(emp.__dict__, f)  # store as dict

# JSON Deserialization 
with open("emp.json", "r") as f:
    data = json.load(f)
    emp_from_json = Employee(**data)
    print("From JSON:", emp_from_json)

#  Pickle Serialization
with open("emp.pickle", "wb") as f:
    pickle.dump(emp, f)  

#Pickle Deserialization 
with open("emp.pickle", "rb") as f:
    emp_from_pickle = pickle.load(f)
    print("From Pickle:", emp_from_pickle)
