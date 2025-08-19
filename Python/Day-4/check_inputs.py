# Write a program check_inputs.py that gets two inputs and checks that the first represents a valid int number and that the second represents a valid float number. (Exception handling)

input_1=input("Enter a number in integer: ")
input_2=input("Enter a number in float: ")
try:
    if input_1.isinstance(int) and input_2.isinstance(float):
        print("Both inputs are valid")
    else:
        print("Invalid input")
except:
    print("Invalid input")
