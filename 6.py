cont = 0
total = 0
while (cont<10):
    numero = int(input(f"Digite el #{cont + 1}: "))
    cont = cont + 1
    if(cont>5):
        total += numero
print("La suma de los ultimos 5 numeros es de: ", total)