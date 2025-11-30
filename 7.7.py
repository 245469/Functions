def f(binary_number):
    for char in binary_number:
        if char not in ("0", "1"):
            return False
    return True

if __name__ == "__main__":
    # Test funkcji
    print(f("101101"))          # True
    print(f("1311a10100"))      # False