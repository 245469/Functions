from lettercount import count_letter

if __name__ == "__main__":
    text = "You never get a second chance to make a first impression"
    letter = "o"

    print(text)
    result = count_letter(text, letter)
    print(f"The number of letter '{letter}': {result}")