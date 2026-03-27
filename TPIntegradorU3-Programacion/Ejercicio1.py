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