#Ejercicio 1
total_sin_descuentos = 0
total_con_descuentos = 0

#pedir nombre y cantidad de productos
nombre = input("Ingrese su nombre: ")

while not nombre.isalpha():
    print("Debe ingresar un nombre(no se admiten numeros ni caracteres especiales)")
    nombre = input("Ingrese su nombre: ")

cant_productos = (input("Ingrese la cantidad de productos a comprar: "))

while (not cant_productos.isdigit()) or (int(cant_productos) <= 0):
    print("Debe ingresar una cantidad de productos a comprar que sea valida!")
    cant_productos = input("Ingrese la cantidad de productos a comprar: ")

cant_productos = int(cant_productos)
#Pedir precio y validar que sea número
for  i in range(1, cant_productos+1):
    print(f"/////Producto numero {i}/////")
    precio = input(f"Ingrese el precio del producto: ")
    while (not precio.isdigit()):
        print("Ingrese el precio de forma valida")
        precio = input(f"Ingrese el precio nuevamente: ")
    
    #preguntar si tiene descuento
    descuento = input("Este producto posee descuento? SI = S / NO = N: ").lower()

    while (not descuento in ['s', 'n']):
        print("Ingese una respuesta valida")
        descuento = input("El producto posee descuento? SI = S / NO = N: ").lower()

    precio = int(precio)
    
    total_sin_descuentos += precio
    
    if descuento == 's':
        precio_final = (precio) * 0.90
    else:
        precio_final = precio
    
    total_con_descuentos += precio_final

#Calculos finales
ahorro_total = total_sin_descuentos - total_con_descuentos
promedio = total_con_descuentos / cant_productos

print(f"\nCliente: {nombre}")
print(f"Total sin descuentos: ${total_sin_descuentos}")
print(f"Total con descuentos: ${total_con_descuentos:.2f}")
print(f"Ahorro total: ${ahorro_total:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")



#EJERCICIO 2
#pedir el usuario y contraseña
usuario_correcto = "alumno"
clave_correcta = "python123"
intentos_max = 3
intentos = 0
usuario_ingreso = False

for i in range(intentos_max):
    user = input("Ingrese el nombre de usuario: ")
    passw = input("Ingrese la contraseña: ")
    intentos += 1

    #verificar
    if user == usuario_correcto and passw == clave_correcta:
        usuario_ingreso = True
        #while true para realizar el menu 
        while True:
            print("\n////// MENU //////")
            print("1) Ver estado de inscripcion\n2) Cambiar clave\n3) Mostrar mensaje\n4) Salir\n-------------")
            
            #uso otro while para validar la eleccion
            valor_menu = input("Ingrese un numero para elegir una opcion del menu (1-4): ")
            while (not valor_menu.isdigit()) or (int(valor_menu) > 4 or int(valor_menu)< 1):
                print("Ingrese una opcion que sea valida (1-4)")
                valor_menu = input("Opcion n: ")

            valor_menu = int(valor_menu)
            if valor_menu == 1:
                print("\n----- Estado de inscripcion -----")
                print("Inscripto")
                input("Presione ENTER para volver")

            elif valor_menu == 2:
                print("\n----- Cambio de contraseña -----")
                print("/La nueva contraseña debe tener un minimo de 6 caracteres/")
                clave_nueva = input("Ingrese su nueva clave: ")
                clave_nuevax2 = input("Confirme su nueva clave: ")

                if clave_nueva == clave_nuevax2:
                    longitudnuevaclave = len(clave_nueva)
                    if longitudnuevaclave < 6:
                        print("Clave demasiado corta (minimo 6 caracteres)")
                    
                    else:
                        clave_correcta = clave_nueva
                        print("Su clave se ha cambiado satisfactoriamente")
                        input("presione ENTER para volver")
                    input("presione ENTER para volver")
                else:
                    print("Las contraseñas deben coincidir")
                input("presione ENTER para volver")

            elif valor_menu == 3:
                print("\n----- Mensaje motivacional -----")
                print("El fracaso no es más que una oportunidad de volver a empezar, esta vez de un modo más inteligente (Henry Ford)")
                input("presione ENTER para volver")
                
            elif valor_menu == 4:
                break#break para salir
            
        break#este break es para que no se ejecute otro intento con el for del principio

    elif (user != usuario_correcto or passw != clave_correcta):
        print(f"\nUsuario o contraseña incorrecta --- intento {intentos}/3\n")
        if (intentos == intentos_max):
            print("----- Demasiados intentos (3) -----\n----- Su cuenta ha sido bloqueada -----")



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