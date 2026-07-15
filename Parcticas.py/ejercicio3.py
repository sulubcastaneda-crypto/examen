#ciclo for //repite un bloque para cada elemento de una secuencia se usa cuando sabes de antemano cuantas veces repetir o cuando requieres recorres los elementos de una lista, rango o cadena.

#ejercicio: variantes de range()
#range(fin) - empieza en 0, termina antes del fin
print("range(5)")
for i in range(5):
    print(i, end=" ") #0 1 2 3 4
    print()

#range(inicio, fin) - desde incio hasta fin
print("range(1,6):")
for i in range(1, 6):
    print(i, end=" ")#12345
    print()

    #range(inicio, fin, paso) - paso personalizado
    print("pares del 0 al 10:")
    for i in range(0, 11, 2):
        print(i, end=" ")
        print()

#cuenta regresida con paso negaticvo
print("cuenta regresiva:")
for i in range(5, 0, -1):
    print(i, end=" ")
    print("despegue")

#escribe un for que imprima solo los multiplos de 3 entre 3 y 30 usando range() con los argumanetos correctos. no uses if dentro del for para filtrar - usa el paso range().

print("rango de 3 al 30")
for i in range(3, 31, 3):
    print(i, end=" ")
print()

#ejercicio - for recorriendo una lista: promedio y conteo 
#el for no solo funciona con numeros. recorre cualquier y acumular resultados.

calificaciones = [8.5, 9.0, 6.5, 10.0, 7.5, 5.0, 8.0]

print ("calificaciones del grupo:")
for calificacion in calificaciones:
    print(f"{calificacion:.1f}")

    total = 0
    aprobados = 0
    max_calificacion = calificaciones[0]
    min_calificacion = calificaciones[0]

    for calificacion in calificaciones:
        total = total + calificacion
        if calificacion >= 6.0:
            aprbados = aprobados + 1

            promedio = total / len(calificaciones)
            reprobados = len(calificaciones) - aprobados

            print(f"\npromedio del grupo: {promedio:.2f}")
            print(f"aprobados: {aprobados}")
            print(f"reprobados: {reprobados}")
            print(f"calificacion mas alta: {max_calificacion}")
            print(f"calificacion mas baja: {min_calificacion}")
#encuanetra e imprime la calificacion mas alta y la mas baja. nesesitas dos variables guarden el maximo y el minimo mientras recorres la lista.
max_calificacion = calificaciones[0]
min_calificacion = calificaciones[0]

if calificacion > max_calificacion:
    max_calificacion = calificacion
if calificacion < min_calificacion:
    min_calificacion = calificacion

#for con enumerate(): indice y el valor juntos.
#enumerate() te da la posicion y el valor en cada itercaion. muy util para reportes numerados.

alumnos = ["iran", "povedano", "gissel", "susana", "zeus", "carlos", "sulub"]
notas = [9.0, 7.5, 8.0, 9.5, 6.0, 10.0, 9.8]

#encabezado de tablas
print(f"{'no.':<5}{'alumno':<12}{'nota':>6}{'estado':<10}")
print("-"*37)

for i, alumno in enumerate(alumnos):
    nota = notas[i]
    estado = "aprobado" if nota >= 7.0 else 'reprobado'
    print(f"{i+1:<5}{alumno:<12}{nota:>6.1f}{estado:<10}")
