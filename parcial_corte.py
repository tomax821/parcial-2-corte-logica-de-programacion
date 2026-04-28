# parcial programacion
# esto es para comprar boletas y esas cosas

peliculas = {
    1: {"nombre": "Spider-Man Beyond the Spider-Verse", "sala": "IMAX",   "precio": 18000, "asientos": 30},
    2: {"nombre": "Intensamente 3",                     "sala": "Normal", "precio": 12000, "asientos": 50},
    3: {"nombre": "Mision Imposible 8",                 "sala": "VIP",    "precio": 22000, "asientos": 20},
    4: {"nombre": "Minecraft La Pelicula",              "sala": "Normal", "precio": 12000, "asientos": 45},
    5: {"nombre": "Sonic 3",                            "sala": "VIP",    "precio": 22000, "asientos": 15},
}

tipos_de_sala = ("Normal", "VIP", "IMAX")


historial = []


def mostrar_peliculas():

    print("         BIENVENIDO AL CINE")
    
    print("ID  / Pelicula                          / Sala   / Precio  / Asientos")
    print("-----------")
    for id, p in peliculas.items():
        print(f"{id}   | {p['nombre']:<33} | {p['sala']:<6} | ${p['precio']:<6} | {p['asientos']}")
    print("========================================")


def escoger_pelicula():
    while True:
        try:
            opcion = int(input("Escribe el ID de la pelicula que quieres ver: "))
            if opcion not in peliculas:
                print("ese numero no existe, vuelve a intentarlo")
            else:
                return opcion
        except ValueError:
            print("eso no es un numero, intentalo de nuevo")


def escoger_boletas(id_pelicula):
    disponibles = peliculas[id_pelicula]["asientos"]
    while True:
        try:
            cantidad = int(input(f"cuantas boletas quieres? (hay {disponibles} disponibles): "))
            if cantidad <= 0:
                print("minimo tienes que comprar 1 boleta")
            elif cantidad > disponibles:
                print(f"no hay suficientes asientos, solo quedan {disponibles}")
            else:
                return cantidad
        except ValueError:
            print("escribe un numero por favor")


def calcular_total(id_pelicula, cantidad):
    total = peliculas[id_pelicula]["precio"] * cantidad
    return total



def mostrar_resumen(id_pelicula, cantidad, total):
    p = peliculas[id_pelicula]
    print("\n--- resumen de tu compra ---")
    print(f"pelicula : {p['nombre']}")
    print(f"sala     : {p['sala']}")
    print(f"boletas  : {cantidad}")
    print(f"precio   : ${p['precio']} cada una")
    print(f"TOTAL    : ${total}")
    print("----------------------------")

    while True:
        respuesta = input("confirmas la compra? (s/n): ").lower()
        if respuesta == "s":
            return True
        elif respuesta == "n":
            return False
        else:
            print("escribe s o n nada mas")



def hacer_compra(id_pelicula, cantidad, total):
  
    peliculas[id_pelicula]["asientos"] -= cantidad
    
    nueva_compra = (peliculas[id_pelicula]["nombre"], cantidad, total)
    historial.append(nueva_compra)

    print("listo! compra exitosa, disfruta la peli :)")



def ver_historial():
    if len(historial) == 0:
        print("todavia no has comprado nada")
    else:
        print("\n--- historial de compras ---")
        gasto_total = 0
        for i, compra in enumerate(historial, 1):
            nombre, cantidad, total = compra
            print(f"{i}. {nombre} - {cantidad} boleta(s) - ${total}")
            gasto_total += total
        print(f"en total gastaste: ${gasto_total}")
        print("----------------------------")


def menu():
    print("bienvenido al sistema de boletas del cine")
    while True:
        print("\nque quieres hacer?")
        print("1. comprar boletas")
        print("2. ver mis compras")
        print("3. salir")

        try:
            opcion = int(input("escoge una opcion: "))

            if opcion == 1:
                mostrar_peliculas()
                id_peli  = escoger_pelicula()
                cantidad = escoger_boletas(id_peli)
                total    = calcular_total(id_peli, cantidad)
                confirmado = mostrar_resumen(id_peli, cantidad, total)

                if confirmado:
                    hacer_compra(id_peli, cantidad, total)
                else:
                    print("ok, compra cancelada")

            elif opcion == 2:
                ver_historial()

            elif opcion == 3:
                print("chao, gracias por usar el sistema!")
                break

            else:
                print("esa opcion no existe, escoge 1, 2 o 3")

        except ValueError:
            print("tienes que escribir un numero")



menu()
