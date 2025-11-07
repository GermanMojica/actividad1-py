
edad=int(input("Digite su edad: "))

if (edad >= 0) & (edad <= 14):
    print("Niño.")
elif (edad >= 15)&(edad <= 18):
     print("Adolecente.")
elif (edad >= 19)&(edad <= 26):
    print("Joven.")
elif (edad >= 27)&(edad <= 50):
    print("Maduro.")
elif (edad >= 51):
    print("Viejo.")
else:
    print("Error, edad no valida")
print("Gracias por utilizar el programa. ")