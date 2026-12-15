def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Function started")
        result = func(*args, **kwargs)
        print("Function completed")
        return result
    return wrapper


@my_decorator
def greet():
    print("Hello!")


@my_decorator
def add(a, b):
    print("Sum:", a + b)


greet()
print("-----")
add(10, 20)