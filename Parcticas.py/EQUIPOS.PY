# --------------------------------------------
# Sistema de Registro y Seguimiento de Asistencias
# Grupo Deportivo
# Autor: Rafael Sulub y Shergio
# Fecha: Julio 2026
# --------------------------------------------
MAX_MIEMBROS = 20
ASISTENCIA_MINIMA = 0
ASISTENCIA_MAXIMA = 50


miembros = {}

def registrar_miembro(nombre, edad, deporte):
    """Registra un nuevo miembro en el diccionario."""
    if len(miembros) >= MAX_MIEMBROS:
        print("Error: Se ha alcanzado el límite máximo de miembros.")  
        return
    
    nombre_formateado = nombre.strip().title()

    if nombre_formateado in miembros:
        print(f" El miembro '{nombre_formateado}' ya está registrado.")
    else:
        miembros[nombre_formateado] = {
            "edad": edad,
            "deporte": deporte.strip().capitalize(),
            "asistencias": 0
        }
        print(f" ¡Miembro '{nombre_formateado}' registrado con éxito!")

def registrar_asistencia(nombre):
    """Suma una asistencia al historial de un miembro existente."""
    nombre_formateado = nombre.strip().title()
    
    if nombre_formateado in miembros:
        if miembros[nombre_formateado]["asistencias"] < ASISTENCIA_MAXIMA:
            miembros[nombre_formateado]["asistencias"] += 1
            asistencias_actuales = miembros[nombre_formateado]["asistencias"]
            print(f" Asistencia registrada. {nombre_formateado} ahora tiene {asistencias_actuales} asistencia(s).")
        else:
            print(f"{nombre_formateado} ha alcanzado el máximo de asistencias permitidas ({ASISTENCIA_MAXIMA}).")
    else:
        print("Error: El miembro no existe en el sistema.")

def mostrar_miembros():
    """Imprime en pantalla todos los miembros registrados."""
    if not miembros:
        print("ℹ No hay miembros registrados actualmente.")
        return
    
    print("\n" + "="*40)
    print("   LISTA DE MIEMBROS REGISTRADOS   ")
    print("="*40)
    for nombre, datos in miembros.items():
        print(f" {nombre} | Edad: {datos['edad']} | Deporte: {datos['deporte']} | Asistencias: {datos['asistencias']}")
    print("="*40 + "\n")

def menu_principal():
    """Controla la ejecución interactiva del programa."""
    while True:
        print("\n--- MENÚ PRINCIPAL ---")
        print("1. Registrar nuevo miembro")
        print("2. Registrar asistencia")
        print("3. Mostrar todos los miembros")
        print("4. Salir")
        
        opcion = input("Selecciona una opción (1-4): ")
        
        if opcion == '1':
            nombre = input("Ingresa el nombre del miembro: ")
            try:
                edad = int(input("Ingresa la edad: "))
                deporte = input("Ingresa el deporte: ")
                registrar_miembro(nombre, edad, deporte)
            except ValueError:
                print("Error: La edad debe ser un número entero.")
                
        elif opcion == '2':
            nombre = input("Ingresa el nombre del miembro para su asistencia: ")
            registrar_asistencia(nombre)
            
        elif opcion == '3':
            mostrar_miembros()
            
        elif opcion == '4':
            print("Saliendo del sistema... ¡Hasta luego ;) !")
            break
        else:
            print("Opción no válida. Por favor, intenta de nuevo.")

if __name__ == "__main__":
    menu_principal()