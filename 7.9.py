def f(number, even):
    number = abs(number)  # in case number is negative
    total = 0
    for digit in str(number):
        digit = int(digit)
        if even and digit % 2 == 0:  # sum even digits
            total += digit
        elif not even and digit % 2 != 0:  # sum odd digits
            total += digit
    return total

if __name__ == "__main__":
    test = [
        (3124, True),
        (3124, False),
        (20576, False),
        (20576, True),
        (13115, True)
    ]
    
    for num, parity in test:
        print(f'f({num},{parity}) returns {f(num, parity)}')