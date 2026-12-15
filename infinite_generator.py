def infinite_numbers():
    number = 1

    while True:
        yield number
        number += 1


result = infinite_numbers()

for i in range(5):
    print(next(result))