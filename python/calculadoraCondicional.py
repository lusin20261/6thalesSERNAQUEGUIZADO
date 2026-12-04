print("<3 MI CALCULADORA <3")

while True:
    print("")
    print("¿Que operación quiere realizar?")
    print("1 .sumar")
    print("2 .restar")
    print("3 .multiplicar")
    print("4 .divición")
    print("5 .potencia")
    print("6 .radiación")
    print("7 .sair")
    print("--------------------------------")

    opcion = input("Elige una opción")

    if opcion == "1":
        num1 = input("Ingresa el primer numero")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero")
        num2 = int(num2)
        print("El resultado de la suma es: ", num1 + num2)

    elif opcion == "2":
         num1 = input("Ingresa el primer numero")
         num1 = int(num1)
         num2 = input("Ingresa el segundo numero")
         num2 = int(num2)
         print("El resultadeo de la resta es:",num1 - num2)
