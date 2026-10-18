def ordenar_platillos(nombre):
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
   
    cantidad = int(input(f"¿Cuantos platos de {nombre} quiere?: "))
    return (precio * cantidad), (tiempo)
def total_tiempo():
    suma = 0
    plato = input("Que va a pedir? (introducir nombre del platillo sin mayusculas / nada): ")
    tiempos = []
    if plato == "nada":
        suma = 0
        tiempo_espera = 0
        return suma, tiempo_espera
    while plato != "nada":
        total, tiempo = ordenar_platillos(plato)
        suma = suma + total
        tiempos.append(tiempo)
        plato = input("¿Algo más? (introducir nombre del platillo sin mayusculas / nada): ")
    
    while True:
        opcion_propina = input("¿Desea agregar propina? (si/no): ")
        if opcion_propina.lower() == "si":
            propina = float(input("¿Que porcenjate de propina? (solo el numero): "))
            propina = propina/100
            propina = 1 + propina
            break
        elif opcion_propina.lower() == "no":
            propina = 1
            break
        else: 
            print("opcion no valida")
             
    suma = suma * propina
    tiempo_espera = max(tiempos)
    return suma, tiempo_espera

while True:
    print("""
    --------------------
    ¿Que desea hacer?
    --------------------
    - Ver menu
    - Ordenar
    - Salir
    --------------------
    """)
    opcion = input("seleciona una opcion (ver menu / ordenar / salir): ")
    if opcion.lower() == "ver menu" or opcion.lower() == "menu":
        print("""
        ------
        Chilaquiles
        Costo: $90
        Totopos cubiertos de salsa roja o verde con pollo, crema y queso
        Tiempo de espera: 10 minutos
        ------
        Pozole
        Costo: $150
        Pozole grande surtido
        Tiempo de espera: 20 minutos
        ------
        Enchiladas
        Costo: $120
        Tortillas rellenas de pollo bañadas en salsa roja, acompañadas de crema y queso
        Tiempo de espera: 15 minutos
        ------
        Tacos al Pastor
        Costo: $100
        Tacos de carne al pastor acompañados de cebolla, cilantro y piña
        Tiempo de espera: 12 minutos
        ------
        Quesadillas
        Costo: $80
        Tortillas de harina rellenas de queso y acompañadas de guacamole y salsa
        Tiempo de espera: 8 minutos

        """)
        while True:
            opcionz = input("¿Desea ordenar? (si/no): ")
            if opcionz.lower() == "si":
                total, tiempo = total_tiempo()
                print ("Su total al pagar serian", f"{total:g}", "mxn") 
                print("El tiempo de espera sera de", tiempo, "minutos")
                exit()
                
            elif opcionz.lower() == "no":
                opcionh = input("¿Desea salir al menu? (si/no): ")
                if opcionh.lower() == "si":
                    break
                elif opcionh.lower() == "no":
                    print("regresando al menu...")
                    print("""
        ------
        Chilaquiles
        Costo: $90
        Totopos cubiertos de salsa roja o verde con pollo, crema y queso
        Tiempo de espera: 10 minutos
        ------
        Pozole
        Costo: $150
        Pozole grande surtido
        Tiempo de espera: 20 minutos
        ------
        Enchiladas
        Costo: $120
        Tortillas rellenas de pollo bañadas en salsa roja, acompañadas de crema y queso
        Tiempo de espera: 15 minutos
        ------
        Tacos al Pastor
        Costo: $100
        Tacos de carne al pastor acompañados de cebolla, cilantro y piña
        Tiempo de espera: 12 minutos
        ------
        Quesadillas
        Costo: $80
        Tortillas de harina rellenas de queso y acompañadas de guacamole y salsa
        Tiempo de espera: 8 minutos  

        """)
            else:
                print("opcion no valida")

    elif  opcion.lower() == "ordenar":
        total, tiempo = total_tiempo()
        print ("Su total al pagar serian", f"{total:g}", "mxn") 
        print("El tiempo de espera sera de", tiempo, "minutos")
        exit()

    elif opcion.lower() == "salir":
        print("Saliendo del programa...")
        exit()

    else:
        print ("opcion no valida")