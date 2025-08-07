input_str = input("Enter the string: ")
insert_str = input("Enter the string to insert in the middle: ")

print("Entered string:", input_str)


def insert_middle_string(input_str, insert_str):
    mid = len(input_str) // 2

    if len(input_str) % 2 != 0:
        # Remove middle character
        input_str = input_str[:mid] + input_str[mid + 1:]

    # Insert the given string in the middle
    return input_str[:mid] + insert_str + input_str[mid:]


modified = insert_middle_string(input_str, insert_str)
print("Modified string:", modified)
