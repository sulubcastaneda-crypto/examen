# python usa la sangrica (espacios al incio de la linea) para deliminitar bloques de codigo.{} python usa 4 espacios por nivel. es la diferencia visual mas importante entre python y otros lenguajes.

    #if condicion:
    #   instruction1
    #else:
    #   instruccion2

    #toda estructura de control termina su primera linea con don puntos ":". los dos puntos le dicen a python:el bloque de esta estructura comienza en la siguiente linea. si se omiten, python genera syntaxerror: expected ':' 

    #=  /asignar un valor
    #== /comparar dos valores igual que
    #!= /diferente
    #> /mayor que\ >= mayor o igual
    #< /menor que
    #and ambas condiciones true / or al menos una es true / not negacion logica

 #IF ejecuta un bloque unicamente si la condicion es true. si la condicion es false, el bloque se salta por completo y el programa continua. solo tiene una rama posible

#SI condicion entonces
#   instruccion
#fin SI
    #SI FALSE -> SE OMITE EL BLOQUE

#como condicion simple
nota = 8.5

if nota >=6.0:
    print("el alumno aprobo")

    print("fin del programa")

#condicionales doble -IF/ELSE
#El else garantiza que siempre se ejecuta algo. sin importar si la condicion es true o false, el programa toma uno de los dos caminos. nunca quedan casos sin respuesta.

#ejercicio 2

CALIFICACION_MINIMA = 7.0

nota = float (input("ingresa tu calificacion"))

if nota >= CALIFICACION_MINIMA:
    print(f"APROBADO CON {nota:.1F}")
else:
    print(f"REPROBADO CON {nota:.1F}")
    faltaron = CALIFICACION_MINIMA - nota
    print(f"Te faltaron {faltaron:.1f} puntos para aprobar")



#condiciones compuestas: and / or en accion

edad = int(input("tu edad:"))
tiene_ine = input("Tienes INE (si/no):")

if edad >= 18 and tiene_ine == "si":
    print("puede votar")
else:
    print("no pudes votar aun")

#validacion de rango con 'and' y 'or' 

calificacion = float(input("calificacion (0-10)"))

if calificacion <0 or calificacion >10:
    print("calificacion fuera de rango")
else:
    print(f"calificacion registrada: {calificacion:.1f}")
    
    #Tu turno: Crea una condición que verifique si un año es bisiesto. Un año es bisiesto si es divisible entre 4, Y si es divisible entre 100, también debe ser divisible entre 400. Pista: usa el operador % (módulo).

    def es_bisiesto(año):

        if (año % 4 == 0 and año % 100 != 0) or (año % 400 == 0):

            return True
        else:
            return False
        
        for año in [2020, 2021, 1900,2000]:
            if es_bisiesto(año):
                print(f"{año} es bisiesto")
            else:
                print(f"{año} no es bisiesto")


    