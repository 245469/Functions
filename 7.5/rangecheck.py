# rangecheck.py
def in_range(number, x, y):
    return x <= number <= y


if __name__ == "__main__":
    print(in_range(5, 2, 10))   # True
    print(in_range(15, 1, 7))   # False