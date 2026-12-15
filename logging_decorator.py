from functools import wraps

def log_function(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling function: {func.__name__}")
        print("Arguments:", args)

        result = func(*args, **kwargs)

        print("Returned:", result)
        return result

    return wrapper


@log_function
def add(a, b):
    return a + b


add(10, 20)