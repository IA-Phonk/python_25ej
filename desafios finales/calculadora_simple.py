num1= float(input("ingrese un numero: "))
num2= float(input("ingrese un numero: "))
op= input("operacion(+,-,*,/): ")
if op == "+":
    print(num1 + num2)
elif op == "-":
    print(num1 - num2) 
elif op == "*":
    print(num1 * num2)
elif op == "/":
    if num2 != 0:
        print(num1 / num2) 
    else:
        print("no se puede dividir por cero")
else:
    print("operacion invalida")                      
