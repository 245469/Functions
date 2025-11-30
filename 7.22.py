def f(name):
    words = name.split() # dzieli tekst na listę słów
    acronym = ""  # pusty ciąg, do którego będziemy doklejać pierwsze litery
    for word in words:
        acronym += word[0]  # dodajemy pierwszą literę każdego słowa
    return acronym
if __name__ == "__main__":
    test_sentences = ["Internet of Things", "For Your Information", "Python"]
    for sentence in test_sentences:
        print(f'f("{sentence}") returns "{f(sentence)}"')