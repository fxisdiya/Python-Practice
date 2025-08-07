user_str = input("Enter string ")
print("The string is:", user_str)


def remove_odd_places(user_str):
    result = ""
    for i in range(len(user_str)):
        if i % 2 != 0:
            result += user_str[i]
    return result


print("The modified string is:", remove_odd_places(user_str))
