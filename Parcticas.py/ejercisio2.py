#condiciones multiple y anidada

#elif (else if) - agrega ramas intermedias

#clasificador de calificaciones

nota = float(input("calificacion (0-10): "))

if nota < 0 or nota >10:
    print("calificacion invalida")
elif nota >=9.0:
    letra = "A - excelente"
elif nota >=8.0:
    letra = "B - bien"
elif nota >=7.0:
    letra = "c - Suficiente"
elif nota >=6.0:
    letra = "D - Aprobado minimo"
else:
    letra ="F - Reprobado"

    if 0 <= nota <=10:
        print(f"Nota: {nota:.1f} -> {letra}")
        
        #Tu turno: Agrega  un mensaje que diga cuántos puntos le faltan para subir de letra. Por ejemplo, si obtuvo 7.2 (letra C), necesita 0.8 puntos para llegar a la B.
def obtener_letra(nota):
    if nota >= 9.0:
        return "A"
    elif nota >= 8.0:
        return "B"
    elif nota >= 7.0:
        return "C"
    elif nota >= 6.0:
        return "D"
    else:
        return 'F'
    
    def puntos_para_subir(notas):

        umbrales = {"A": 9.0, "B": 8.0, "C": 7.0, "D": 6.0, "F": 0.0}

        letra_actual = obtener_letra(nota)
        
        if letra_actual == "A":
            return 0, "Ya alcanzaste la maxima letra (A)"
        
        letras = ["F", "D", "C", "B", "A"]
        indice = letras.index(letra_actual)
        siguiente_letra = letras[indice + 1]
        puntos_faltantes = round(umbrales[siguiente_letra] - nota, 2)

        mensaje = f"con tu calificacion de {nota} (letra {letra_actual}), te faltan {puntos_faltantes} puntos para llegar a la letra {siguiente_letra}."
        return puntos_faltantes, mensaje
    
#ejercicio
#condicional anidada: sistema de acceso 
#usuario correcto y contrasena correcta. si el usuario falla, ni siquiera revisa
#la contrasena.

#ejercicio 5: if anidado — sistema de acceso ————————
USUARIO_CORRECTO      = "admin"
CONTRASENA_CORRECTA   = "1234"

usuario = input("Usuario: ")
contrasena = input("Contraseña: ")

if usuario == USUARIO_CORRECTO:
    # Solo llegamos aquí si el usuario es correcto
    if contrasena == CONTRASENA_CORRECTA:
        print("Acceso concedido. Bienvenido.")
    else:
        print("Usuario correcto pero contraseña incorrecta.")
else:
    print("Usuario no reconocido.")

    #Tu turno: Reescribe el Ejercicio  usando una sola condición con and en lugar del if anidado. Luego compara las dos versiones: ¿cuál da mensajes de error más específicos y por qué?

    USUARIO_CORRECTO    = "sulub"
    CONTRASENA_CORRECTA = "200718"

    usuario = input("Usuario: ")
    contrasena = input("Contrasena: ")

    if usuario == USUARIO_CORRECTO and contrasena == CONTRASENA_CORRECTA:
        print("acceso contenido. Bienvenido.")
    else:
        print("Usuario o contrasena incorrectos.")
