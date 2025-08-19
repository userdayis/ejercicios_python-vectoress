producto = 1
while True:
    entrada = input("Ingrese número o 'n' para salir: ")
    if entrada.lower() == 'n':
        break
    producto *= int(entrada)
print("Producto:", producto)
1