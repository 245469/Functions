###
# Calculates the area of a triangle based on the lengths
# of the triangle's sides
#
import math
a = int(input("Enter a: "))
b = int(input("Enter b: "))
c = int(input("Enter c: "))

def triangle_area(a,b,c):
    s = (0.5 * (a + b + c))
    A = math.sqrt(s * (s - a) * (s - b) * (s - c))
    return A
H = triangle_area(a,b,c)
print(f'The area of ​​a triangle with sides {a},{b} and {c} is {H}')