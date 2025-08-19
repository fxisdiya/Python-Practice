# Write a python program to find Urls from a given string.(Regex)

import re
try:
    url="https://www.w3schools.com/python/python_regex.asp"

    pattern=re.compile(r"http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\(\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+")
    result=re.findall(pattern,url)
    print(result)
except ImportError:
    print("Regex is not installed")

