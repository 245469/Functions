def f(dice):
    max_count = 0
    current_count = 1

    for i in range(1, len(dice)):
        if dice[i] == dice[i - 1]:
            current_count += 1
        else:
            current_count = 1
        if current_count > max_count:
            max_count = current_count

    return max_count

if __name__ == "__main__":
    test_sequences = ["5233165554211", "2133", "33325252525252525"]
    for seq in test_sequences:
        print(f'f("{seq}") returns {f(seq)}')