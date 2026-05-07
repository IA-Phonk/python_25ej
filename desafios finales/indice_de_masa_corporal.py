peso= float(input("peso (kg): "))
altura= float(input("altura (m): "))
imc= peso/(altura ** 2)
if imc<18.5:
    print("peso bajo")
elif imc < 25:
    print("normal")
elif imc <30:
    print("sobrepeso")
else:
    print("obesidad")            