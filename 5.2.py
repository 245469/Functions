def m_to_cm(n):
    return n*100

def cm_to_m(n):
    return n/100

def cm_to_inch(n):
    return n/2.54

def inch_to_cm(n):
    return n*2.54

def feet_to_cm(n):
    return n*30.48

def feet_inches_to_cm(feet, inches):
    return feet * 30.48 + inches * 2.54

if __name__ == "__main__":
    # only execute when you run this module
    # so you can test the functions in this place
    print(f'2m = {m_to_cm(2)}cm')
    print(f'532cm = {cm_to_m(532)}m')
    print(f'15cm = {cm_to_inch(15)}inch')
    print(f'15cal = {inch_to_cm(15)}cm')
    print(f'5 feet = {feet_to_cm(5)}cm')
    print(f'5 feet 4 inches = {feet_inches_to_cm(5, 4)}cm')