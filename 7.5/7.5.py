from rangecheck import in_range

number = int(input("Enter number: "))
x = 2
y = 15

result = in_range(number, x, y)

print(f"Number {number} in the range <{x},{y}>:", "yes" if result else "no")