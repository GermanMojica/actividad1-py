print("Promedo de 0-100")
promedio = int(input("Digite el promedio: "))
inasistencias=int(input("Digite las inasistencias: "))

if(promedio >= 90):
    print("="*40)
    print("-"*40)
    print("="*40)
    print("Promedio Excelente")
    if(inasistencias>3):
        print("Inasistencia deficiente")
    elif(inasistencias>=1)&(inasistencias<=3):
        print("Inasistencia a mejorar")
elif (promedio >= 80)&(promedio <= 89):
    print("="*40)
    print("-"*40)
    print("="*40)
    print("Promedio Bueno")
    if(inasistencias>3):
        print("Inasistencia deficiente")
    elif(inasistencias>=1)&(inasistencias<=3):
        print("Inasistencia a mejorar")
elif (promedio >= 79)&(promedio <= 70):
    print("="*40)
    print("-"*40)
    print("="*40)
    print("Promedio regular")
    if(inasistencias>3):
        print("Inasistencia deficiente")
    elif(inasistencias>=1)&(inasistencias<=3):
        print("Inasistencia a mejorar")
elif (promedio < 70):
    print("="*40)
    print("-"*40)
    print("="*40)
    print("Promedio regular")
    if(inasistencias>3):
        print("Inasistencia deficiente")
    elif(inasistencias>=1)&(inasistencias<=3):
        print("Inasistencia a mejorar")
print("="*40)
print("-"*40)
print("="*40)
print("Gracias por utilizar el programa. ")