# --------------------------------------------
# Sistema de Registro de Calificaciones
# Autor: Rafael
# Materia: Programación Estructurada - Unidad II
# --------------------------------------------

# Constantes
MINIMO_APROBADO = 6.0
TOTAL_ESTUDIANTES = 15

# Listas para almacenar datos
nombres = []
calificaciones = []

# Captura de datos
for i in range(TOTAL_ESTUDIANTES):
    nombre = input(f"Ingrese el nombre del estudiante {i+1}: ")
    while True:
        try:
            nota = float(input(f"Ingrese la calificación de {nombre} (0.0 - 10.0): "))
            if 0.0 <= nota <= 10.0:
                break
            else:
                print("Error: la calificación debe estar entre 0.0 y 10.0.")
        except ValueError:
            print("Error: ingrese un número válido.")
    nombres.append(nombre)
    calificaciones.append(nota)

# Cálculos
suma = sum(calificaciones)
promedio = suma / TOTAL_ESTUDIANTES

aprobados = 0
reprobados = 0
for nota in calificaciones:
    if nota >= MINIMO_APROBADO:
        aprobados += 1
    else:
        reprobados += 1

# Encontrar mejor y peor calificación (sin max/min)
mejor_nota = calificaciones[0]
peor_nota = calificaciones[0]
mejor_nombre = nombres[0]
peor_nombre = nombres[0]

for i in range(1, TOTAL_ESTUDIANTES):
    if calificaciones[i] > mejor_nota:
        mejor_nota = calificaciones[i]
        mejor_nombre = nombres[i]
    if calificaciones[i] < peor_nota:
        peor_nota = calificaciones[i]
        peor_nombre = nombres[i]

# Porcentaje de aprobación
porcentaje_aprobados = (aprobados / TOTAL_ESTUDIANTES) * 100

# Función para convertir nota a letra
def letra(nota):
    if nota >= 9.0:
        return "A"
    elif nota >= 8.0:
        return "B"
    elif nota >= 7.0:
        return "C"
    elif nota >= 6.0:
        return "D"
    else:
        return "F"

# Reporte final
print("\n=== Reporte Final ===")
print(f"{'Alumno':<15}{'Nota':<10}{'Estado':<12}{'Letra':<6}")
print("-"*45)

for i in range(TOTAL_ESTUDIANTES):
    estado = "Aprobado" if calificaciones[i] >= MINIMO_APROBADO else "Reprobado"
    print(f"{nombres[i]:<15}{calificaciones[i]:<10.2f}{estado:<12}{letra(calificaciones[i]):<6}")

print("-"*45)
print(f"Promedio del grupo: {promedio:.2f}")
print(f"Aprobados: {aprobados} | Reprobados: {reprobados}")
print(f"Mejor calificación: {mejor_nombre} con {mejor_nota:.1f}")
print(f"Peor calificación: {peor_nombre} con {peor_nota:.1f}")
print(f"Porcentaje de aprobación: {porcentaje_aprobados:.1f}%")
