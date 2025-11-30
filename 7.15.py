def f(detector):
    count = 0
    for char in detector:
        if char == '+':
            count += 1
        elif char == '-':
            count -= 1
        if count >= 3:
            return True
    return False

if __name__ == "__main__":
    test_cases = [
        "+-+++-+---",
        "+-+-+-+-+-",
        "+-++-+--",
        "+-++-++-+---"
    ]
    for case in test_cases:
        print(f'f("{case}") returns {f(case)}')