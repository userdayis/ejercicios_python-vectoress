sum_pares = 0
while True:
    n = int(input("Ingrese número (negativo para salir): "))
    if n < 0:
        break
    if n % 2 == 0:
        sum_pares += n
print("Suma de pares:", sum_pares)
