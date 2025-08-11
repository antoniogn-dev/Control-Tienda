from tkinter import *
from customtkinter import *
from tkcalendar import Calendar
from util.generic import centrar_ventana
from app.controlador import Controlador_Productos
from config import *
from tkinter import ttk
from PIL import Image, ImageTk
from datetime import datetime

import tkinter as tk
import customtkinter as ctk
import re
import os

def validate_numeric_input(P, cant):
    max_digits = int(cant)  # cambia este valor si quieres otro límite
    if P.isdigit() and len(P) <= max_digits:
        return True
    elif P == "":
        return True  # permitir borrar
    else:
        return False
    
def validar_textos(texto, num):
    if texto == "":
        return True
    if len(texto) > int(num): 
        return False
    try:
        str(texto)
        return True
    except ValueError:
        return False
    
def nombrar_mes_ano(nueva_fecha):

    meses = {
        "January": "Enero", 
        "February": "Febrero", 
        "March": "Marzo",
        "April": "Abril", 
        "May": "Mayo", 
        "June": "Junio",
        "July": "Julio", 
        "August": "Agosto", 
        "September": "Septiembre",
        "October": "Octubre", 
        "November": "Noviembre", 
        "December": "Diciembre"
    }

    fecha = datetime.strptime(nueva_fecha, "%Y-%m-%d").date()

    mes_ingles = fecha.strftime("%B")  # Esto devuelve el mes en texto (en inglés por defecto)
    año = fecha.year  # Esto devuelve el año como número
    mes = meses[mes_ingles]

    return mes, año


def validar_textos_sin_espacios(texto, num):
    # Permitir vacío si quieres (o cámbialo a False si no permites vacío)
    if texto == "":
        return True

    # Verificar espacios en blanco
    if " " in texto:
        return False  # Prohíbe espacios en blanco

    # Controlar longitud máxima
    if len(texto) > int(num):
        return False

    return True

    
def validar_correo(texto):
    email = texto
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    if re.match(pattern, email):
        return True
    else:
        return False
    

def validar_numero_decimales(new_value):
    """
    Valida la entrada del usuario:
    - Solo números y un punto decimal.
    - Hasta 6 dígitos antes del punto.
    - Hasta 2 dígitos después del punto.
    """
    if new_value == "":
        return True  # permitir borrar

    try:
        float(new_value)  # valida que es un número
        if new_value.count('.') > 1:
            return False  # solo un punto decimal permitido

        # Separa la parte entera y decimal
        parts = new_value.split('.')
        integer_part = parts[0]
        if len(integer_part) > 6:
            return False  # límite de 6 dígitos enteros

        if len(parts) == 2:
            decimal_part = parts[1]
            if len(decimal_part) > 2:
                return False  # límite de 2 dígitos decimales

        return True  # pasa todas las validaciones
    except ValueError:
        return False
        

def limitar_entry_mayusculas_con_espacios(entry_widget, max_chars):
    def on_key_release(event):
        texto = entry_widget.get().upper()
        # Solo dejar letras mayúsculas, espacios, ñ, Ñ, guion y numeral
        texto_filtrado = re.sub(r"[^A-Z0-9 ñÑ\-#.]", "", texto)
        # Limitar caracteres
        texto_final = texto_filtrado[:max_chars]
        # Reemplazar contenido
        current = entry_widget.get()
        if current != texto_final:
            entry_widget.delete(0, tk.END)
            entry_widget.insert(0, texto_final)

    entry_widget.bind("<KeyRelease>", on_key_release)



def validar_documento(entry_widget, max_length):
    def on_key_release(event):
        contenido = entry_widget.get()
        # Convertir a mayúsculas y filtrar caracteres válidos
        nuevo_contenido = ''.join([c.upper() for c in contenido if c.isalnum() or c == '-'])
        # Limitar la longitud
        if len(nuevo_contenido) > max_length:
            nuevo_contenido = nuevo_contenido[:max_length]
        # Evitar bucle infinito: actualizar solo si cambia el contenido
        if nuevo_contenido != contenido:
            entry_widget.delete(0, "end")
            entry_widget.insert(0, nuevo_contenido)
    entry_widget.bind("<KeyRelease>", on_key_release)


