#Write a program to convert a string value to integer and raise a custom exception. (Hint: Use raise)

user_input=input("Enter a string: ")
try:
    int(user_input)
    print("String converted to integer")
except:
    raise Exception("String cannot be converted to integer")
