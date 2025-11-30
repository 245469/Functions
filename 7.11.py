def f(n1, n2, n3):
    return n1 < 0 or n2 < 0 or n3 < 0

if __name__ == "__main__":
    test = [
        (11, 6, -4),
        (5, 4, 14),
        (-1, -2, -3),
        (0, 0, 0)
    ]

    for a, b, c in test:
        print(f'f({a}, {b}, {c}) returns {f(a, b, c)}')