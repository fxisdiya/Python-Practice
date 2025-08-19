# Write a python program to check valid IPV4 and IPV6 ip address (Regex)

import re
try:
    ip="89.207.132.170"
    pattern=re.compile(r"(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})")
    pattern=re.compile(r"")
    result=re.findall(pattern,ip)
    print(result)
except ImportError:
    print("Regex is not installed")