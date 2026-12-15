def normal_function():
    return 10
    return 20


def generator_function():
    yield 10
    yield 20


print(normal_function())

for value in generator_function():
    print(value)