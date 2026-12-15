import time
from functools import wraps

def calculate_time(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()

        print("Execution time:", round(end - start, 4), "seconds")
        return result

    return wrapper


@calculate_time
def calculate_sum():
    total = sum(range(1000000))
    print("Total:", total)


calculate_sum()