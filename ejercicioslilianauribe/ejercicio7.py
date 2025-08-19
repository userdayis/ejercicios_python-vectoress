vector7 = [i*20 for i in range(1,11)]
print(vector7)

print("1. Promediar")
print("2. Mostrar suma")
print("3. Mostrar cada posición dividido por 2")
opcion = int(input("Elija una opción: "))

if opcion == 1:
    print(sum(vector7)/len(vector7))
elif opcion == 2:
    print(sum(vector7))
elif opcion == 3:
    print([i/2 for i in vector7])
