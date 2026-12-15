from functools import wraps

def handle_exception(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as error:
            print("Error occurred:", error)

    return wrapper


@handle_exception
def divide(a, b):
    return a / b


print("Result:", divide(10, 2))
print("-----")
print("Result:", divide(10, 0))