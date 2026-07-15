#Una tienda de tecnología necesita un sistema para registrar las ventas del día y generar un reporte de comisiones para 
#sus vendedores. 
#El sistema debe registrar un número de ventas que el usuario indique al inicio. Para cada venta se debe capturar: el 
#nombre del vendedor y el monto de la venta en pesos. 
#AUTOR:RAFAEL SULUB

numero_de_ventas = int(input("numero de ventas a registrar"))

vendedores = []
monto = []
compradores = []
porcentaje = []
comiciones = []

total_ventas = 0
total_comicion = 0

venta_mayor = 0
venta_menor = 0

for i in range(numero_de_ventas):
    print(f"\venta #{i+1}")
    
    nombre =input('nombre del venvedor')
    while True:
        try:
            monto = float(input('numero de venta: $'))

            if monto > 0:
                break
            else:
                print("error: el monto debe ser mayor o menor a 0")
        except ValueError:
            print("Erro: ingrese el valor numerico requerido. ")

            if monto < 500:
                porcentaje = 3
            elif monto <= 1999:
                porcentaje = 5
            elif monto <= 4999:
                porcentaje = 8
            else:
                porsentaje = 12

                comicion = monto * (porcentaje / 100)

                vendedores.aprent(nombre)
                monto.apent(monto)
                porcentaje.append(porcentaje)
                comiciones.append(comiciones)

                total_ventas += monto
                total_comicion += comicion

                if monto > venta_mayor:
                    venta_mayor
                    vendedor_mayor = nombre

                    print("\n" + "=" * 70)
                    print("reporte de ventas del dia")
                    print("+" * 70)
                    print(f"{'Vendedor':<20}{'Venta($)':<15}{'Comisión %':<15}{'Comisión($)':<15}")
                    print("=" * 70)

                    for i in range(numero_de_ventas):
                        print(f"{vendedores<20}{'montos'<15:.2f}{'porcentajes'<15}%{'comisiones'<15:.2f}")

                        print("=" * 70)
                        print(f"total de ventas al dia:  ${total_ventas:.2f}")
                        print(f"total de comicionde a pagar: 4{total_comicion:.2f}")
                        print(f"vendedodr con las venta mas alta: {vendedor_mayor}{venta_mayor}")
                        print("=" *70)