#EJERCICIO 3
#LUNES = 4TURNOS / MARTES = 3TURNOS
lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
martes1 = ""
martes2 = ""
martes3 = ""

#pedir y vaidar nombre
nombre_operador = input("Ingrese su nombre (solo se admiten letras): ")
while not nombre_operador.isalpha():
    print("INVALIDO --- Solo se admiten letras")
    nombre_operador = input("Ingrese su nombre de forma valida (solo letras): ")

#menu
while True:
    print("\n---   MENU   ---")
    print("1) Reservar turno")
    print("2) Cancelar turno (por nombre)")
    print("3) Ver agenda del dia")
    print("4) Ver resumen general") 
    print("5) Cerrar sistema\n")

    eleccion = input("Ingrese un numero para elegir una opcion (1-5): ")
    #validar la eleccion elegida
    while not eleccion.isdigit() or int(eleccion)>5 or int(eleccion)<1:
        print("---Ingresar una opcion valida---")
        eleccion = input("Ingrese un numero para elegir una opcion (1-5): ")

    eleccion = int(eleccion)
    #eleccion = 1 (reserva)
    if eleccion == 1:
        print("\n--- Seleccionaste Reservar turno ---")
        print("1 = Lunes")
        print("2 = Martes")

        #eleccion del dia y su validacion
        diap_reserva = input("Ingrese una opcion para comenzar la reserva (1-2): ")
        while not diap_reserva.isdigit() or int(diap_reserva)>2 or int(diap_reserva)<1:
            print("Ingrese una opcion valida")
            diap_reserva = input("Ingrese una opcion para comenzar la reserva (1-2): ")

        #nombre y validacion del nombre del paciente
        nombre_paciente = input("Ingrese el nombre del paciente (solo letras): ")
        while not nombre_paciente.isalpha():
            print("El nombre del paciente solo debe contener letras")
            nombre_paciente = input("Ingrese nuevamente el nombre del paciente (solo letras): ")
        
        diap_reserva = int(diap_reserva)

        #Reservar lunes
        if diap_reserva == 1:
            if nombre_paciente == lunes1 or nombre_paciente == lunes2 \
            or nombre_paciente == lunes3 or nombre_paciente == lunes4:
                print("ERROR - el paciente ya tiene un turno asignado ese dia")
            elif lunes1 == "":
                lunes1 = nombre_paciente
                print("Turno agendado para el lunes! - Cupo 1")
            elif lunes2 == "":
                lunes2 = nombre_paciente
                print("Turno agendado para el lunes! - Cupo 2")
            elif lunes3 == "":
                lunes3 = nombre_paciente
                print("Turno agendado para el lunes! - Cupo 3")
            elif lunes4 == "":
                lunes4 = nombre_paciente
                print("Turno agendado para el lunes! - Cupo 4")
            else:
                print("Lo sentimos, no hay cupos disponibles para el dia lunes")
            input("Presione ENTER para volver")

        #Reservar martes
        elif diap_reserva == 2:
            if nombre_paciente == martes1 or nombre_paciente == martes2 \
            or nombre_paciente == martes3:
                print("ERROR - el paciente ya tiene un turno asignado ese dia")
            elif martes1 == "":
                martes1 = nombre_paciente
                print("Turno agendado para el martes! - Cupo 1")
            elif martes2 == "":
                martes2 = nombre_paciente
                print("Turno agendado para el martes! - Cupo 2")
            elif martes3 == "":
                martes3 = nombre_paciente
                print("Turno agendado para el martes! - Cupo 3")
            else:
                print("Lo sentimos, no hay más cupos para el dia martes.")
            input("Presione ENTER para volver")
    

    #eleccion 2(si elige cancelar un turno)
    elif eleccion == 2:
        print("\n--- Seleccionaste cancelar turno ---")
        print("1 = Lunes")
        print("2 = Martes")

        #eleccion del dia y su validacion
        diap_cancelar = input("sleccione un dia para cancelar el turno del paciente (1-2): ")
        while not diap_cancelar.isdigit() or int(diap_cancelar)>2 or int(diap_cancelar)<1:
            print("Ingrese una opcion valida")
            diap_cancelar = input("Ingrese un dia valido para cancelar un turno (1-2): ")
        
        #nombre y validacion del nombre del paciente
        nombre_paciente = input("Ingrese el nombre del paciente (solo letras): ")
        while not nombre_paciente.isalpha():
            print("El nombre del paciente solo debe contener letras")
            nombre_paciente = input("Ingrese nuevamente el nombre del paciente (solo letras): ")

        diap_cancelar = int(diap_cancelar)
        if diap_cancelar == 1:
            if nombre_paciente == lunes1:
                lunes1 = ""
                print("Su turno ha sido cancelado - El cupo 1 ha quedado libre")
            elif nombre_paciente == lunes2:
                lunes2 = ""
                print("Su turno ha sido cancelado - El cupo 2 ha quedado libre")
            elif nombre_paciente == lunes3:
                lunes3 = ""
                print("Su turno ha sido cancelado - El cupo 3 ha quedado libre")
            elif nombre_paciente == lunes4:
                lunes4 = ""
                print("Su turno ha sido cancelado - El cupo 4 ha quedado libre")
            input("Presione ENTER para volver")
        
        elif diap_cancelar == 2:
            if nombre_paciente == martes1:
                martes1 = ""
                print("Su turno ha sido cancelado - El cupo 1 ha quedado libre")
            elif nombre_paciente == martes2:
                martes2 = ""
                print("Su turno ha sido cancelado - El cupo 2 ha quedado libre")
            elif nombre_paciente == martes3:
                martes3 = ""
                print("Su turno ha sido cancelado - El cupo 3 ha quedado libre")
            input("Presione ENTER para volver")
    
    #eleccion 3(si es que elige ver agenda del dia)
    elif eleccion == 3:
        print("\n--- Seleccionaste ver agenda ---")
        #eleccion del dia y su validacion
        diap_verAgenda = input("Ingrese una opcion para ver la agenda del dia (1-2): ")
        while not diap_verAgenda.isdigit() or int(diap_verAgenda)>2 or int(diap_verAgenda)<1:
            print("Ingrese una opcion valida")
            diap_verAgenda = input("Ingrese una opcion para ver una agenda (1-2): ")
        
        diap_verAgenda = int(diap_verAgenda)
        
        if diap_verAgenda == 1:
            print("\n--- AGENDA LUNES ---")
            #if corto para mostrar (libre)
            print(f"Turno 1: {lunes1 if lunes1 != "" else "(libre)"}")
            print(f"Turno 2: {lunes2 if lunes2 != "" else "(libre)"}")
            print(f"Turno 3: {lunes3 if lunes3 != "" else "(libre)"}")
            print(f"Turno 4: {lunes4 if lunes4 != "" else "(libre)"}")
            input("Presione ENTER para volver")

        #ahora para el martes
        else:
            print("\n--- AGENDA MARTES ---")
            print(f"Turno 1: {martes1 if martes1 != "" else "(libre)"}")
            print(f"Turno 2: {martes2 if martes2 != "" else "(libre)"}")
            print(f"Turno 3: {martes3 if martes3 != "" else "(libre)"}")
            input("Presione ENTER para volver")

    elif eleccion == 4:
        print("--- Seleccionaste resumen general ---")
        ocupados_lunes = 0
        ocupados_martes = 0

        if lunes1 != "": ocupados_lunes += 1
        if lunes2 != "": ocupados_lunes += 1
        if lunes3 != "": ocupados_lunes += 1
        if lunes4 != "": ocupados_lunes += 1

        if martes1 != "": ocupados_martes += 1
        if martes2 != "": ocupados_martes += 1
        if martes3 != "": ocupados_martes += 1

        disponibles_lunes = 4 - ocupados_lunes
        disponibles_martes = 3 - ocupados_martes

        if ocupados_lunes > ocupados_martes:
            print("El dia con mas turnos es el Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("El dia con mas turnos es el Martes")
        else:
            print("Ambos dias tienen la misma cantidad de turnos")
        
        print(f"Lunes: {ocupados_lunes} ocupados, {disponibles_lunes} libres.")
        print(f"Martes: {ocupados_martes} ocupados, {disponibles_martes} libres.")
        input("Presione ENTER para volver")
    
    #Eleccion 5 (salir)
    else:
        break