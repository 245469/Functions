def f(n):
    if n == 1:
        return 0
    elif n == 2:
        return 1
    
    a, b = 0, 1  # pierwsze dwie wartości ciągu
    for _ in range(3, n+1):
        c = a + b
        a = b
        b = c
    return b

if __name__ == "__main__":
    test_values = [5, 9]
    for val in test_values:
        print(f'f({val}) returns {f(val)}')