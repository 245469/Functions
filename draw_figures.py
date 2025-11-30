import turtle

from figures import draw_square  # importujemy funkcję z naszego modułu

window = turtle.Screen() # tworzy okno do rysowania
window.bgcolor("lightblue") # kolor tła

draw_square(100)  # rysujemy kwadrat o boku 100

window.mainloop() # Utrzymuje okno otwarte do momentu, aż użytkownik je zamknie
