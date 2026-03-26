import math



#dispatch
def dispatch():
    
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power of")
    print("6. Square root")
    print("7. Trigonometry")
    print("8. Fahrenheit to Celsius")
    print("9. Celsius to Fahrenheit")
    
    operator = int(input("Choose a operator: "))

    if operator == 1:
        addition()
    if operator == 2:
        subtraction()
    if operator == 3:
        multiplication()
    if operator == 4:
        division()
    if operator == 5:
        powerof()
    if operator == 6:
        squareroot()
    if operator == 7:
        trigonometry()
    if operator == 8:
        farencel()
    if operator == 9:
        celciheit()      



#addition
def addition():
    add_1 = int(input("First Number: "))
    add_2 = int(input("Second Number: "))

    solved_add = add_1 + add_2
    print(solved_add)

#subtraction
def subtraction():
    sub_1 = int(input("First Number: ")) 
    sub_2 = int(input("Second Number: "))

    solved_sub = sub_1 - sub_2
    print(solved_sub)

#multiplication
def multiplication():
    mul_1 = int(input("First Number: ")) 
    mul_2 = int(input("Second Number: "))

    solved_mul = mul_1 * mul_2
    print(solved_mul)

#division
def division():
    div_1 = int(input("First Number: ")) 
    div_2 = int(input("Second Number: "))

    solved_div = div_1 / div_2
    print(solved_div)   

#power of
def powerof():
    pow_1 = int(input("First Number: ")) 
    pow_2 = int(input("Second Number: "))

    solved_pow = pow_1 ** pow_2
    print(solved_pow)

def squareroot():
    sqr = int(input("Number: ")) 
    
    solved_sqr = (math.sqrt(sqr))
    print(solved_sqr)

#trigonometry
def trigonometry():
    print("1. sin")
    print("2. cos")
    print("3. tan")

    tri = int(input("Choose one: "))
    
    if tri == 1:
        sin = int(input("What Number: "))
        solved_sin = math.sin(sin)
        print(solved_sin)
    
    if tri == 2:
        cos = int(input("What Number: "))
        solved_cos = math.cos(cos)
        print(solved_cos)

    if tri == 3:
        tan = int(input("What Number: "))
        solved_tan = math.tan(tan)
        print(solved_tan)
        
#Fahrenheit to Celsius
def farencel():
    fah = int(input("Fahrenheit: "))
    
    solved_fah = (fah - 32) * 5/9
    print(solved_fah)

#Celsius to Fahrenheit
def celciheit():
    cel = int(input("Celsius: "))
    
    solved_cel = (cel * 9/5) + 32
    print(solved_cel)

dispatch()

again = input("Do you want to calculate more? (y/n)")

while again == "y":
    dispatch()