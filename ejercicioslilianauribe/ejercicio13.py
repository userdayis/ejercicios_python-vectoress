vector13 = [int(input(f"Ingrese número {i+1}: ")) for i in range(30)]
suma_pares = sum([n for n in vector13 if n % 2 == 0])
producto_mult5 = 1
for n in vector13:
    if n % 5 == 0:
        producto_mult5 *= n
print("Suma pares:", suma_pares)
print("Producto múltiplos de 5:", producto_mult5)
