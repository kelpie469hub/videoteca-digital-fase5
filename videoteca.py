# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Problema 4: Videoteca digital
# Estudiante: Monica Tatiana Saenz Santamaria

# Matriz con los títulos de la videoteca
videoteca = [
    ["Interstellar", 2014, 9.0, "Ciencia ficción"],
    ["Barbie", 2023, 7.0, "Comedia"],
    ["Oppenheimer", 2023, 9.0, "Drama"],
    ["Dune: Parte dos", 2024, 9.0, "Ciencia ficción"],
    ["El gato con botas 2", 2022, 8.5, "Animación"],
    ["Joker", 2019, 8.5, "Drama"],
    ["Intensamente 2", 2024, 8.0, "Animación"]
]


# Función para contar los títulos que cumplen los criterios
def contar_titulos(matriz, calificacion_minima, anio_minimo):
    contador = 0

    for titulo in matriz:
        anio = titulo[1]
        calificacion = titulo[2]

        if calificacion >= calificacion_minima and anio >= anio_minimo:
            contador += 1

    return contador


# Programa principal
print("====================================")
print("         VIDEOTECA DIGITAL")
print("====================================")

# Entrada de datos
calificacion_minima = float(input("Ingrese la calificación mínima: "))
anio_minimo = int(input("Ingrese el año mínimo: "))

# Llamado a la función
total = contar_titulos(videoteca, calificacion_minima, anio_minimo)

# Salida de resultados
print("------------------------------------")
print("Total de títulos que cumplen los criterios:", total)
print("------------------------------------")
print("Gracias por utilizar la videoteca digital.")
