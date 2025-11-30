def f(amount_to_pay):
    coins = [5, 2, 1]
    count = 0
    remaining = amount_to_pay
    
    for coin in coins:
        num = remaining // coin  # How many coins of this value
        count += num
        remaining -= num * coin
    return count

if __name__ == "__main__":
    test_values = [23, 8, 2, 0]

    for value in test_values:
        print(f'f({value}) returns {f(value)}')