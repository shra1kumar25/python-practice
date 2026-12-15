def my_generator():
    value = yield "Generator started"

    yield f"Received: {value}"


result = my_generator()

print(next(result))
print(result.send(100))