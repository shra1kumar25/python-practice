def my_generator():
    yield "Python"
    yield "FastAPI"
    yield "Django"


result = my_generator()

print(next(result))
print(next(result))
print(next(result))