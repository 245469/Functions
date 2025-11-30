def f(palindrome):
    # Porównujemy tekst z jego odwróconą wersją
    return palindrome == palindrome[::-1]

if __name__ == "__main__":
    test_values = ["radar", "12-11-21", "book"]
    for val in test_values:
        print(f'f("{val}") returns {f(val)}')