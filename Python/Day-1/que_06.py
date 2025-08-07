input_str = input("Enter the string: ")
print("The string is:", input_str)


def count_frq(input_str):
    freq = {}
    for char in input_str:
        if char in freq:
            freq[char] += 1
        else:
            freq[char] = 1
    return freq


print("The frequency of each character is:", count_frq(input_str))