def abrir_calendario(app, fecha):
    # Crear ventana secundaria
    top = ctk.CTkToplevel(app)
    top.title("Calendario")
    top.geometry(centrar_ventana(top, 300, 300))
    top.iconbitmap(os.path.join("asset", "logo.ico"))

    # Forzar al frente
    top.lift()
    top.focus_force()
    top.grab_set()  # Opcional: impide interactuar con la ventana principal hasta cerrar esta

    # Frame del calendario
    frame_cal = tk.Frame(top, bg="#2b2b2b")
    frame_cal.pack(fill="both", expand=True, padx=10, pady=10)

    # Calendario
    calendar = Calendar(
        frame_cal,
        selectmode="day",
        date_pattern="yyyy-mm-dd",
        background="#2b2b2b",
        disabledbackground="#444",
        bordercolor="#444",
        headersbackground="#444",
        normalbackground="#333",
        foreground="white",
        normalforeground="white",
        headersforeground="white",
        weekendbackground="#2b2b2b",
        weekendforeground="#ccc",
        selectbackground="#1f6aa5",
        selectforeground="white"
    )
    calendar.pack(pady=10)

    def seleccionar_fecha():
        fecha.set(calendar.selection_get())
        top.destroy()

    ctk.CTkButton(top, text="Seleccionar", command=seleccionar_fecha).pack(pady=5)


