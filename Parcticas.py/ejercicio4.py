#ciclo while - repte un bloque mientras una condicion sea true. y este se usa cuando no sabes de ante mano cuantas veces necesitas repetir - el numero de repeticiones depende de lo que ocurra duarante la ejecucion

#regla critica: algo dentro del while debe cambiar en cada iteracion para que la condicion evaluable sea false. sin eso, el ciclo nunca termina.

#ejercicio - while basico: contador y acumulador

N = int(input("suma del 1 hasta: "))
i = 1 #contador - empieza en 1
suma = 0 #acumulador - empieza en 0

while i <= N:
    suma = suma + i
    i = i + 1

print(f"suma de 1 a {N}: {(suma)}")

#verificacion matematica: N*(N+1)/2
formula = N * (N +1) //2
print(f"verificacion con formula: {formula}")

#reescribe el ejercicio usando for en lugar de while. cual version es mas natural para este problema explica por que con tus palabras.

#ejercicio - while para validar entrada: el patron de reintento

nota = float(input("calificacio(0-10)"))

while nota < 0 or nota > 10:
    print("calificacion invalida. debe ser entre 0 y 10.")
    nota = float (input("calificacion (0-10)"))

print(f"calificacion registrada: {nota:.1f}")
print()

#while ture + brack
while True:
    edad = int(input("tu edad (1-80:)"))
    if 1 <= edad <=80:
        breack
        print("edad invalida, intenta de nuevo.")

print(f"edad registrada: {edad}")

#crea un programa que pida al usuario adivinar un numero secreto (define tu el numero con una constante0). con while, sigue pidiendo hasta que lo adivine e imprime cuantos intentos necesito.

import random

# Constante del número secreto
NUMERO_SECRETO = random.randint(1, 100)

def obtener_numero_valido(mensaje):
    """
    Solicita al usuario un número válido.
    Retorna un entero si es válido, de lo contrario pide de nuevo.
    """
    while True:
        try:
            numero = int(input(mensaje))
            return numero
        except ValueError:
            print("❌ Error: Debes ingresar un número entero válido.")

def dar_pista(intento, secreto):
    """
    Proporciona una pista sobre si el número es mayor o menor.
    """
    if intento < secreto:
        print("📈 El número secreto es MÁS GRANDE")
    elif intento > secreto:
        print("📉 El número secreto es MÁS PEQUEÑO")

def juego_adivinar():
    """
    Ejecuta el juego principal de adivinar el número.
    """
    print("=" * 50)
    print("🎮 BIENVENIDO AL JUEGO DE ADIVINAR EL NÚMERO")
    print("=" * 50)
    print(f"Intenta adivinar un número entre 1 y 100\n")
    
    intentos = 0
    adivinado = False
    
    while not adivinado:
        # Solicitar número al usuario
        intento = obtener_numero_valido("¿Cuál es tu número? ")
        intentos += 1
        
        # Validar que esté en rango
        if intento < 1 or intento > 100:
            print("⚠️  Por favor, ingresa un número entre 1 y 100\n")
            intentos -= 1  # No contar como intento válido
            continue
        
        # Verificar si adivinó
        if intento == NUMERO_SECRETO:
            adivinado = True
            print(f"\n🎉 ¡¡FELICIDADES!! ¡¡ADIVINASTE EL NÚMERO!!")
            print(f"El número secreto era: {NUMERO_SECRETO}")
            print(f"✅ Necesitaste {intentos} intento(s)\n")
        else:
            # Dar pista
            dar_pista(intento, NUMERO_SECRETO)
            print(f"Intento #{intentos}\n")

def main():
    """
    Función principal que controla el flujo del programa.
    """
    while True:
        juego_adivinar()
        
        # Preguntar si desea jugar de nuevo
        respuesta = input("¿Deseas jugar de nuevo? (s/n): ").lower().strip()
        if respuesta != 's':
            print("\n👋 ¡Gracias por jugar! Hasta pronto.\n")
            break

if __name__ == "__main__":
    main()


