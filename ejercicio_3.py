
temp=int(input("Digite La temperatura: "))

if (temp >= -10) & (temp <= 10):
    print("Muy Frio.")
elif (temp >= 11)&(temp <= 15):
     print("Frio.")
elif (temp >= 16)&(temp <= 25):
    print("Normal.")
elif (temp >= 26)&(temp <= 30):
    print("Calor.")
elif (temp >= 31) & (temp <= 45):
    print("Mucho Calor.")
elif (temp >= 46):
    print("Un horno.")
else:
    print("Error, temperatura no valida")
print("Gracias por utilizar el programa. ")