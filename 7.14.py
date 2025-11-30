def f(number1, number2, operator):
    if operator == '+':
        return number1 + number2
    elif operator == '-':
        return number1 - number2
    elif operator == '*':
        return number1 * number2
    elif operator == '%':
        return number1 % number2
    elif operator == '**':
        return number1 ** number2
    else:
        return "Invalid operator"

if __name__ == "__main__":
    test = [
        (2, 3, "+"),
        (2, 3, "-"),
        (2, 3, "*"),
        (2, 3, "%"),
        (2, 3, "**")
    ]
    for n1, n2, op in test:
        print(f'f({n1},{n2},"{op}") returns {f(n1,n2,op)}')