cont = 1
not_mayor= 0
not_menor = 0
n = 1
while (cont<=10):
    cont = cont + 1
    nota = int(input(f"Digite la nota #{n} del estudiante (1/10) : "))
    n = n + 1
    if (nota>=6):
        not_mayor = not_mayor + 1
    else:
        not_menor = not_menor + 1
print(f"Los que obtuvieron notas mayores o iguales a seis fueron: {not_mayor}")
print(f"Los que obtuvieron notas menores a seis fueron: {not_menor}")