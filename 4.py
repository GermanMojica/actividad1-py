f = True
while (f==True):
    print(" ")
    print("BIENVENIDO.")
    print("1. Digitar lados de un triangulo")
    print("2. Mostrar que tipo de triangulo es")
    print("3. Salir")
    op = int(input("DIGITE UNA OPCIÓN: "))
    print(" ")
    if(op==1):
        print(" ")
        lado_1 = int(input("Digite el lado #1: "))
        lado_2 = int(input("Digite el lado #2: "))
        lado_3 = int(input("Digite el lado #3: "))
        print(" ")
    elif (op==2):
        if(lado_1==lado_2 and lado_2==lado_3):
            print("El triangulo es EQUILATERO.")
        elif(lado_1==lado_2 or lado_2==lado_3 or lado_3==lado_1):
            print("El triangulo es ISÓSCELES.")
        else:
            print("El triangulo es ESCALENO.")
    elif(op==3):
        print(" ")
        print("FIN DEL PROGRAMA.")
        f = False
    else:
        print(" ")
        print("OPCIÓN NO VALIDA.")