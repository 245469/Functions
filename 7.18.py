def f(sentence):
    # Zamieniamy wszystkie spacje na pusty ciąg znaków
    return sentence.replace(" ", "")

if __name__ == "__main__":
    test_sentences = [
        "integrated development environment",
        "A programming language is a system of notation for writing computer programs"
    ]
    
    for s in test_sentences:
        print(f'f("{s}") returns "{f(s)}"')