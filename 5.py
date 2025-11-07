cuantos = int(input("Cuantos puntos desea ingresar: "))
cua_uno = 0
cua_dos = 0
cua_tres = 0
cua_cuatro = 0
cont = 1
n=1
while (cont<=cuantos):
    x = int(input(f"Ingrese la coordenada #{n} X: "))
    y = int(input(f"Ingrese la coordenada #{n} Y:: "))
    print(" ")
    n = n+1
    cont = cont + 1
    if(x>0 and y>0):
        cua_uno = cua_uno + 1
    elif(x<0 and y>0):
        cua_dos = cua_dos + 1
    elif(x<0 and y<0):
        cua_tres = cua_tres + 1
    else:
        cua_cuatro = cua_cuatro + 1
print("El cuadrante #1 obtuvo un total de puntos de: " ,cua_uno)
print("El cuadrante #2 obtuvo un total de puntos de: " ,cua_dos)
print("El cuadrante #3 obtuvo un total de puntos de: " ,cua_tres)
print("El cuadrante #14 obtuvo un total de puntos de: " ,cua_cuatro)