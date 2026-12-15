# Sistema de gestión de presupuesto mensual estudiantil
CATEGORIAS = ["Alimentación", "Transporte", "Materiales", "Entretenimiento"]


def leer_numero(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Error: ingrese un número válido.")


def registrar_ingreso(datos):
    monto = leer_numero("Monto del ingreso: $")
    while monto <= 0:
        print("Error: el monto debe ser mayor a 0.")
        monto = leer_numero("Monto del ingreso: $")
    datos["saldo"] += monto
    datos["ingreso_total"] += monto
    print(f"Ingreso registrado. Saldo disponible: ${datos['saldo']:.2f}")


def evaluar_limites_gasto(datos, categoria):
    limite = datos["ingreso_total"] * datos["limite_pct"] / 100
    if datos["gastos"][categoria] >= limite:
        print(f"¡ALERTA: Ha superado el límite de gasto en la categoría "
              f"{categoria}! Reduzca sus egresos en esta área.")


def registrar_egreso(datos):
    if datos["saldo"] <= 0:
        print("No hay saldo disponible para registrar egresos.")
        return
    print("Categorías: 1) Alimentación 2) Transporte 3) Materiales 4) Entretenimiento")
    opcion = leer_numero("Categoría (1-4): ")
    while opcion not in (1, 2, 3, 4):
        print("Error: elija una categoría de 1 a 4.")
        opcion = leer_numero("Categoría (1-4): ")
    categoria = CATEGORIAS[int(opcion) - 1]

    monto = leer_numero("Monto del egreso: $")
    while monto <= 0 or monto > datos["saldo"]:
        print(f"Error: debe ser mayor a 0 y no superar el saldo "
              f"(${datos['saldo']:.2f}).")
        monto = leer_numero("Monto del egreso: $")

    datos["saldo"] -= monto
    datos["egreso_total"] += monto
    datos["gastos"][categoria] += monto
    datos["movimientos"].append((categoria, monto))
    print(f"Egreso registrado. Saldo disponible: ${datos['saldo']:.2f}")
    evaluar_limites_gasto(datos, categoria)


def generar_reporte_financiero(datos):
    print("\n========== REPORTE FINANCIERO ==========")
    if not datos["movimientos"]:
        print("Sin egresos registrados.")
    else:
        print("Lista de gastos:")
        for i, (categoria, monto) in enumerate(datos["movimientos"], 1):
            print(f"  {i}. {categoria}: ${monto:.2f}")
        print("Desglose por categoría:")
        for categoria in CATEGORIAS:
            gasto = datos["gastos"][categoria]
            porcentaje = gasto / datos["egreso_total"] * 100
            print(f"  {categoria}: ${gasto:.2f} ({porcentaje:.1f}% de los egresos)")
    print(f"Ingresos totales: ${datos['ingreso_total']:.2f}")
    print(f"Egresos totales: ${datos['egreso_total']:.2f}")
    print(f"Balance disponible: ${datos['saldo']:.2f}")
    ahorro = datos["ingreso_total"] - datos["egreso_total"]
    print(f"Capacidad de ahorro: ${ahorro:.2f}")


def main():
    datos = {
        "saldo": 0.0,
        "ingreso_total": 0.0,
        "egreso_total": 0.0,
        "limite_pct": 0.0,
        "gastos": {categoria: 0.0 for categoria in CATEGORIAS},
        "movimientos": [],
    }
    mensaje = "Límite máximo por categoría (% del ingreso, ej. 30): "
    datos["limite_pct"] = leer_numero(mensaje)
    while datos["limite_pct"] <= 0 or datos["limite_pct"] > 100:
        print("Error: ingrese un porcentaje mayor a 0 y hasta 100.")
        datos["limite_pct"] = leer_numero(mensaje)

    opcion = 0
    while opcion != 4:
        print("\n1) Registrar ingreso  2) Registrar egreso  3) Ver reporte  4) Salir")
        opcion = leer_numero("Elija una opción: ")
        if opcion == 1:
            registrar_ingreso(datos)
        elif opcion == 2:
            registrar_egreso(datos)
        elif opcion == 3:
            generar_reporte_financiero(datos)
        elif opcion == 4:
            print("Programa finalizado.")
        else:
            print("Opción no válida.")


main()
