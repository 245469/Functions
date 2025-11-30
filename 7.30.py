def sum_natural(n):
    if n == 1:
        return 1
    # Rekurencja: suma od 1 do n = n + suma od 1 do n-1
    return n + sum_natural(n-1)

if __name__ == "__main__":
    n = 10
    result = sum_natural(n)
    print(f'Suma liczb naturalnych od 1 do {n} wynosi {result}')