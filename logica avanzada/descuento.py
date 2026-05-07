precio= float(input("ingrese precio: "))
if precio > 100 :
    descuento= precio*0.10
    total= precio - descuento
    print("precio con descuento es: ", total)
else:
    print("precio normal es: ", precio)    