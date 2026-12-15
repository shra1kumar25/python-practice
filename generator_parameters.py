def multiplication_table(number):
    for i in range(1, 11):
        yield number * i


for result in multiplication_table(5):
    print(result)