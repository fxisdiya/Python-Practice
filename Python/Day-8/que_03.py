# Calculate time taken by function in the function execution using decorator.
import time
from functools import wraps


def measure_time(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Finished '{func.__name__}' in {end - start:.4f} secs")
        return result

    return wrapper


@measure_time
def waste_some_time(num):
    time.sleep(num)
    return num


print(waste_some_time(2))
print(waste_some_time.__name__)