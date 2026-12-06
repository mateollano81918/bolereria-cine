# PROYECTO FINAL 2 - BOLETERÍA DE CINE
# Entrega: 10/12/2026
# Estudiante: Mateo llano salazar
#
# Registro de versiones (fecha y hora):
# - Versión 1 (06/12/2026 02:10 a. m.): Estructura inicial, funciones del cine y menú principal.
# - Versión 2 (06/12/2026 02:23 a. m.): Registro de compras, descuento del 15% y consultas por cliente.
# - Versión 3 (06/12/2026 02:43 a. m.): Modificar nombre, cancelar compra y resumen por función.

# Datos iniciales de las tres funciones del cine (12 puestos cada una: del 1 al 12)
funciones = {
    "1": {"nombre": "Aventura", "precio": 16000, "ocupados": []},
    "2": {"nombre": "Comedia", "precio": 14000, "ocupados": []},
    "3": {"nombre": "Misterio", "precio": 18000, "ocupados": []},
}

# Lista donde se guardan todas las compras registradas
compras = []
siguiente_numero_compra = 1


def obtener_puestos_libres(codigo_funcion):
    """Devuelve una lista con los números de puestos disponibles (1 al 12)."""
    libres = []
    ocupados = funciones[codigo_funcion]["ocupados"]
    for puesto in range(1, 13):
        if puesto not in ocupados:
            libres.append(puesto)
    return libres


def pedir_entero(mensaje):
    """Pide un número entero por teclado y valida que sea correcto."""
    while True:
        dato = input(mensaje).strip()
        try:
            return int(dato)
        except ValueError:
            print("Error: debes ingresar un número entero válido.")


def pedir_decimal_no_negativo(mensaje):
    """Pide un número decimal mayor o igual a 0."""
    while True:
        dato = input(mensaje).strip().replace(",", ".")
        try:
            valor = float(dato)
            if valor < 0:
                print("Error: el valor no puede ser negativo.")
            else:
                return valor
        except ValueError:
            print("Error: debes ingresar un número válido (ejemplo: 0 o 1500.50).")


