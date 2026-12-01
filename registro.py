from superbase import create_client, Client 

# 1. Credenciales de conexión (sustituir con las de tu proyecto)
URL = "https://ejrtracpfqvvdnlxcvtu.supabase.co"
KEY = "sb_publishable_J4HWa3wW0q_iZKD5LoBZbQ_bO4S-PZ4"

superbase: Client = create_client(URL, KEY)

print("=== SISTEMA DE REGISTRO DE USUARIOS")
correo = input("Ingresa tu correo electrónico: ")
contrasena = input("Crea una contraseña (mínimo 6 caracteres): ")

# 2. Registro y envío automático de correo de verificación
try:
    respuesta = supabase.auth.sing_up({
        "email": coreo,
        "password": contrasena
    })
    print("/n¡Registro exitoso!")
    print("se ha enviado un correo de verificacion a:", correo)
    print("revisa tu bandeja de entrada o carpeta de spam.")
except Exception as error:
    print("/nOcurrio un error al registrar:",error)