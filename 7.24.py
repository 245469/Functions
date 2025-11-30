def f(expression):
    result = 0
    number = 0
    operator = '+'
    
    for char in expression:
        if char.isdigit(): # to warunek sprawdzający, czy dany znak char jest cyfrą
            number = int(char)
            if operator == '+':
                result += number
            elif operator == '-':
                result -= number
        else:
            operator = char
    return result

if __name__ == "__main__":
    test = ["2+3", "3+8+1", "2+3-4+5-0"]
    for expr in test:
        print(f'f("{expr}") returns {f(expr)}')