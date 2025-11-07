f = True
n = 1
sueldo_menor = 0
sueldo_mayor = 0
total = 0
while (f == True):
    print("-----------------")
    print("BIENVENIDO.")
    print("1. Digitar empleado.")
    print("2. Mostrar total gastado en sueldo.")
    print("3. Salir.")
    op = int(input("DIGITA UNA OPCIÓN: "))
    print("-----------------")
    print(" ")
    if (op==1):
        sueldo = int(input(f"Digite el sueldo de el empleado #{n}: "))
        n = n+1
        total = total + sueldo
        if(sueldo>=100 and sueldo<=300):
            sueldo_menor = sueldo_menor + 1
        else:
            sueldo_mayor = sueldo_mayor + 1
    elif (op==2):
        print(" ")
        print("-----------------")
        print(f"Los sueldos mayores de $300 son: {sueldo_mayor}")
        print(f"Los sueldos entre 100 y 300 son: {sueldo_menor}")
        print(f"El total gastado en la empresa es de ${total}")
    elif (op==3):
        print("FIN DEL PROGRAMA.")
        f = False
    else:
        print("OPCIÓN NO VALIDA.")