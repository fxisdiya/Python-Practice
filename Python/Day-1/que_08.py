input_str = input("Enter the string: ")
print("The string is:", input_str)


def add_ing(input_str):
    if len(input_str) < 3:
        return input_str
    if input_str[-3:] == "ing":
        input_str = input_str + "ly"
    else:
        input_str = input_str + "ing"
    return input_str


print("The modified string is:", add_ing(input_str))
