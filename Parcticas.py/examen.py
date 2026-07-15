#El sistema debe calcular cuánto debe pagar. El costo del préstamo se calcula de la siguiente manera: el primer día cuesta $50 pesos. Cada día adicional cuesta el doble del día anterior. Es decir, el día 1 cuesta $50, el día 2 cuesta $100, el día 3 cuesta $200, el día 4 cuesta $400, y así sucesivamente. El costo total es la suma de todos los días.
#sitema de prestamos
#Autor:Sulub

def calcular_costo(dias):
    """Calcula el costo total usando la fórmula geométrica."""
    return 50 * (2**dias - 1)

def mostrar_detalle(prestamo, numero):
    """Muestra el desglose día por día de un préstamo."""
    print(f"\n Registro del préstamo #{numero}")
    print("-" * 40)
    costo_dia = 50
    acumulado = 0
    for dia in range(1, prestamo["dias"] + 1):
        print(f"Día {dia}: ${costo_dia} pesos")
        acumulado += costo_dia
        costo_dia *= 2
    print("-" * 40)
    print(f"Total: ${prestamo['costo_total']} pesos\n")

def registrar_prestamo(prestamos, dias):
    """Registra un nuevo préstamo en la lista."""
    prestamo = {
        "dias": dias,
        "costo_total": calcular_costo(dias)
    }
    prestamos.append(prestamo)
    print("\n Préstamo registrado con éxito.")

def mostrar_historial(prestamos):
    """muestra todos los prestamos registrados."""
    if not prestamos:
        print("/n no hay prestamos registrados ")
        return
    print("/n historial de prestamos:")
    for i, prestamo in enumerate (prestamos, start=1):
        print(f"prestamo {i}: {prestamo['dias']} dias, total {prestamo['costo_total']}")

        def detalle_prestamo(prestamos, numero):
            """muestra el detalle de un prestamo especifico."""
            if 1 <= numero <= len(prestamos):
                mostrar_detalle(prestamos[numero - 1], numero)
            else:
                print("/n no se encontro el prestamo solicitado")

def main():
    prestamos = []
    while true:
        print("/n===menu de registro===")
        print("1 registrar nuevo prestamo")
        print("2 ver historial del prestamo")
        print("3 ver detalle de un prestamo")
        print("4 salir")

        opcion = input("seleccione una opcion: ")

        if opcion == "1":
           try:
                dias = int(input("Ingrese el número de días del préstamo: "))
                if dias > 0:
                    registrar_prestamo(prestamos, dias)
                else:
                    print(" El número de días debe ser mayor que 0.")
            except ValueError:
                print(" Entrada inválida. Debe ser un número entero.")
        
        elif opcion == "2":
            mostrar_historial(prestamos)

        elif opcion == "3":
           try:
               numero = int(input("ingrese el numero del prestamo: "))
               detalle_prestamo(prestamos, numero)
            except ValueError:
                print("Entrada inválida. Debe ser un número entero.")
        
        elif opcion == "4":
            print("\n Saliendo del sistema. ¡Hasta luego!")
            break
        else:
            print("opcion invalida intente nuevamente")

            if __name__ == "__main__":
                main()
                