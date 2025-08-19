import csv

def llenar_datos():
    nombres = []
    promedios = []

    with open("estudiantes.csv", mode="w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(["Nombre", "Promedio"])  

        for i in range(5):
            nombre = input(f"Ingrese el nombre del estudiante {i+1}: ")
            nota_mat = float(input(f"Ingrese nota de matemáticas de {nombre}: "))
            nota_ing = float(input(f"Ingrese nota de inglés de {nombre}: "))

            promedio = (nota_mat + nota_ing) / 2

            nombres.append(nombre)
            promedios.append(promedio)

          
            escritor.writerow([nombre, promedio]) #aqui se guarda en el csv como nos enseño harold

    print("\nListado de estudiantes y promedios:")
    for i in range(5):
        print(f"{nombres[i]} - Promedio: {promedios[i]}")

if __name__ == "__main__":
    llenar_datos()
