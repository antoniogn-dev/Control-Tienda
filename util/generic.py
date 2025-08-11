from customtkinter import CTkImage
from PIL import ImageTk, Image
import os

def leer_imagen(path, size):
    return CTkImage(light_image=Image.open(path), dark_image=Image.open(path), size=size)


def centrar_ventana(ventana, aplicacion_ancho, aplicacion_alto):
    pantalla_ancho = ventana.winfo_screenwidth()
    pantalla_alto = ventana.winfo_screenheight()
    
    x = int((pantalla_ancho / 2) - (aplicacion_ancho / 2))
    y = int((pantalla_alto / 2) - (aplicacion_alto / 2))

    return f"{aplicacion_ancho}x{aplicacion_alto}+{x}+{y}"


def crear_carpeta_si_no_existe(ruta, nombre_carpeta):
    ruta_completa = os.path.join(ruta, nombre_carpeta)

    if not os.path.exists(ruta_completa):
        os.makedirs(ruta_completa)
        return True, f"Se ha creado la carpeta'{nombre_carpeta}' en '{ruta}'"
    else:
        return False, f"La carpeta '{nombre_carpeta}' ya existe en '{ruta}'"