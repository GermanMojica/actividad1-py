edad=int(input("\nDigite su edad: "))
valor=float(input("Digite el valor de su compra: $"))

print("\n" + "="*40)
print("="*40)
if (edad <= 18) & (valor >= 100):
    descuento1= valor*(15/100)
    total = valor - descuento1
    print(f"Usted ha recibido un descuento del 15% ${descuento1}\nSu total es: ${total:,} ")
elif (edad <= 18) & (valor <= 100):
    descuento2= valor*(5/100)
    total = valor - descuento2
    print(f"Usted ha recibido un descuento del 5% ${descuento2}\nSu total es: ${total:,} ")
elif (edad >= 18) & (valor >= 200):
    descuento3= valor*(10/100)
    total = valor - descuento3
    print(f"Usted ha recibido un descuento del 10% ${descuento3}\nSu total es: ${total:,} ")
else:
    descuento4= valor*(3/100)
    total = valor - descuento4
    print(f"Usted ha recibido un descuento del 3% ${descuento4}\nSu total es: ${total:,} ")
print("-"*40)
print("="*40)
print("Gracias por utilizar el programa. ")