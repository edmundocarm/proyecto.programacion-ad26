def ordenar_platillos(nombre, cantidad):
    if nombre == "chilaquiles":
        precio = 90
        tiempo = 10
    if nombre == "pozole":
        precio = 150
        tiempo = 20
    if nombre == "enchiladas":
        precio = 120
        tiempo = 15
    if nombre == "tacos":
        precio = 100
        tiempo = 12
    if nombre == "quesadillas":
        precio = 80
        tiempo = 8
    return (precio * cantidad), (tiempo), nombre


def total_tiempo(plato):
    suma = 0
    tiempos = []
    pedido = []
    platillos_validos = ["chilaquiles", "pozole", "enchiladas", "tacos",
                         "quesadillas"]
    if plato == "nada":
        suma = 0
        tiempo_espera = 0
        return suma, tiempo_espera, pedido
    while plato != "nada":
        if plato not in platillos_validos:
            print("Ese platillo no está en el menú")
        else:
            cantidad = int(input(f"¿Cuantos platos de {plato} quiere?: "))
            total, tiempo, nombre = ordenar_platillos(plato, cantidad)
            orden = ver_orden(plato, cantidad)
            pedido.append(orden)
            suma = suma + total
            tiempos.append(tiempo)
        plato = input(
            "¿Algo más? (introducir nombre del platillo "
            "sin mayusculas / nada): ")

    if len(pedido) == 0:
        return 0, 0, pedido

    while True:
        opcion_propina = input("¿Desea agregar propina? (si/no): ")
        if opcion_propina.lower() == "si":
            propina = float(
                input("¿Que porcenjate de propina? (solo el numero): "))
            propina = propina / 100
            propina = 1 + propina
            break
        elif opcion_propina.lower() == "no":
            propina = 1
            break
        else:
            print("opcion no valida")

    suma = suma * propina
    tiempo_espera = max(tiempos)
    return suma, tiempo_espera, pedido


def ver_orden(plato, cantidad):
    total, tiempo, nombre = ordenar_platillos(plato, cantidad)
    orden = [total, nombre]
    return orden


def pedido_cliente(pedido):
    lista = []
    for i in range(len(pedido)):
        nombre = pedido[i][1]
        numero = pedido[i][0]
        cuenta = (f"Total de: {nombre} fue de {numero}")
        lista.append(cuenta)
    final = '\n'.join(lista)
    return final


def ver_cuenta(pedido, total, tiempo):
    while True:
        opcion_cuenta = input("¿Desea ver su cuenta? (si/no): ")
        if opcion_cuenta.lower() == "si":
            print("""
    --------------------
    Su cuenta
    --------------------""")
            print(pedido_cliente(pedido))
            print("--------------------")
            print("Total a pagar (con propina):", f"{total:g}", "mxn")
            print("Tiempo de espera:", tiempo, "minutos")
            print("--------------------")
            break
        elif opcion_cuenta.lower() == "no":
            break
        else:
            print("opcion no valida")


def guardar_orden(pedido, total, tiempo):
    with open("orden.txt", "w") as archivo:
        archivo.write("--------------------\n")
        archivo.write("Su orden\n")
        archivo.write("--------------------\n")
        archivo.write(pedido_cliente(pedido) + "\n")
        archivo.write("--------------------\n")
        archivo.write(f"Total a pagar (con propina): {total:g} mxn\n")
        archivo.write(f"Tiempo de espera: {tiempo} minutos\n")
        archivo.write("--------------------\n")


def leer_orden():
    try:
        with open("orden.txt", "r") as archivo:
            return archivo.read()
    except FileNotFoundError:
        return "Todavia no hay ninguna orden registrada"


def ver_menu():
    menu = (
        "\n"
        "        ------\n"
        "        Chilaquiles\n"
        "        Costo: $90\n"
        "        Totopos cubiertos de salsa roja o verde con pollo, "
        "crema y queso\n"
        "        Tiempo de espera: 10 minutos\n"
        "        ------\n"
        "        Pozole\n"
        "        Costo: $150\n"
        "        Pozole grande surtido\n"
        "        Tiempo de espera: 20 minutos\n"
        "        ------\n"
        "        Enchiladas\n"
        "        Costo: $120\n"
        "        Tortillas rellenas de pollo bañadas en salsa roja, "
        "acompañadas de crema y queso\n"
        "        Tiempo de espera: 15 minutos\n"
        "        ------\n"
        "        Tacos al Pastor\n"
        "        Costo: $100\n"
        "        Tacos de carne al pastor acompañados de cebolla, "
        "cilantro y piña\n"
        "        Tiempo de espera: 12 minutos\n"
        "        ------\n"
        "        Quesadillas\n"
        "        Costo: $80\n"
        "        Tortillas de harina rellenas de queso y acompañadas "
        "de guacamole y salsa\n"
        "        Tiempo de espera: 8 minutos  \n"
        "\n"
        "        "
    )
    return menu
