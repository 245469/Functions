###
# Draws each of the figures (square, triangle, rectangle) twice,
# in different locations
#
import turtle
from figures import draw_square, draw_triangle, draw_rectangle  # Twój moduł z funkcjami draw_square, draw_triangle, draw_rectangle
# Set up the screen
window = turtle.Screen()
window.bgcolor("lightblue")

# Create the turtle
pen = turtle.Turtle()
pen.speed(5)

# Draw first square
pen.penup()
pen.goto(-150, 200)
pen.pendown()
draw_square(pen, 100)

# Draw second square
pen.penup()
pen.goto(100, 200)
pen.pendown()
draw_square(pen, 100)

# Draw first triangle
pen.penup()
pen.goto(-150, -50)
pen.pendown()
draw_triangle(pen, 100)

# Draw second triangle
pen.penup()
pen.goto(100, -50)
pen.pendown()
draw_triangle(pen, 100)

# Draw first rectangle
pen.penup()
pen.goto(-150, -150)
pen.pendown()
draw_rectangle(pen, 150, 80)

# Draw second rectangle
pen.penup()
pen.goto(100, -150)
pen.pendown()
draw_rectangle(pen, 150, 80)

# Hide the turtle and finish
pen.hideturtle()
window.mainloop()
