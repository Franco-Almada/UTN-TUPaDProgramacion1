#EJERCICIO 5
VIDA_GLADIADOR = int(100)
VIDA_ENEMIGO = int(100)
POCIONES_VIDA = int(3)
DAÑO_BASE = int(15) # = "ataque pesado"
DAÑO_BASE_ENEMIGO = int(12)
TURNO_GLADIADOR = True


#pedimos el nombre
nombre_jugador = input("Ingrese su nombre (solo se permiten letras): ")
while not nombre_jugador.isalpha():
    print("ERROR: Solo se permiten letras")
    nombre_jugador = input("Ingrese nuevamente su nombre (solo letras): ")

while VIDA_GLADIADOR > 0 and VIDA_ENEMIGO > 0:
    #estado de la partida
    print("\n---- ESTADO DE LA PARTIDA ----")
    print(f"- Vida de {nombre_jugador}: {VIDA_GLADIADOR} puntos de salud")
    print(f"- Vida del enemigo: {VIDA_ENEMIGO} puntos de salud")
    print(f"- Pociones restantes: {POCIONES_VIDA}")
    print("--------------------------------")

    #menu con opciones del 1 al 3
    print("\nMENU DE JUEGO")
    print("1) Ataque Pesado")
    print("2) Rafaga Veloz")
    print("3) Curar")

    #eleccion del jugador y su misma validacion
    eleccion_jugador = input("\nSeleccione una opcion (1-3): ")
    while not eleccion_jugador.isdigit() or int(eleccion_jugador) > 3 or int(eleccion_jugador) < 1:
        print("ERROR: Solo se admite ingresar 1, 2 o 3.")
        eleccion_jugador = input("Por favor, ingrese de forma correcta una de las opciones (1-3): ")

    eleccion_jugador = int(eleccion_jugador)

    #eleccion 1 (ataque pesado)
    if eleccion_jugador == 1:
        #GOLPE CRITICO
        if VIDA_ENEMIGO < 20:
            DAÑO_FINAL = DAÑO_BASE * 1.5

            VIDA_ENEMIGO -= DAÑO_FINAL
            VIDA_ENEMIGO = int(VIDA_ENEMIGO)

            print(f"¡Atacaste al enemigo por {int(DAÑO_FINAL)} puntos de daño!")
            input("ENTER para continuar")

        else:
            VIDA_ENEMIGO -= DAÑO_BASE
            print(f"¡Atacaste al enemigo por {DAÑO_BASE} puntos de daño!")
            input("ENTER para continuar")
    
    #eleccion 2 (ataque rafaga)
    elif eleccion_jugador == 2:
        for i in range(3):
            VIDA_ENEMIGO -= 5
            print("> Golpe conectado por 5 de daño")
        input("ENTER para continuar")

    #eleccion 3 curar
    else:
        if POCIONES_VIDA > 0:
            VIDA_GLADIADOR += 30
            POCIONES_VIDA -= 1
            
            #la vida maxima es 100
            if VIDA_GLADIADOR > 100:
                VIDA_GLADIADOR = 100
            
            #muestro el mensaje que se resto una pocion
            print(f"\nUsaste una pocion de vida, te quedan {POCIONES_VIDA}/3")

        else:
            print("¡No quedan pociones! --- Pierdes el turno")
        input("ENTER para continuar")

    #despues de cualquie accion el enemigo ataca automaticamente

    #el enemigo solo ataca si sobrevivio
    if VIDA_ENEMIGO > 0:
        VIDA_GLADIADOR -= DAÑO_BASE_ENEMIGO
        print(f"El enemigo ataco por {DAÑO_BASE_ENEMIGO} puntos de daño!")
        input("ENTER para continuar")
    else:
        print("\n¡El enemigo ha caído!")

#fin del juego(mensajes)
if VIDA_GLADIADOR > 0:
    print(f"¡VICTORIA! {nombre_jugador} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")