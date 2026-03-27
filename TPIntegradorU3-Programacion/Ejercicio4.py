#EJERCICIO 4
ENERGIA = 100
TIEMPO = 12
CERRADURAS_ABIERTAS = 0
ALARMA = False
CODIGO_PARCIAL = ""
SISTEMA_DE_BLOQUEO = False
RACHA_FORZAR = 0  

#pedimos el nombre
nombre_jugador = input("Ingrese su nombre (solo se permiten letras): ")
while not nombre_jugador.isalpha():
    print("El nombre solo debe contener letras")
    nombre_jugador = input("Ingrese nuevamente su nombre (solo letras): ")

#bucle principal
while (ENERGIA > 0 and TIEMPO > 0 and CERRADURAS_ABIERTAS < 3) and SISTEMA_DE_BLOQUEO == False:
    
    #estado del jugador
    print("\n--- Estado ---")
    print(f"Energia: {ENERGIA}")
    print(f"Tiempo: {TIEMPO}")
    print(f"Cerraduras: {CERRADURAS_ABIERTAS}/3")

    
    if ALARMA == True:
        print("ALARMA ACTIVADA!!")

    #menu
    print("\n1) Forzar cerradura (-20 energia, -2 tiempo)")
    print("2) Hackear panel (-10 energia, -3 tiempo)")
    print("3) Descansar (+15 energia, -1 tiempo)")
    
    eleccion_menu = input("\nElija una opcion (1-3): ")    
    while not eleccion_menu.isdigit() or int(eleccion_menu) > 3 or int(eleccion_menu) < 1:
        print("Opción invalida.")
        eleccion_menu = input("Elija una opcion (1-3): ")

    eleccion_menu = int(eleccion_menu)

    #opcion 1 (forzar)
    if eleccion_menu == 1:
        ENERGIA -= 20
        TIEMPO -= 2
        RACHA_FORZAR += 1 #aumenta la racha
        
        #regla anti spam  (al llegar a 3)
        if RACHA_FORZAR == 3:
            ALARMA = True
            print("La cerradura se trabo, ALARMA ACTIVADA!")
        else:
            #riesgo de alarma por baja energia
            if ENERGIA < 40:
                print("Riesgo de alarma elevado")
                riesgo = input("Elija un número del 1 al 3: ")
                while not riesgo.isdigit() or int(riesgo) < 1 or int(riesgo) > 3:
                    riesgo = input("ERROR. Elija 1, 2 o 3: ")
                if int(riesgo) == 3:
                    ALARMA = True
                    print("ALARMA ACTIVADA!")
            
            #si no hubo alarma la cerradura se abre
            if ALARMA == False:
                CERRADURAS_ABIERTAS = CERRADURAS_ABIERTAS + 1
                print("Cerradura abierta con exito!")

    #opcion 2 (hackear)
    elif eleccion_menu == 2:
        RACHA_FORZAR = 0  #corta la racha
        ENERGIA -= 10
        TIEMPO -= 3
        
        for i in range(1, 5):
            print(f"Hackeando... Paso {i}/4")
            CODIGO_PARCIAL += "A"
            
        if len(CODIGO_PARCIAL) >= 8:
            if CERRADURAS_ABIERTAS < 3:
                CERRADURAS_ABIERTAS += 1
                print("SISTEMA HACKEADO --- Una cerradura se abrio.")
                CODIGO_PARCIAL = ""
        else:
            print(f"Código parcial: {CODIGO_PARCIAL} (Faltan letras para completar el codigo)")

    #opcion 3 (descansar)
    elif eleccion_menu == 3:
        RACHA_FORZAR = 0  #corta la racha
        TIEMPO -= 1
        ENERGIA += 15
        if ENERGIA > 100:
            ENERGIA = 100
        
        if ALARMA == True:
            ENERGIA = ENERGIA - 10
            print("El ruido de la alarma no te deja descansar bien (-10 energía extra)")
        print(f"Te sientes un poco mejor. Energía actual: {ENERGIA}")

    #verifica el bloqueo por alarma
    if ALARMA and TIEMPO <= 3:
        SISTEMA_DE_BLOQUEO = True

#final
print("\n")
if CERRADURAS_ABIERTAS == 3:
    print("VICTORIA! --- has abierto la boveda")
elif SISTEMA_DE_BLOQUEO == True:
    print("DERROTA --- El sistema se bloquep por la alarma")
elif ENERGIA <= 0:
    print("DERROTA --- Te has quedado sin energia")
else:
    print("DERROTA --- Se acabó el tiempo.")