def power(x, n):
    if n == 0:
        return 1
    # Rekurencja: x^n = x * x^(n-1)
    return x * power(x, n-1)

if __name__ == "__main__":
    x = 5
    n = 3
    result = power(x, n)
    print(f'{x}^{n} = {result}')