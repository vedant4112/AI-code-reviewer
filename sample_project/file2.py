def divide(a, b):
    return a / b


def process_numbers(numbers):

    total = 0

    for n in numbers:
        if n > 0:
            if n % 2 == 0:
                total += n
            else:
                if n > 100:
                    total += n
                else:
                    total += 1

    return total