def buscar_producto(app, sku, descripcion, talla, imagen, opcion, control, cantidad, precio, total):
    # Crear ventana secundaria
    ventana = ctk.CTkToplevel(app)
    ventana.title("Buscar Producto")
    ventana.iconbitmap(os.path.join("asset", "logo.ico"))
    ventana.geometry(centrar_ventana(ventana, 900, 370))
    ventana.configure(fg_color="#000000")

    # Forzar al frente
    ventana.lift()
    ventana.focus_force()
    ventana.grab_set()  # Opcional: impide interactuar con la ventana principal hasta cerrar esta

    sku_buscar = StringVar()
    descripcion_buscar = StringVar()
    talla_buscar = StringVar()
    imagen_buscar = StringVar()
    buscar_desc = StringVar()

    img_seleccionar = CTkImage(light_image=Image.open(os.path.join("asset", "seleccionar.png")), 
                                    dark_image=Image.open(os.path.join("asset", "seleccionar.png")), 
                                    size=(20, 20))


    def actualizar_registros():

        for registro in my_tree_buscar.get_children():
            my_tree_buscar.delete(registro)

        data = []
        for ele in Controlador_Productos.consultar():
            elemento = ele.split(",")
            data.append(elemento)

        for ref, record in enumerate(data):
            color = ("evenrow",) if ref % 2 else ("oddrow",)
            my_tree_buscar.insert(parent="", index=ref, iid=ref, text="", tags=color, values=(record[0], record[1], record[2], record[3], record[6]))


    def seleccionar_treeview(event):
        seleccion = event.widget.selection()
        if seleccion:
            item = event.widget.item(seleccion[0], "values")
            if item:
                sku_buscar.set(item[0])
                descripcion_buscar.set(item[1])
                talla_buscar.set(item[2])
                imagen_buscar.set(item[4])


                tk_image = CTkImage(light_image=Image.open(imagen_buscar.get().strip()), size=(145, 165))
                lbl_image.configure(image=tk_image)

                btn_seleccionar.place(x=530, y=20)


    def filtrar_producto(event):
        if buscar_desc.get():
            
            for registro in my_tree_buscar.get_children():
                my_tree_buscar.delete(registro)

            data = []
            for ele in Controlador_Productos.buscar(buscar_desc.get()):
                elemento = ele.split(",")
                data.append(elemento)

            for ref, record in enumerate(data):
                color = ("evenrow",) if ref % 2 else ("oddrow",)
                my_tree_buscar.insert(parent="", index=ref, iid=ref, text="", tags=color, values=(record[0], record[1], record[2], record[3], record[6]))
                


    def seleccionar_producto():
        if opcion:
            sku.set(sku_buscar.get())
            descripcion.set(descripcion_buscar.get())
            talla.set(talla_buscar.get())
            imagen.set(imagen_buscar.get())
            cantidad.set("")
            precio.set("")
            total.set("")

            control.configure(state=NORMAL, fg_color=COLOR_COMBO_FONDO)
            control.focus()

            ventana.destroy()




    panel_buscar = LabelFrame(master=ventana,
                               text="Buscar Producto",
                               width=500,
                               height=60,
                               bg=COLOR_FONDO_CLIENTES,
                               fg=COLOR_BOTONE_AMBAR)
    panel_buscar.pack_propagate(False)
    panel_buscar.place(x=10, y=5)


    panel_tree_buscar = CTkFrame(master=ventana,
                               width=670,
                               height=280,
                               bg_color=COLOR_FONDO_CLIENTES,
                               fg_color=COLOR_BOTONE_AMBAR)
    panel_tree_buscar.pack_propagate(False)
    panel_tree_buscar.place(x=10, y=70)

    panel_buscar_imagen = LabelFrame(master=ventana,
                               text="Imagen",
                               width=180,
                               height=200,
                               bg=COLOR_FONDO_CLIENTES,
                               fg=COLOR_BOTONE_AMBAR)
    panel_buscar_imagen.pack_propagate(False)
    panel_buscar_imagen.place(x=700, y=60)

    txt_descripcion_buscar = CTkEntry(master=panel_buscar, 
                           bg_color=COLOR_COMBO_FONDO,
                           width=450,
                           textvariable=buscar_desc,
                           height=30)
                           #fg_color=COLOR_FONDO_CLIENTES)
    txt_descripcion_buscar.place(x=20, y=5)

    limitar_entry_mayusculas_con_espacios(txt_descripcion_buscar, 50)
    txt_descripcion_buscar.bind("<KeyRelease>", filtrar_producto)

    btn_seleccionar = CTkButton(master=ventana, 
                              text="SELECCIONAR", 
                              image=img_seleccionar,
                              bg_color=COLOR_FONDO_CLIENTES,
                              command=seleccionar_producto,
                              border_width=2,
                              width=140,
                              border_spacing=6,
                              hover_color=COLOR_BOTON_HOVER,
                              corner_radius=5,
                              border_color=COLOR_BOTON_VERDE, 
                              fg_color=COLOR_FONDO_CLIENTES)
    
    lbl_image = CTkLabel(master=panel_buscar_imagen, text="")
    lbl_image.pack(expand=True)

    tree_scroll = ttk.Scrollbar(panel_tree_buscar)
    tree_scroll.pack(side=RIGHT, fill=Y)

    my_tree_buscar = ttk.Treeview(panel_tree_buscar, show="headings", yscrollcommand=tree_scroll.set, height=150)

    #Definimos nuestras columnas del treeview
    my_tree_buscar["columns"] = ("SKU", "Descripcion", "Talla", "Categoria", "Imagen")
        
    #Formateamos las columnas
    my_tree_buscar.column("#0", width=0, stretch=NO)
    my_tree_buscar.column("SKU", anchor=CENTER, width=90)
    my_tree_buscar.column("Descripcion", anchor=W, width=365)
    my_tree_buscar.column("Talla", anchor=CENTER, width=65)
    my_tree_buscar.column("Categoria", anchor=CENTER, width=150)
    my_tree_buscar.column("Imagen", anchor=W, width=0)

    #Creamos los encabezados de las columnas
    my_tree_buscar.heading("#0", text="", anchor=CENTER)
    my_tree_buscar.heading("SKU", text="SKU", anchor=CENTER)
    my_tree_buscar.heading("Descripcion", text="Descripción", anchor=CENTER)
    my_tree_buscar.heading("Talla", text="Talla", anchor=CENTER)
    my_tree_buscar.heading("Categoria", text="Categoria", anchor=CENTER)
    my_tree_buscar.heading("Imagen", text="", anchor=CENTER)

    my_tree_buscar.pack(expand=True, fill=BOTH)

    my_tree_buscar.bind("<<TreeviewSelect>>", seleccionar_treeview)

    my_tree_buscar.tag_configure("oddrow", background="#ffffe0")
    my_tree_buscar.tag_configure("evenrow", background="#e9edc9")  

    actualizar_registros()


