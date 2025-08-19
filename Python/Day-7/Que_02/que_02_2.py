# b Take list of N numbers and find their factorial using multithreading 
# and show 
# after result of all number is ready.

import threading
import math
import time


def calc_factorial(num, results, index):
    """Calculate factorial and store in results list at the correct index."""
    # Added a small delay to simulate long computation
    time.sleep(0.01)
    results[index] = math.factorial(num)


def main():
    # Input validation
    while True:
        user_input = input("Enter numbers separated by spaces: ").strip()
        if not user_input:
            print("Please enter at least one number.")
            continue
        try:
            nums = list(map(int, user_input.split()))
            break
        except ValueError:
            print("Invalid input! Please enter only integers.")
    
    n = len(nums)
    results = [None] * n
    threads = []

    # Create and start threads
    for i, num in enumerate(nums):
        t = threading.Thread(target=calc_factorial, args=(num, results, i))
        threads.append(t)
        t.start()

    # Wait for all threads to complete
    for t in threads:
        t.join()

    # Print results after all computations are done
    print("\nFactorials of given numbers:")
    for num, fact in zip(nums, results):
        print(f"{num}! = {fact}")


if __name__ == "__main__":
    main()
