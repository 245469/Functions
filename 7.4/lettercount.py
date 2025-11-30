def count_letter(text, letter):
    count = 0
    for char in text:
        if char == letter:
            count += 1
    return count

if __name__ == "__main__":
    print(count_letter("test", "t"))  # powinno wypisać 2