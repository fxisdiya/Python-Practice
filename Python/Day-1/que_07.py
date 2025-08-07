str1 = input("Enter string 1: ")
str2 = input("Enter string 2: ")

print("First string is " + str1)
print("Second string is " + str2)


def add_last_two_words(str1, str2):
    if len(str1) < 2:
        return ""
    return str1[:2] + str2[:2]


print(add_last_two_words(str1, str2))
