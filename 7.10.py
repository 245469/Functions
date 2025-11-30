def f(x, y):
    count = 0
    for num in range(x, y):
        if num < 0 and num % 2 == 0:
            count += 1
    return count

if __name__ == "__main__":
    print(f'f(-7,8) returns {f(-7,8)}')
    print(f'f(-1,11) returns {f(-1,11)}')