# Implement basic function for finding factorial of single number. 
# (function  sleep or 0.001second after each iteration)
# a.Take list of N numbers and find their factorial without using  and
#  show after results of all numbers are ready.

import time


def factorial(nums, n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
        time.sleep(0.001)
    return fact


user_input = input("Enter a list of numbers separated by spaces: ")
nums = list(map(int, user_input.split()))
n = len(nums)
print(factorial(nums, n))
