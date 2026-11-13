nombre = ""
apellido = ""
edad = 0
fechaDeNacimiento = ""
correo = ""
contrasena = ""
confirmarContrasena = ""
opcion = 0
 
print("Sistema de Registros de Usuarios")
print("Menú Principal")
print("1.- Registrar Usuario")
print("2.- Ver Información del Usuario")
print("3.- Borrar Información del Usuario")
print("4.- Modificar Información  del Usuario")
print("5.- Salir")
opcion = int(input("Seleccione una Opción: "))

match opcion:#Aquí inicia el match, que es una validación de caso

    case 1 :
        nombre = input("Ingresa tu Nombre: ")
        apellido = input("Ingresa tu Apellido: ")
        edad = int(input("Ingresa tu edad: "))
        fechaDeNacimiento = input("Ingresa tu Fecha de Nacimiento: ")
        correo = input("Ingresa tu Correo Electrónico: ")
        contrasena = input("Ingresa tu Contraseña: ")
        confirmarContrasena = input("Confirma tu Contraseña: ")
    case 2 : 
        print("Nombre:", nombre, "Apellido", apellido, "Edad:", edad, "Fecha de Nacimiento:", fechaDeNacimiento, "Correo Electrónico:", correo, "Contraseña:", contrasena)
    case 3 : 
        nombre = ""
        apellido = ""
        edad = 0
        fechaDeNacimiento = ""
        correo = ""
        contrasena = ""
    case 4 : 
        nombre = input("Ingresa tu Nombre: ")
        apellido = input("Ingresa tu Apellido: ")
        edad = int(input("Ingresa tu edad: "))
        fechaDeNacimiento = input("Ingresa tu Fecha de Nacimiento: ")
        correo = input("Ingresa tu Correo Electrónico: ")
        contrasena = input("Ingresa tu Contraseña: ")
    case 5 : 
        print("¡Hasta Luego!")
    case _:
        print("Opción no Válida")
