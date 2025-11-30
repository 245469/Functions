def f(n):
    result = ""
    for i in range(1, n + 1):
        result += str(i)
    return result

if __name__ == "__main__":
    test_cases = [4, 11, 7]
    for n in test_cases:
        print(f'f({n}) returns "{f(n)}"')