
sexo = input("Ingrese su sexo si es (F o M): ")
edad = int(input("Digite su Edad: "))


if (sexo == "m")or (sexo=="M"):
    if(edad >= 60):
        print("Se puede pensionar.")
    else:
        print("Es hombre pero no tiene la edad para pencionarse. ")
elif (sexo == "f") or (sexo=="F"):
    if(edad >= 54):
        print("Se puede pensionar. ")
    else:
        print("Es mujer pero no tiene la edad para pensionarse")
else:
    print("Error, digite bien la letra de su sexo.")

print("-"*40)
print("Gracias por utilizar el programa. ")