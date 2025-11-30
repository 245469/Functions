def f(password):
    if len(password) < 6:
        return False
    if len(set(password)) != len(password):
        return False
    return True

if __name__ == "__main__":
    test_passwords = ["ax15", "book123", "A2water3", "qwerty", ""]
    for pwd in test_passwords:
        print(f'f("{pwd}") returns {f(pwd)}')