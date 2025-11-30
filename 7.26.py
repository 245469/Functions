def f(text):
    if len(text) <= 1:
        return text
    return '-'.join(text)

if __name__ == "__main__":
    test_cases = ["Univesity", "UE", "x", ""]
    for t in test_cases:
        print(f'f("{t}") returns "{f(t)}"')