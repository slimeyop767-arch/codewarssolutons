def square_digits(num):
    squared = num ** 2
    return int("".join(str(int(digit) ** 2) for digit in str(num)))