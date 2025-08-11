from tkinter import *
from customtkinter import *
from PIL import Image, ImageTk
from util.generic import centrar_ventana
from config import *
from layout.Form_login import Ventana_Login
from layout.Form_Productos import Ventana_Productos
from layout.Form_Clientes import Ventana_Clientes_Proveedores
from layout.Form_Configuracion import Ventana_Configuraciones
from layout.Form_Compras import Ventana_Compras
from layout.Form_Ventas import Ventana_Ventas

import os


class Aplicacion_Principal(CTk):

    def __init__(self):
        super().__init__()
        self.geometry(centrar_ventana(self, 1560, 700))
        self.iconbitmap(os.path.join("asset", "logo.ico"))
        self.resizable(False, False)
        self.title("Control de Tienda")

        #self.password()

        self.paneles()
        self.imagenes_formulario()
        self.crear_widgets()

        
    
    def password(self):
        self.withdraw()
        ventana_secundaria = Ventana_Login(self)
        ventana_secundaria.grab_set()


    def imagenes_formulario(self):

        self.imagen = ImageTk.PhotoImage(Image.open(os.path.join("asset", "logo.png")).resize((18, 18)))
    
        self.img_dashboard = CTkImage(light_image=Image.open(os.path.join("asset", "tablero.png")), dark_image=Image.open(os.path.join("asset", "tablero.png")), size=(30, 30))

        self.img_producto = CTkImage(light_image=Image.open(os.path.join("asset", "producto.png")), dark_image=Image.open(os.path.join("asset", "producto.png")), size=(30, 30))

        self.img_cliente = CTkImage(light_image=Image.open(os.path.join("asset", "cliente.png")), dark_image=Image.open(os.path.join("asset", "cliente.png")), size=(30, 30))

        self.img_compras = CTkImage(light_image=Image.open(os.path.join("asset", "compras.png")), dark_image=Image.open(os.path.join("asset", "compras.png")), size=(30, 30))

        self.img_ventas = CTkImage(light_image=Image.open(os.path.join("asset", "ventas.png")), dark_image=Image.open(os.path.join("asset", "ventas.png")), size=(30, 30))

        self.img_tablas = CTkImage(light_image=Image.open(os.path.join("asset", "database.png")), dark_image=Image.open(os.path.join("asset", "database.png")), size=(30, 30))

        self.img_almacen = CTkImage(light_image=Image.open(os.path.join("asset", "almacen.png")), dark_image=Image.open(os.path.join("asset", "almacen.png")), size=(30, 30))



    def paneles(self):

        self.menu_lateral = Frame(master=self, 
                                  bg=COLOR_MENU_LATERAL, 
                                  relief="sunken",            # Estilo del borde (usa "solid" para línea continua)
                                  highlightbackground="#1E201E", # Color del borde exterior (útil si bd no colorea)
                                  highlightthickness=1, 
                                  width=80)
        self.menu_lateral.pack(side=LEFT, fill=Y)

        self.cuerpo_principal = Frame(master=self, 
                                      bg=COLOR_CUERPO_PRINCIPAL,
                                      highlightbackground="#1E201E", # Color del borde exterior (útil si bd no colorea)
                                      highlightthickness=1, 
                                      width=400)
        self.cuerpo_principal.pack(side=RIGHT, fill=BOTH, expand=True)


    def crear_widgets(self):

        self.btn_dashboard = CTkButton(self.menu_lateral, 
                                 text="Dashboard",
                                 image=self.img_dashboard,
                                 font=("Arial", 14),
                                 width=150,
                                 anchor=W, 
                                 hover_color=COLOR_HOVER_MENU,
                                 bg_color="transparent",
                                 fg_color="transparent",
                                 corner_radius=0)
        self.btn_dashboard.pack(side=TOP, anchor=W, pady=(30,10), padx=(10,0))

        self.btn_productos = CTkButton(self.menu_lateral, 
                                 text="Productos",
                                 image=self.img_producto,
                                 command=self.call_productos,
                                 font=("Arial", 14),
                                 width=150,
                                 anchor=W, 
                                 hover_color=COLOR_HOVER_MENU,
                                 bg_color="transparent",
                                 fg_color="transparent",
                                 corner_radius=0)
        self.btn_productos.pack(side=TOP, anchor=W, pady=5, padx=(10,0))

        self.btn_clientes = CTkButton(self.menu_lateral, 
                                 text="Clientes",
                                 image=self.img_cliente, 
                                 command=self.call_clientes,
                                 font=("Arial", 14), 
                                 anchor=W, 
                                 hover_color=COLOR_HOVER_MENU,
                                 width=150,
                                 bg_color="transparent",
                                 fg_color="transparent",
                                 corner_radius=0)
        self.btn_clientes.pack(side=TOP, anchor=W, pady=5, padx=(10,0))

        self.btn_compras = CTkButton(self.menu_lateral, 
                                 text="Compras",
                                 image=self.img_compras,
                                 command=self.call_compras,
                                 font=("Arial", 14), 
                                 anchor=W, 
                                 hover_color=COLOR_HOVER_MENU,
                                 width=150,
                                 bg_color="transparent",
                                 fg_color="transparent",
                                 corner_radius=0)
        self.btn_compras.pack(side=TOP, pady=5, padx=(10,0))

        self.btn_ventas = CTkButton(self.menu_lateral, 
                                 text="Ventas",
                                 image=self.img_ventas, 
                                 command=self.call_ventas,
                                 font=("Arial", 14),
                                 anchor=W, 
                                 width=150,
                                 hover_color=COLOR_HOVER_MENU,
                                 bg_color="transparent",
                                 fg_color="transparent",
                                 corner_radius=0)
        self.btn_ventas.pack(side=TOP, pady=5, padx=(10,0))

        self.btn_almacen = CTkButton(self.menu_lateral, 
                                 text="Almacen",
                                 image=self.img_almacen, 
                                 font=("Arial", 14),
                                 anchor=W, 
                                 width=150,
                                 hover_color=COLOR_HOVER_MENU,
                                 bg_color="transparent",
                                 fg_color="transparent",
                                 corner_radius=0)
        self.btn_almacen.pack(side=TOP, pady=5, padx=(10,0))


        self.btn_tablas = CTkButton(self.menu_lateral, 
                                 text="Configuración",
                                 image=self.img_tablas, 
                                 command=self.call_configuraciones,
                                 font=("Arial", 14),
                                 anchor=W, 
                                 width=150,
                                 hover_color=COLOR_HOVER_MENU,
                                 bg_color="transparent",
                                 fg_color="transparent",
                                 corner_radius=0)
        self.btn_tablas.pack(side=TOP, pady=5, padx=(10,0))


    def call_productos(self):
        self.limpiar_panel(self.cuerpo_principal)
        Ventana_Productos(self.cuerpo_principal)

    def call_clientes(self):
        self.limpiar_panel(self.cuerpo_principal)
        Ventana_Clientes_Proveedores(self.cuerpo_principal)

    def call_compras(self):
        self.limpiar_panel(self.cuerpo_principal)
        Ventana_Compras(self.cuerpo_principal, self)
    
    def call_ventas(self):
        self.limpiar_panel(self.cuerpo_principal)
        Ventana_Ventas(self.cuerpo_principal, self)

    def call_configuraciones(self):
        self.limpiar_panel(self.cuerpo_principal)
        Ventana_Configuraciones(self.cuerpo_principal)


    def limpiar_panel(self, panel):
        
        for widget in panel.winfo_children():
            widget.destroy()

 

if __name__ == "__main__":
    app = Aplicacion_Principal()
    app.mainloop()