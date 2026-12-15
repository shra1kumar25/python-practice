from functools import wraps

def my_decorator(func):
    @wraps(func)
    def wrapper():
        print("Before execution")
        func()
        print("After execution")
    return wrapper


@my_decorator
def greet():
    """This function displays a greeting."""
    print("Hello!")


greet()

print("Function name:", greet.__name__)
print("Documentation:", greet.__doc__)