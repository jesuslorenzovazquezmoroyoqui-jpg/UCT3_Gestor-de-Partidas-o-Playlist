import gest_players as gp
jugador = []
partida = []
armas = ["Espada", "Arco", "Lanza", "Hacha"]

while True:
    gp.menu()
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        gp.agregar_jugador(jugador)
    elif opcion == "2":
        gp.registrar_partida(partida, armas)
    elif opcion == "3":
        gp.ver_ranking(partida)
    elif opcion == "4":
        gp.buscar_jugador(jugador)
    elif opcion == "5":
        gp.guardar_y_salir(jugador, partida)
        break
    else:
        print("Opción inválida. Por favor, seleccione una opción válida.")