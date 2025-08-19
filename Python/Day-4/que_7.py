# Write a Python program to convert a date of yyyy-mm-dd format to dd-mm-yyyy format.(Regex)

import re
try:
    date="2021-12-31"
    pattern=re.compile(r"(\d{4})-(\d{2})-(\d{2})")
    result=re.sub(pattern,r"\3-\2-\1",date)
    print(result)
except ImportError:
    print("Regex is not installed")