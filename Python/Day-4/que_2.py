# Write a program that takes a number from user. If negative number is provided then raises an exception. (Exception handling)

user_input = input("Enter a number: ")
try:
    if user_input < 0:
        raise Exception("Number is negative")
    else:
        print("Number is positive")
except:
    print("Number is negative")
