n1 = int(input("Enter number 1: "))
n2 = int(input("Enter number 2: "))

print("The number1 is:", n1)
print("The number2 is:", n2)


def swap_1(n1, n2):
    temp = n1
    n1 = n2
    n2 = temp
    return n1, n2


print("The swapped numbers (using temp) are:", swap_1(n1, n2))


def swap_2(n1, n2):
    n1 = n1 + n2
    n2 = n1 - n2
    n1 = n1 - n2
    return n1, n2


print("The swapped numbers (using arithmetic) are:", swap_2(n1, n2))
