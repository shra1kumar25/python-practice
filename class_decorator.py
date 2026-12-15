class MyDecorator:
    def __init__(self, func):
        self.func = func

    def __call__(self):
        print("Before function execution")
        self.func()
        print("After function execution")


@MyDecorator
def greet():
    print("Hello!")


greet()