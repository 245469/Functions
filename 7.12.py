def f(n):
    if n == 1:
        return "*"
    return "*/" * (n - 1) + "*"

if __name__ == "__main__":
    test_cases = [1, 4, 6]
    for n in test_cases:
        print(f'f({n}) returns "{f(n)}"')