vect9 = [int(input(f"Ingrese número {i+1}: ")) for i in range(30)]
prom = sum(vect9) / len(vect9)
menor = min(vect9)
mayor = max(vect9)
multiplos2 = [n for n in vect9 if n % 2 == 0]

print(f"Promedio: {prom}")
print(f"Menor: {menor}, Mayor: {mayor}")
print("Múltiplos de 2:", multiplos2)
