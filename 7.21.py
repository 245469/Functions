def f(number1, number2, number3):
    return max(number1, number2, number3) - min(number1, number2, number3)

if __name__ == "__main__":
    test = [(7,4,9), (2,12,8)]
    for n1, n2, n3 in test:
        print(f'f({n1},{n2},{n3}) returns {f(n1,n2,n3)}')