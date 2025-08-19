# Implement basic function for finding factorial of single number.
#  (function must sleep or 0.001second after each iteration)
# Analyse time taken, cpu usage, memory usage.

import time
import psutil


def factorial(num):
    
    fact = 1
    for i in range(1, num + 1):
        fact = fact * i
        time.sleep(0.001)
    return fact


def main():
    num = int(input("Enter a number: "))
    start_time = time.time()
    result = factorial(num)
    end_time = time.time()
    print(f"The factorial of {num} is {result}")
    print(f"Time taken: {end_time - start_time} seconds")
    print(f"CPU usage: {psutil.cpu_percent()}%")
    print(f"Memory usage: {psutil.virtual_memory().percent}%")
