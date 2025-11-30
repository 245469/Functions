def f(product_code):
    total = 0
    for i in range(3):  # sumujemy pierwsze trzy cyfry
        total += int(product_code[i])
    if int(product_code[3]) == total % 7:
        return True
    else:
        return False

if __name__ == "__main__":
    # testy funkcji
    codes = ["1082", "2035", "1114", "7071"]
    for code in codes:
        print(f'{code} -> {f(code)}')