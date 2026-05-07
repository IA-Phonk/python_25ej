num_secret= 7
intento= int(input("adivina el numero (1-10): "))
if intento == num_secret:
    print("¡CORRECTO!")
else:
    print("Incorecto. El numero era: ",num_secret)    