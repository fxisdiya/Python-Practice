n = int(input("Enter a number: "))
print("You entered", n)

if 0 < n < 10:
    print("Small")
elif 10 < n < 100:
    print("Medium")
elif n < 1000:
    print("Large")
else:
    print("Invalid")
