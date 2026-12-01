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
       nombre.append(input("Ingresa tu nombre: "))
       apellido.append(input("Ingresa tu apellido: "))
       edad.append(input("Ingresa tu edad: "))
       fechaDeNacimiento.append(input("Ingresa tu fecha de nacimiento: "))
       correo.append(input("Ingresa tu correo: "))
       contrasena.append(input("Ingresa tu contraseña: "))
       confirmarContrasena.append(input("Confirma tu contraseña: "))
       print("Usuario registrado exitosamente, con el ID: " + str(len(nombre) - 1))

    case 2 : 
        print("Lista de uruarios registrados")
        for i in range(len(name)):
                print("Id:-", i," Con el nombre: ", nombre[i], " con el apellido: ", apellido[i], " Con la edad de: ", edad[i])
    case 3 : 
        index = int(input("Ingresa el índice del usuario a borrar (empexzando desde 0): "))
    case 4 : 
        print("Lista de uruarios registrados:")
    case 5 : 
        print("Saliendo del sistema...")
        break
    case _:
        print("Opción no Válida. Porfavor, selecciona una opcion correcta.")