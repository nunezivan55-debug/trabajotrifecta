# --- LA TRIFECTA ---

while True:

    numero = input("Ingresá un número entero (0 para salir): ")

    if not numero.lstrip('-').isdigit():
        print("Error: Debes ingresar un número entero válido.")
        break  

    numero = int(numero)

    if numero == 0:
        print("Programa finalizado. ")
        break

    texto = input("Ingresá una palabra o frase: ")

    cantidad = len(texto)
    print(f"La frase tiene {cantidad} caracteres.")

    factorial = 1
    for i in range(1, cantidad + 1):
        factorial *= i 

    print(f"El factorial de {cantidad} es: {factorial}")

    if factorial % 2 == 0:
        print("El resultado es PAR.")
    else:
        print("El resultado es IMPAR.")

    print("-" * 40)
