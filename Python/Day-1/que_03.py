n1 = int(input("Enter a number: "))
print("You entered", n1)

n2 = int(input("Enter a number: "))
print("You entered", n2)

n3 = int(input("Enter a number: "))
print("You entered", n3)


def find_largest_number(n1, n2, n3):
    if n1 > n2 and n1 > n3:
        return n1
    elif n2 > n1 and n2 > n3:
        return n2
    else:
        return n3


print("The largest number is:", find_largest_number(n1, n2, n3))
