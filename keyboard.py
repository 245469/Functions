# Funkcje do odczytu dowolnego typu danych z klawiatury

def input_string(message):  #tekst
    return input(message)

def input_integer(message):  #liczba całkowita
    return int(input(message))

def input_real(message):  #liczba rzeczywista
    return float(input(message))

def input_boolean(message):  #logika
    answer = input(message).lower()
    return answer == 'y'