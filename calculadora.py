#calculadora basica
#pedir al usuario los dos numeros y la operacion
while True:
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicacion")
    print("4. Division")
    print("5. Salir")
    operacion = input("Ingrese la operacion: ")
    if operacion == "5":
        break
    num1 = float(input("Ingrese el primer numero: "))
    num2 = float(input("Ingrese el segundo numero: "))
    if operacion == "1":
        resultado = num1 + num2
        print(f"El resultado de la suma es: {resultado}")
    if operacion == "2":
        resultado = num1 - num2
        print(f"El resultado de la resta es: {resultado}")
    if operacion == "3":
        resultado = num1 * num2
        print(f"El resultado de la multiplicacion es: {resultado}")
    if operacion == "4":
        try:
            resultado = num1 / num2
            print(f"El resultado de la division es: {resultado}")
        except ZeroDivisionError:
            print("Error: Division por cero")
            continue
print("Gracias por usar la calculadora")
exit(0)

    
