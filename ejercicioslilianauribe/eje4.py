voc = ["a", "e", "i", "o", "u"]
abecedario = list("abcdefghijklmnopqrstuvwxyz")

print("Posiciones del abecedario:")
for i, letra in enumerate(abecedario):
    print(i, letra)


tamano = int(input("¿Cuántas letras tendrá la palabra? (3, 5 o 6): "))

posiciones = []
for i in range(tamano):
    pos = int(input(f"Ingrese la posición de la letra {i+1}: "))
    posiciones.append(pos)


palabra = ""
for pos in posiciones:
    palabra += abecedario[pos]

print("Palabra formada:", palabra)
