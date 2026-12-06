# PROYECTO FINAL 2 - BOLETERÍA DE CINE
# Entrega: 10/12/2026
# Estudiante: Mateo llano salazar

funciones = {
    "1": {"nombre": "Aventura", "precio": 16000, "ocupados": []},
    "2": {"nombre": "Comedia", "precio": 14000, "ocupados": []},
    "3": {"nombre": "Misterio", "precio": 18000, "ocupados": []},
}


def obtener_puestos_libres(codigo_funcion):
    libres = []
    ocupados = funciones[codigo_funcion]["ocupados"]
    for puesto in range(1, 13):
        if puesto not in ocupados:
            libres.append(puesto)
    return libres


def mostrar_funciones():
    print("\n--- FUNCIONES DISPONIBLES ---")
    for codigo in ["1", "2", "3"]:
        info = funciones[codigo]
        libres = obtener_puestos_libres(codigo)
        print(f"{codigo}. {info['nombre']} - Precio: ${info['precio']:,}")
        print(f"   Puestos disponibles ({len(libres)}/12): {libres}")


def menu_principal():
    while True:
        print("\n========================================")
        print("       BOLETERÍA DE CINE - MENÚ")
        print("========================================")
        print("1. Mostrar funciones, precios y puestos disponibles")
        print("7. Salir")

        opcion = input("Selecciona una opción (1-7): ").strip()
        if opcion == "1":
            mostrar_funciones()
        elif opcion == "7":
            print("Gracias por usar el sistema de boletería. ¡Hasta luego!")
            break
        else:
            print("Opción incorrecta.")


if __name__ == "__main__":
    menu_principal()
