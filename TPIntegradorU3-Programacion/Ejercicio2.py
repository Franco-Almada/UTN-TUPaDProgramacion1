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