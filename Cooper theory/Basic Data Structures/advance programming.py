#create a program that calculates the hypothenuse

def Trig(sideA: float ,sideB: float)->float :

    """this calculates the hypothenuse of a triangle when given parameters
       it is important to use numbers
       (the triple quotation allows multi)
    """

    inbracket = sideA**2 + sideB**2

    hypothenuse = inbracket**0.5

    return hypothenuse


sideA = float(input('Enter side A: '))
sideB = float(input('Enter side B: '))

result = Trig(sideA,sideB)

print(result)