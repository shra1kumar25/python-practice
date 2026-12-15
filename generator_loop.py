def count_numbers():
    for number in range(1, 6):
        yield number


for value in count_numbers():
    print(value)