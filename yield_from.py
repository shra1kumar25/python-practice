def first():
    yield 10
    yield 20


def second():
    yield 30
    yield 40


def combined():
    yield from first()
    yield from second()


for value in combined():
    print(value)