#variables 
opcion = 1 

while opcion != 0:
    print("==Reserva de vuelos==")
    print("1) Listar")
    print("2) Reservar")
    print("3) Modificar")
    print("4) Eliminar")
    print("0) Salir")
    print("Ingrese opcion")
    opcion =int(input())
    
    match opcion:
        case 1:
            print("==Vuelos disponibles")
            print("1) Santiago - Brasil")
            print("2) Santiago - Argentina")
            print("3) Santiago - Canada")
        case 2:
            print("==Reservar==")
            print("1) Santiago - Brasil")
            print("2) Santiago - Argentina")
            print("3) Santiago - Canada")
            print("Seleccion el vuelo a reservar")
            selecciona = opcion
            nombre = "juan"
            #agregar variable para reservar
            #agregar Nombre del pasajero 
        case 3:
            print("==Modificarse==")
            print("1) Santiago - Brasil")
            print("2) Santiago - Argentina")
            print("3) Santiago - Canada")
            print("Ingrese vuelo para modificar")
            
        case 4:
            print("==Eliminar")
            print("1) Santiago - Brasil")
            print("2) Santiago - Argentina")
            print("3) Santiago - Canada")
            print("Ingrese el vuelo a eliminar")
            #Dejar la variable en 0
        case 0:
            print("==Adios==")
            print("Hasta la proxima juan")
            #mensaje de adios personalizado con nombre del pasajero
        case _:
            print("Ingrese opcion correcta")
            