def pedir_texto_no_vacio(mensaje):
    """Pide un texto por teclado evitando que quede vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto == "":
            print("Error: este campo no puede quedar vacío.")
        else:
            return texto


def mostrar_una_compra(compra):
    """Muestra en pantalla toda la información de una compra."""
    puestos_ordenados = sorted(compra["puestos"])
    print(f"Compra #{compra['numero']} | Estado: {compra['estado']}")
    print(f"  Cliente: {compra['cliente']}")
    print(f"  Función: {compra['funcion']}")
    print(f"  Cantidad de entradas: {compra['cantidad']}")
    print(f"  Puestos: {puestos_ordenados}")
    print(f"  Precio por entrada: ${compra['precio_unitario']:,.2f}")
    print(f"  Cargo adicional por entrada: ${compra['cargo_adicional']:,.2f}")
    print(f"  Subtotal: ${compra['subtotal']:,.2f}")
    print(f"  Descuento (15% por 4 o más): ${compra['descuento']:,.2f}")
    print(f"  Total a pagar: ${compra['total']:,.2f}")


def buscar_compra_por_numero(numero):
    """Busca una compra por su número. Si no existe, devuelve None."""
    for compra in compras:
        if compra["numero"] == numero:
            return compra
    return None


def mostrar_funciones():
    """Opción 1: Muestra funciones, precios y puestos disponibles."""
    print("\n--- FUNCIONES DISPONIBLES ---")
    for codigo in ["1", "2", "3"]:
        info = funciones[codigo]
        libres = obtener_puestos_libres(codigo)
        print(f"{codigo}. {info['nombre']} - Precio: ${info['precio']:,}")
        print(f"   Puestos disponibles ({len(libres)}/12): {libres}")


def registrar_compra():
    """Opción 2 y 3: Registra una compra, valida puestos y calcula total con descuento."""
    global siguiente_numero_compra

    print("\n--- REGISTRAR COMPRA ---")
    cliente = pedir_texto_no_vacio("Nombre del cliente: ")

    mostrar_funciones()
    while True:
        codigo = input("Elige el número de la función (1, 2 o 3): ").strip()
        if codigo in funciones:
            break
        print("Error: opción inválida. Elige 1, 2 o 3.")

    libres = obtener_puestos_libres(codigo)
    if len(libres) == 0:
        print(f"Lo sentimos, la función {funciones[codigo]['nombre']} no tiene puestos disponibles.")
        return

    while True:
        cantidad = pedir_entero(f"Cantidad de entradas (disponibles {len(libres)}): ")
        if cantidad < 1:
            print("Error: debes comprar al menos 1 entrada.")
        elif cantidad > len(libres):
            print(f"Error: solo hay {len(libres)} puestos disponibles en esta función.")
        else:
            break

    puestos_elegidos = []
    print(f"Puestos libres en {funciones[codigo]['nombre']}: {libres}")

    for i in range(cantidad):
        while True:
            puesto = pedir_entero(f"Ingresa el puesto #{i + 1} (del 1 al 12): ")
            if puesto < 1 or puesto > 12:
                print("Error: el puesto debe estar entre 1 y 12.")
            elif puesto in funciones[codigo]["ocupados"] or puesto in puestos_elegidos:
                print(f"Error: el puesto {puesto} ya está ocupado o repetido.")
            else:
                puestos_elegidos.append(puesto)
                break

    cargo_adicional = pedir_decimal_no_negativo(
        "Cargo adicional por entrada (decimal, puede ser 0): "
    )

    precio_unitario = funciones[codigo]["precio"]
    subtotal = (precio_unitario + cargo_adicional) * cantidad

    if cantidad >= 4:
        descuento = subtotal * 0.15
    else:
        descuento = 0.0

    total = subtotal - descuento

    # Guardar puestos como ocupados en la función
    for puesto in puestos_elegidos:
        funciones[codigo]["ocupados"].append(puesto)

    nueva_compra = {
        "numero": siguiente_numero_compra,
        "cliente": cliente,
        "codigo_funcion": codigo,
        "funcion": funciones[codigo]["nombre"],
        "cantidad": cantidad,
        "puestos": puestos_elegidos,
        "precio_unitario": precio_unitario,
        "cargo_adicional": cargo_adicional,
        "subtotal": subtotal,
        "descuento": descuento,
        "total": total,
        "estado": "Vigente",
    }

    compras.append(nueva_compra)
    siguiente_numero_compra += 1

    print("\n¡Compra registrada con éxito!")
    mostrar_una_compra(nueva_compra)


def consultar_compras():
    """Opción 3 del menú: Muestra todas las compras o busca por nombre de cliente."""
    print("\n--- CONSULTAR COMPRAS ---")
    if len(compras) == 0:
        print("Todavía no hay compras registradas.")
        return

    print("1. Ver todas las compras")
    print("2. Buscar por cliente")
    opcion = input("Elige una opción (1 o 2): ").strip()

    if opcion == "1":
        print("\nListado de todas las compras:")
        for compra in compras:
            print("-" * 40)
            mostrar_una_compra(compra)
    elif opcion == "2":
        nombre_buscar = pedir_texto_no_vacio("Nombre (o parte del nombre) del cliente: ").lower()
        encontradas = 0
        for compra in compras:
            if nombre_buscar in compra["cliente"].lower():
                print("-" * 40)
                mostrar_una_compra(compra)
                encontradas += 1
        if encontradas == 0:
            print("No se encontraron compras para ese cliente.")
    else:
        print("Opción no válida.")


def modificar_nombre_cliente():
    """Opción 4 del menú: Modifica el nombre del cliente mostrando antes y después."""
    print("\n--- MOD
