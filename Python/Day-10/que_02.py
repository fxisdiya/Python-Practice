# Make a python script that takes a string as an input, convert characters of
# a string to bold characters(Unicode bold characters)
# E.g. If the input is My World, then the output should be My World


def to_bold(text: str) -> str:
    bold = ""
    for ch in text:
        if "A" <= ch <= "Z":
            # Unicode bold capital letters start at 0x1D400
            bold += chr(ord(ch) - ord("A") + 0x1D400)
        elif "a" <= ch <= "z":
            # Unicode bold small letters start at 0x1D41A
            bold += chr(ord(ch) - ord("a") + 0x1D41A)
        elif "0" <= ch <= "9":
            # Unicode bold digits start at 0x1D7CE
            bold += chr(ord(ch) - ord("0") + 0x1D7CE)
        else:
            # Keep spaces, punctuation, etc.
            bold += ch
    return bold


if __name__ == "__main__":
    user_input = input("Enter a string: ")
    print("Bold version:", to_bold(user_input))
