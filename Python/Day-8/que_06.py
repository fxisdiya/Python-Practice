# Write decorator function to implement caching mechanism in the fibonacci 
# function without
#  modifying the existing fibonacci function.
from functools import cache


def cache_result(func):
    @cache
    def wrapper(*args):
        return func(*args)

    return wrapper


@cache_result
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


print(fib(10))
