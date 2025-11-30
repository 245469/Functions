def f(x, y):
    total = 0
    for num in range(x, y + 1):
        if num % 2 == 0 and num % 3 == 0 and num % 4 != 0:
            total += num
    return total

if __name__ == "__main__":
    test = [(1, 20), (10, 30)]
    for x, y in test:
        print(f'f({x},{y}) returns {f(x, y)}')