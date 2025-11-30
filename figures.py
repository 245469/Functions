import turtle

def draw_square(pen, length):
    for _ in range(4): # rysowanie kwadratu
        pen.forward(length) # żółw idzie do przodu o x pikseli
        pen.right(90) # żółw obraca się o 90 stopni w prawo
    pen.setheading(0)  # Reset kierunku żółwia
    #pen.hideturtle() # Ukrywa kursor żółwia po skończonym rysowaniu

def draw_triangle(pen, length):
    pen.forward(length)   # podstawa
    pen.left(120)
    pen.forward(length)
    pen.left(120)
    pen.forward(length)
    pen.left(120)
    pen.setheading(0) 
    #pen.hideturtle()

def draw_rectangle(pen, length_a, length_b):
    pen.forward(length_a)
    pen.right(90)
    pen.forward(length_b)
    pen.right(90)
    pen.forward(length_a)
    pen.right(90)
    pen.forward(length_b)
    pen.setheading(0)  
    #pen.hideturtle()