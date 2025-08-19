# Implement basic function for finding n'th fibonacci number of series.
#  (function must sleep for 0.001second after each iteration)
# a. Take list of N numbers and find respective fibonacci number without using
#  multiprocessing
#  and show after results of all numbers are ready.
import time


def fibonacci(n):
    """Return the nth Fibonacci number with a 0.001s delay per iteration."""
    if n <= 0:
        return 0
    elif n == 1:
        return 1

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
        time.sleep(0.001)  # simulate delay
    return b


# Take input list
nums = list(map(int, input("Enter numbers separated by spaces: ").split()))

# Store results
results = []
for num in nums:
    results.append((num, fibonacci(num)))

# Show all results after processing
print("\nFibonacci Results:")
for num, fib in results:
    print(f"Fibonacci({num}) = {fib}")


