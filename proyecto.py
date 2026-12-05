import funciones as f

while True:
    print("""
    --------------------
    ¿Que desea hacer?
    --------------------
    - Ver menu
    - Ordenar
    - Ver orden
    - Salir
    --------------------
    """)
    opcion = input(
        "seleciona una opcion (ver menu / ordenar / ver orden / salir): ")
    if opcion.lower() == "ver menu" or opcion.lower() == "menu":
        print(f.ver_menu())
        while True:
            opcionz = input("¿Desea ordenar? (si/no): ")
            if opcionz.lower() == "si":
                plato = input(
                    "Que va a pedir? (introducir nombre del platillo "
                    "sin mayusculas / nada): ")
                total, tiempo, pedido = f.total_tiempo(plato)
                print("Su total al pagar serian", f"{total:g}", "mxn")
                print("El tiempo de espera sera de", tiempo, "minutos")
                f.ver_cuenta(pedido, total, tiempo)
                f.guardar_orden(pedido, total, tiempo)
                exit()

            elif opcionz.lower() == "no":
                opcionh = input("¿Desea salir al menu? (si/no): ")
                if opcionh.lower() == "si":
                    break
                elif opcionh.lower() == "no":
                    print("regresando al menu...")
                    print(f.ver_menu())
            else:
                print("opcion no valida")

    elif opcion.lower() == "ordenar":
        plato = input(
            "Que va a pedir? (introducir nombre del platillo "
            "sin mayusculas / nada): ")
        total, tiempo, pedido = f.total_tiempo(plato)
        print("Su total al pagar serian", f"{total:g}", "mxn")
        print("El tiempo de espera sera de", tiempo, "minutos")
        f.ver_cuenta(pedido, total, tiempo)
        f.guardar_orden(pedido, total, tiempo)
        exit()

    elif opcion.lower() == "ver orden":
        print(f.leer_orden())

    elif opcion.lower() == "salir":
        print("Saliendo del programa...")
        exit()

    else:
        print("opcion no valida")
