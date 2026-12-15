def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Calculating...")
        result = func(*args, **kwargs)
        print("Calculation completed")
        return result
    return wrapper


@my_decorator
def multiply(a, b):
    return a * b


result = multiply(5, 4)
print("Result:", result)