def buscar_producto_saldo(app, sku, descripcion, talla, imagen, opcion, control, cantidad, precio, total, saldo):
    # Crear ventana secundaria
    ventana = ctk.CTkToplevel(app)
    ventana.title("Buscar Saldos x Producto")
    ventana.iconbitmap(os.path.join("asset", "logo.ico"))
    ventana.geometry(centrar_ventana(ventana, 930, 370))
    ventana.configure(fg_color="#000000")

    # Forzar al frente
    ventana.lift()
    ventana.focus_force()
    ventana.grab_set()  # Opcional: impide interactuar con la ventana principal hasta cerrar esta

    sku_buscar = StringVar()
    descripcion_buscar = StringVar()
    talla_buscar = StringVar()
    imagen_buscar = StringVar()
    buscar_precio = StringVar()
    buscar_sku = StringVar()
    buscar_saldo = StringVar()

    img_seleccionar = CTkImage(light_image=Image.open(os.path.join("asset", "seleccionar.png")), 
                                    dark_image=Image.open(os.path.join("asset", "seleccionar.png")), 
                                    size=(20, 20))


    def actualizar_registros():

        for registro in my_tree_buscar.get_children():
            my_tree_buscar.delete(registro)

        data = []
        for ele in Controlador_Productos.consultar_saldos():
            elemento = ele.split(",")
            data.append(elemento)

        for ref, record in enumerate(data):
            color = ("evenrow",) if ref % 2 else ("oddrow",)
            my_tree_buscar.insert(parent="", index=ref, iid=ref, text="", tags=color, values=(record[0], record[1], record[2], record[9], record[4], record[5], record[6]))


    def seleccionar_treeview(event):
        seleccion = event.widget.selection()
        if seleccion:
            item = event.widget.item(seleccion[0], "values")
            if item:
                sku_buscar.set(item[0])
                descripcion_buscar.set(item[1])
                talla_buscar.set(item[2])
                buscar_saldo.set(item[3])
                buscar_precio.set(item[4])
                imagen_buscar.set(item[6])


                tk_image = CTkImage(light_image=Image.open(imagen_buscar.get().strip()), size=(145, 165))
                lbl_image.configure(image=tk_image)

                btn_seleccionar.place(x=180, y=20)


    def filtrar_producto(event):
        if buscar_sku.get():
            
            for registro in my_tree_buscar.get_children():
                my_tree_buscar.delete(registro)

            data = []
            for ele in Controlador_Productos.buscar_producto_saldo(buscar_sku.get()):
                elemento = ele.split(",")
                data.append(elemento)

            for ref, record in enumerate(data):
                color = ("evenrow",) if ref % 2 else ("oddrow",)
                my_tree_buscar.insert(parent="", index=ref, iid=ref, text="", tags=color, values=(record[0], record[1], record[2], record[9], record[4], record[5], record[6]))
                


    def seleccionar_producto():
        if opcion:
            sku.set(sku_buscar.get())
            descripcion.set(descripcion_buscar.get())
            talla.set(talla_buscar.get())
            imagen.set(imagen_buscar.get())
            saldo.set(buscar_saldo.get())
            precio.set(buscar_precio.get())
            cantidad.set("")
            total.set("")

            control.configure(state=NORMAL, fg_color=COLOR_COMBO_FONDO)
            control.focus()

            ventana.destroy()


    panel_buscar = LabelFrame(master=ventana,
                               text="Buscar Sku",
                               width=150,
                               height=60,
                               bg=COLOR_FONDO_CLIENTES,
                               fg=COLOR_BOTONE_AMBAR)
    panel_buscar.pack_propagate(False)
    panel_buscar.place(x=10, y=5)


    panel_tree_buscar = CTkFrame(master=ventana,
                               width=700,
                               height=280,
                               bg_color=COLOR_FONDO_CLIENTES,
                               fg_color=COLOR_BOTONE_AMBAR)
    panel_tree_buscar.pack_propagate(False)
    panel_tree_buscar.place(x=10, y=70)

    panel_buscar_imagen = LabelFrame(master=ventana,
                               text="Imagen",
                               width=180,
                               height=200,
                               bg=COLOR_FONDO_CLIENTES,
                               fg=COLOR_BOTONE_AMBAR)
    panel_buscar_imagen.pack_propagate(False)
    panel_buscar_imagen.place(x=730, y=60)

    txt_sku_buscar = CTkEntry(master=panel_buscar, 
                           bg_color=COLOR_COMBO_FONDO,
                           width=100,
                           textvariable=buscar_sku,
                           height=30)
                           #fg_color=COLOR_FONDO_CLIENTES)
    txt_sku_buscar.place(x=20, y=5)

    limitar_entry_mayusculas_con_espacios(txt_sku_buscar, 50)
    txt_sku_buscar.bind("<KeyRelease>", filtrar_producto)

    btn_seleccionar = CTkButton(master=ventana, 
                              text="SELECCIONAR", 
                              image=img_seleccionar,
                              bg_color=COLOR_FONDO_CLIENTES,
                              command=seleccionar_producto,
                              border_width=2,
                              width=140,
                              border_spacing=6,
                              hover_color=COLOR_BOTON_HOVER,
                              corner_radius=5,
                              border_color=COLOR_BOTON_VERDE, 
                              fg_color=COLOR_FONDO_CLIENTES)
    
    lbl_image = CTkLabel(master=panel_buscar_imagen, text="")
    lbl_image.pack(expand=True)

    tree_scroll = ttk.Scrollbar(panel_tree_buscar)
    tree_scroll.pack(side=RIGHT, fill=Y)

    my_tree_buscar = ttk.Treeview(panel_tree_buscar, show="headings", yscrollcommand=tree_scroll.set, height=150)

    #Definimos nuestras columnas del treeview
    my_tree_buscar["columns"] = ("SKU", "Descripcion", "Talla", "Saldo", "Precio", "Ubicacion", "Imagen")
        
    #Formateamos las columnas
    my_tree_buscar.column("#0", width=0, stretch=NO)
    my_tree_buscar.column("SKU", anchor=CENTER, width=90)
    my_tree_buscar.column("Descripcion", anchor=W, width=365)
    my_tree_buscar.column("Talla", anchor=CENTER, width=65)
    my_tree_buscar.column("Saldo", anchor=CENTER, width=80)
    my_tree_buscar.column("Precio", anchor=CENTER, width=80)
    my_tree_buscar.column("Ubicacion", anchor=CENTER, width=100)
    my_tree_buscar.column("Imagen", anchor=W, width=0)

    #Creamos los encabezados de las columnas
    my_tree_buscar.heading("#0", text="", anchor=CENTER)
    my_tree_buscar.heading("SKU", text="SKU", anchor=CENTER)
    my_tree_buscar.heading("Descripcion", text="Descripción", anchor=CENTER)
    my_tree_buscar.heading("Talla", text="Talla", anchor=CENTER)
    my_tree_buscar.heading("Saldo", text="Cant_Saldo", anchor=CENTER)
    my_tree_buscar.heading("Precio", text="Precio S/.", anchor=CENTER)
    my_tree_buscar.heading("Ubicacion", text="Ubicación", anchor=CENTER)
    my_tree_buscar.heading("Imagen", text="", anchor=CENTER)

    my_tree_buscar.pack(expand=True, fill=BOTH)

    my_tree_buscar.bind("<<TreeviewSelect>>", seleccionar_treeview)

    my_tree_buscar.tag_configure("oddrow", background="#ffffe0")
    my_tree_buscar.tag_configure("evenrow", background="#e9edc9")  

    actualizar_registros()