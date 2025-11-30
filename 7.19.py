def f(number):
    digits = str(number)
    total = 0
    for digit in set(digits):
        count = digits.count(digit)
        if count > 1:
            total += int(digit) * count
    return total

if __name__ == "__main__":
    test_numbers = [1027, 230335, 513553007]
    for num in test_numbers:
        print(f'f({num}) returns {f(num)}')