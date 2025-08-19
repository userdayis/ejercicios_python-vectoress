import csv

def buscar_promedio(nombre_buscar):
    try:
        with open("estudiantes.csv", mode="r", encoding="utf-8") as archivo:
            lector = csv.reader(archivo)
            next(lector)   

            for fila in lector:
                nombre, promedio = fila
                if nombre.lower() == nombre_buscar.lower():
                    return promedio
    except FileNotFoundError:
        print("No se encontró el archivo estudiantes.csv. Ejecute primero el ejercicio 5.")
    return None

if __name__ == "__main__":
    nombre = input("Ingrese el nombre del estudiante: ")
    promedio = buscar_promedio(nombre)
    if promedio:
        print(f"El promedio de {nombre} es: {promedio}")
    else:
        print("Estudiante no encontrado.")

