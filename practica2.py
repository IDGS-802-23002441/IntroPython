import os

def suma(a,b):
    return a+b

def resta(a,b):
    return a - b

def multiplicacion(a,b):
    return a * b

def division(a,b):
    return a / b

def main():
    print("que quieres hacer?? \n 1-suma \n 2-resta \n 3-multiplicacion \n 4-division \n 5-salir")
    a = input("Ingresa tu opcion: ")
    if(a == "1"):
        num1 = int(input("ingresa el num1: "))
        num2= int(input("ingresa el num2: "))
        resultado = suma(num1,num2)
        print(resultado)
        main()
    elif(a == "2"):
        num1 = int(input("ingresa el num1: "))
        num2= int(input("ingresa el num2: "))
        resultado = resta(num1,num2)
        print(resultado)
        main()
    elif(a == "3"):
        num1 = int(input("ingresa el num1: "))
        num2= int(input("ingresa el num2: "))
        resultado = multiplicacion(num1,num2)
        print(resultado)
        main()
    elif(a == "4"):
        num1 = int(input("ingresa el num1: "))
        num2= int(input("ingresa el num2: "))
        resultado = division(num1,num2)
        print(resultado)
        main()
    elif(a == "5"):
        os.system("exit")
    else:
        print("parametro fuera de rango")
        main()
if __name__ == "__main__":
    main()