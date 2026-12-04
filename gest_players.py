def menu():
    print("\n====Bienvenido al juego de dados====\n")
    print("1. Agregar jugador")
    print("2. Registrar Partida")
    print("3. Ver el ranking")
    print("4. Buscar jugador")
    print("5. Guardar y salir")

def agregar_jugador(jugadores):
    nombre = input("Ingrese el nombre del jugador: ")
    jugadores.append(nombre)
    print(f"Jugador {nombre} agregado exitosamente.")
    
def registrar_partida(partida, arma):
    jugador = input("Ingrese el nombre del jugador: ")
    puntaje = int(input("Ingrese el puntaje obtenido: "))
    partida.append((jugador, puntaje))
    print(f"Partida registrada para {jugador} con puntaje {puntaje}.")

    arma = ["Espada", "Arco", "Lanza", "Hacha"]
    for i, armas in enumerate(arma):
        print(f"{i + 1}. {armas}")
    arma_seleccionada = int(input("Ingrese el número del arma que va a utilizar: ")) - 1
    if 0 <= arma_seleccionada < len(arma):
        print(f"Arma seleccionada: {arma[arma_seleccionada]}")
    else:
        print("Selección inválida.")

def ver_ranking(partida):
    if not partida:
        print("No hay partidas registradas.")
    else:
        ranking = sorted(partida, key=lambda x: x[1], reverse=True)
        print("\n==== Ranking de Jugadores ====")
        for i, (jugador, puntaje) in enumerate(ranking, start=1):
            print(f"{i}. {jugador}: {puntaje}")

def buscar_jugador(jugadores):
    nombre = input("Ingrese el nombre del jugador a buscar: ")
    if nombre in jugadores:
        print(f"Jugador {nombre} encontrado.")
    else:
        print(f"Jugador {nombre} no encontrado.")

def guardar_y_salir(jugadores, partida):
    with open("jugadores.txt", "w") as f:
        for jugador in jugadores:
            f.write(f"{jugador}\n")
    with open("partidas.txt", "w") as f:
        for jugador, puntaje in partida:
            f.write(f"{jugador},{puntaje}\n")
    print("Datos guardados. Saliendo del juego.") 
    