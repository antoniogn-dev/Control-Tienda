from customtkinter import * 
from tkinter import *
from tkinter import messagebox
from datetime import datetime
from tkinter import ttk
from util.formatos import validar_documento, abrir_calendario, validate_numeric_input, buscar_producto_saldo, nombrar_mes_ano, validar_numero_decimales, limitar_entry_mayusculas_con_espacios
from app.controlador import Controlador_Tipos, Controlador_Ventas, Controlador_Clientes, Controlador_Movimientos, Controlador_Productos
from config import *
from PIL import Image

import os


class Ventana_Ventas:
    def __init__(self, panel, app):

        self.panel_principal = panel
        self.app = app

        self.variables()
        self.imagenes()
        self.crear_panel()
        self.crear_controles()

    def variables(self):
        self.documento = StringVar()
        self.numero_venta = StringVar()
        self.numero_documento = StringVar()
        self.tipo_documento = StringVar()
        self.tipo = StringVar()
        self.fecha = StringVar()
        self.dni = StringVar()
        self.nombre = StringVar()
        self.celular = StringVar()
        self.direccion = StringVar()
        self.sku = StringVar()
        self.descripcion = StringVar()
        self.talla = StringVar()
        self.cantidad = StringVar()
        self.saldo = StringVar()
        self.total_parcial = StringVar()
        self.total = StringVar(value="0.00")
        self.sub_total = StringVar()
        self.igv = StringVar()
        self.imagen = StringVar()
        self.ruta = StringVar()
        self.precio = StringVar()
        self.mes = StringVar()
        self.ano = StringVar()
        self.item = StringVar()

        self.dato = []
        self.verifica_sku = []


    def imagenes(self):

        self.img_nuevo = CTkImage(light_image=Image.open(os.path.join("asset", "nuevo.png")), 
                                  dark_image=Image.open(os.path.join("asset", "nuevo.png")), 
                                  size=(15, 15))

        self.img_guardar = CTkImage(light_image=Image.open(os.path.join("asset", "guardar.png")), 
                                    dark_image=Image.open(os.path.join("asset", "guardar.png")), 
                                    size=(15, 15))

        self.img_modificar = CTkImage(light_image=Image.open(os.path.join("asset", "modificar.png")), 
                                      dark_image=Image.open(os.path.join("asset", "modificar.png")), 
                                      size=(15, 15))

        self.img_eliminar = CTkImage(light_image=Image.open(os.path.join("asset", "eliminar.png")), 
                                     dark_image=Image.open(os.path.join("asset", "eliminar.png")), 
                                     size=(15, 15))
        
        self.img_buscar = CTkImage(light_image=Image.open(os.path.join("asset", "lupa.png")), 
                                     dark_image=Image.open(os.path.join("asset", "lupa.png")), 
                                     size=(18, 18))
        
        self.img_calendario = CTkImage(light_image=Image.open(os.path.join("asset", "calendario.png")), 
                                     dark_image=Image.open(os.path.join("asset", "calendario.png")), 
                                     size=(18, 18))
        
        self.img_aceptar = CTkImage(light_image=Image.open(os.path.join("asset", "aceptar.png")), 
                                     dark_image=Image.open(os.path.join("asset", "aceptar.png")), 
                                     size=(18, 18))
        
        self.img_cancelar = CTkImage(light_image=Image.open(os.path.join("asset", "cancelar.png")), 
                                     dark_image=Image.open(os.path.join("asset", "cancelar.png")), 
                                     size=(18, 18))
        
    
    def crear_panel(self):

        self.panel_ventas = Frame(master=self.panel_principal, 
                                    width=900,
                                    height=400,
                                    bg=COLOR_FONDO_CLIENTES)
        self.panel_ventas.pack(fill=BOTH, expand=True)

        self.panel_datos = LabelFrame(master=self.panel_ventas, 
                               width=620,
                               height=130,
                               bg=COLOR_FONDO_CLIENTES,
                               fg=COLOR_BOTONE_AMBAR)
        self.panel_datos.place(x=20, y=60)

        self.panel_documentos = LabelFrame(master=self.panel_datos,
                                        text="Tipo Documento",
                                        height=45,
                                        width=265,
                                        bg=COLOR_FONDO_CLIENTES,
                                        fg=COLOR_BOTONE_AMBAR)
        #self.panel_botones.pack_propagate(False)
        self.panel_documentos.place(x=335, y=10)

        self.panel_cliente = LabelFrame(master=self.panel_ventas,
                               text="Datos cliente",  
                               width=620,
                               height=135,
                               bg=COLOR_FONDO_CLIENTES,
                               fg=COLOR_BOTONE_AMBAR)
        self.panel_cliente.place(x=20, y=200)

        self.panel_facturas = CTkFrame(master=self.panel_ventas, 
                               width=720,
                               height=275,
                               bg_color=COLOR_FONDO_CLIENTES,
                               fg_color=COLOR_BOTONE_AMBAR)
        self.panel_facturas.pack_propagate(False)
        self.panel_facturas.place(x=660, y=60)

        self.panel_detalle = LabelFrame(master=self.panel_ventas,
                               text="Detalle documento",  
                               width=1000,
                               height=315,
                               bg=COLOR_FONDO_CLIENTES,
                               fg=COLOR_BOTONE_AMBAR)
        self.panel_detalle.place(x=20, y=350)

        self.panel_imagen_ventas = LabelFrame(master=self.panel_detalle,
                               text="Imagen",
                               width=180,
                               height=200,
                               bg=COLOR_FONDO_CLIENTES,
                               fg=COLOR_BOTONE_AMBAR)
        self.panel_imagen_ventas.pack_propagate(False)
        self.panel_imagen_ventas.place(x=800, y=50)

        self.panel_tree_venta = CTkFrame(master=self.panel_detalle,
                               width=770,
                               height=150,
                               bg_color=COLOR_FONDO_CLIENTES,
                               fg_color=COLOR_BOTONE_AMBAR)
        self.panel_tree_venta.pack_propagate(False)
        self.panel_tree_venta.place(x=10, y=50)

        

    

    def crear_controles(self):

        titulo = CTkLabel(master=self.panel_datos, 
                 text="VENTAS",
                 font=("Roboto", 30, "bold"),
                 text_color=COLOR_BOTONE_AMBAR)
        titulo.place(y=10, x=20)

        # Configuracion de los botones

        self.btn_nuevo = CTkButton(master=self.panel_ventas, 
                              text="NUEVO", 
                              command=self.iniciar_controles,
                              image=self.img_nuevo,
                              bg_color=COLOR_FONDO_CLIENTES,
                              border_width=1,
                              height=35,
                              width=130,
                              border_spacing=6,
                              hover_color=COLOR_BOTON_HOVER,
                              corner_radius=5,
                              border_color=COLOR_BOTON_BLANCO, 
                              fg_color=COLOR_FONDO_CLIENTES)
        self.btn_nuevo.place(y=15, x=20) 


        self.btn_guardar = CTkButton(master=self.panel_ventas, 
                              text="GUARDAR", 
                              image=self.img_guardar,
                              bg_color=COLOR_FONDO_CLIENTES,
                              command=self.guardar_venta,
                              border_width=2,
                              height=35,
                              width=130,
                              border_spacing=6,
                              hover_color=COLOR_BOTON_HOVER,
                              corner_radius=5,
                              border_color=COLOR_BOTON_VERDE, 
                              fg_color=COLOR_FONDO_CLIENTES)

        self.btn_borrar = CTkButton(master=self.panel_ventas, 
                              text="ELIMINAR",
                              image=self.img_eliminar,
                              bg_color=COLOR_FONDO_CLIENTES,
                              #command=self.borrar_documento,
                              border_width=2,
                              height=35,
                              width=130,
                              border_spacing=6,
                              hover_color=COLOR_BOTON_HOVER,
                              corner_radius=5,
                              border_color=COLOR_BOTON_ROJO, 
                              fg_color=COLOR_FONDO_CLIENTES)

        # WIDGETS DE DATOS

        self.rdb_libre = CTkRadioButton(master=self.panel_documentos, 
                                          text="LIBRE", 
                                          variable=self.documento,
                                          command=self.buscar_numero,
                                          value="LIBRE",
                                          radiobutton_height=14,
                                          state=DISABLED,
                                          font=("Roboto", 12),
                                          radiobutton_width=14,
                                          hover=True,
                                          corner_radius=0,
                                          width=100,
                                          text_color=COLOR_BOTONE_AMBAR,
                                          fg_color="grey")
        self.rdb_libre.place(y=1, x=20)

        self.rdb_factura = CTkRadioButton(master=self.panel_documentos, 
                                          text="FACTURA", 
                                          variable=self.documento,
                                          command=self.buscar_numero,
                                          value="FACTURA",
                                          radiobutton_height=14,
                                          state=DISABLED,
                                          font=("Roboto", 12),
                                          radiobutton_width=14,
                                          hover=True,
                                          corner_radius=0,
                                          width=100,
                                          text_color=COLOR_BOTONE_AMBAR,
                                          fg_color="grey")
        self.rdb_factura.place(y=1, x=90)

        self.rdb_boleta = CTkRadioButton(master=self.panel_documentos, 
                                          text="BOLETA", 
                                          variable=self.documento,
                                          command=self.buscar_numero,
                                          value="BOLETA",
                                          radiobutton_height=14,
                                          state=DISABLED,
                                          radiobutton_width=14,
                                          font=("Roboto", 12),
                                          hover=True,
                                          corner_radius=0,
                                          width=50,
                                          text_color=COLOR_BOTONE_AMBAR,
                                          fg_color="grey")
        self.rdb_boleta.place(y=1, x=180)

        CTkLabel(master=self.panel_datos, text="Venta N#.", font=("Roboto", 11, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=20, y=65)

        self.txt_venta = CTkEntry(master=self.panel_datos, 
                           bg_color=COLOR_FONDO_CLIENTES,
                           width=110,
                           textvariable=self.numero_venta,
                           text_color=COLOR_LETRA_CODIGO,
                           font=("Roboto", 14, "bold"),
                           state=DISABLED,
                           justify=CENTER,
                           height=25,
                           fg_color=COLOR_FONDO_CLIENTES)
        self.txt_venta.place(x=20, y=88)


        self.lbl_documento_numero = CTkLabel(master=self.panel_datos, text="Documento N#*", font=("Roboto", 11, "bold"), text_color=COLOR_BOTONE_AMBAR)
        self.lbl_documento_numero.place(x=150, y=65)

        self.txt_documento = CTkEntry(master=self.panel_datos, 
                           bg_color=COLOR_FONDO_CLIENTES,
                           width=140,
                           textvariable=self.numero_documento,
                           state=DISABLED,
                           height=25,
                           justify=LEFT,
                           fg_color=COLOR_FONDO_CLIENTES)
        self.txt_documento.place(x=150, y=88)

        validar_documento(self.txt_documento, max_length=15)

        CTkLabel(master=self.panel_datos, text="Fecha*", font=("Roboto", 11, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=310, y=65)
      
        self.txt_fecha = CTkEntry(master=self.panel_datos, 
                           bg_color=COLOR_FONDO_CLIENTES,
                           width=110,
                           textvariable=self.fecha,
                           state=DISABLED,
                           font=("Roboto", 14, "bold"),
                           text_color=COLOR_LETRA_CODIGO,
                           height=25,
                           justify=CENTER,
                           fg_color=COLOR_FONDO_CLIENTES)
        self.txt_fecha.place(x=310, y=88)

        self.btn_calendario = CTkButton(master=self.panel_datos, 
                              text="",
                              image=self.img_calendario, 
                              command=lambda: abrir_calendario(self.app, self.fecha),
                              bg_color=COLOR_FONDO_CLIENTES,
                              border_width=1,
                              width=25,
                              state=DISABLED,
                              height=30,
                              border_spacing=2,
                              hover_color=COLOR_BOTON_HOVER,
                              corner_radius=5,
                              border_color="grey", 
                              fg_color=COLOR_FONDO_CLIENTES)
        self.btn_calendario.place(y=83, x=430) 


        # PANEL CLIENTES
        
        CTkLabel(master=self.panel_cliente, text="Ruc ó Dni*", font=("Roboto", 11, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=20, y=1)

        vcmd = (self.panel_cliente.register(validate_numeric_input), "%P", "11")
        
        self.txt_ruc = CTkEntry(master=self.panel_cliente, 
                           bg_color=COLOR_FONDO_CLIENTES,
                           width=100,
                           textvariable=self.dni,
                           state=DISABLED,
                           validate="key", 
                           validatecommand=vcmd,
                           height=25,
                           fg_color=COLOR_FONDO_CLIENTES)
        self.txt_ruc.place(x=20, y=24)

        self.txt_ruc.bind("<Return>", self.verificar_ruc)
        self.txt_ruc.bind("<FocusOut>", self.verificar_ruc)

        CTkLabel(master=self.panel_cliente, text="Razón Social*", font=("Roboto", 11, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=130, y=1)

        self.txt_nombre = CTkEntry(master=self.panel_cliente, 
                           bg_color=COLOR_FONDO_CLIENTES,
                           width=370,
                           state=DISABLED,
                           textvariable=self.nombre,
                           height=25,
                           fg_color=COLOR_FONDO_CLIENTES)
        self.txt_nombre.place(x=130, y=24)

        CTkLabel(master=self.panel_cliente, text="Celular*", font=("Roboto", 11, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=510, y=1)


        self.txt_celular = CTkEntry(master=self.panel_cliente, 
                           bg_color=COLOR_FONDO_CLIENTES,
                           state=DISABLED,
                           width=90,
                           textvariable=self.celular,
                           height=25,
                           fg_color=COLOR_FONDO_CLIENTES)
        self.txt_celular.place(x=510, y=24)

        CTkLabel(master=self.panel_cliente, text="Dirección*", font=("Roboto", 11, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=20, y=55)

        self.txt_direccion = CTkEntry(master=self.panel_cliente, 
                           bg_color=COLOR_FONDO_CLIENTES,
                           state=DISABLED,
                           width=580,
                           textvariable=self.direccion,
                           height=25,
                           fg_color=COLOR_FONDO_CLIENTES)
        self.txt_direccion.place(x=20, y=78)

        # === REPORTE DOCUMENTOS ===

        stylos = ttk.Style()
        stylos.theme_use("clam")
        stylos.configure("Treeview", background="#000000", foreground="#000000", fieldbackground="#000000")  #"#eafbea"
        stylos.configure("Treeview.Heading", background="#6f9a8d", foreground="#ffffff")

        tree_scroll_facturas = ttk.Scrollbar(self.panel_facturas)
        tree_scroll_facturas.pack(side=RIGHT, fill=Y)

        self.my_tree_facturas = ttk.Treeview(self.panel_facturas, show="headings", yscrollcommand=tree_scroll_facturas.set, height=150)

        #Definimos nuestras columnas del treeview
        self.my_tree_facturas["columns"] = ("Fecha", "Venta_N#", "Tipo", "Numero", "Razon_Social", "Total")
        
        #Formateamos las columnas
        self.my_tree_facturas.column("#0", width=0, stretch=NO)
        self.my_tree_facturas.column("Fecha", anchor=CENTER, width=70)
        self.my_tree_facturas.column("Venta_N#", anchor=CENTER, width=70)
        self.my_tree_facturas.column("Tipo", anchor=CENTER, width=70)
        self.my_tree_facturas.column("Numero", anchor=CENTER, width=90)
        self.my_tree_facturas.column("Razon_Social", anchor=W, width=280)
        self.my_tree_facturas.column("Total", anchor=E, width=70)

        #Creamos los encabezados de las columnas
        self.my_tree_facturas.heading("#0", text="", anchor=CENTER)
        self.my_tree_facturas.heading("Fecha", text="Fecha", anchor=CENTER)
        self.my_tree_facturas.heading("Venta_N#", text="Venta N#", anchor=CENTER)
        self.my_tree_facturas.heading("Tipo", text="Tipo", anchor=CENTER)
        self.my_tree_facturas.heading("Numero", text="N#", anchor=CENTER)
        self.my_tree_facturas.heading("Razon_Social", text="Razon Social", anchor=CENTER)
        self.my_tree_facturas.heading("Total", text="Total S/.", anchor=CENTER)

        self.my_tree_facturas.pack(expand=True, fill=BOTH)

        self.my_tree_facturas.bind("<<TreeviewSelect>>", self.seleccionar_treeview_facturas)

        self.my_tree_facturas.tag_configure("oddrow", background="#ffffe0")
        self.my_tree_facturas.tag_configure("evenrow", background="#e9edc9")  

        self.lbl_contador_facturas = CTkLabel(master=self.panel_ventas, text="Reg. 0", text_color=COLOR_BOTONE_AMBAR, font=("Roboto", 11, "bold"), height=20)
        self.lbl_contador_facturas.place(x=1310, y=335)

        self.actualizar_facturas()


        # === VENTAS ===
        
        CTkLabel(master=self.panel_detalle, text="SKU", font=("Roboto", 11, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=10, y=0)
        
        self.txt_sku_venta = CTkEntry(master=self.panel_detalle, 
                           bg_color=COLOR_FONDO_CLIENTES,
                           state=DISABLED,
                           width=90,
                           justify=CENTER,
                           textvariable=self.sku,
                           height=25,
                           fg_color=COLOR_FONDO_CLIENTES)
        self.txt_sku_venta.place(x=10, y=20)

        CTkLabel(master=self.panel_detalle, text="Descripción", font=("Roboto", 11, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=110, y=0)
        
        self.txt_descripcion_venta = CTkEntry(master=self.panel_detalle, 
                           bg_color=COLOR_FONDO_CLIENTES,
                           state=DISABLED,
                           width=350,
                           textvariable=self.descripcion,
                           height=25,
                           fg_color=COLOR_FONDO_CLIENTES)
        self.txt_descripcion_venta.place(x=110, y=20)

        CTkLabel(master=self.panel_detalle, text="Talla", font=("Roboto", 11, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=470, y=0)
        
        self.txt_talla_venta = CTkEntry(master=self.panel_detalle, 
                           bg_color=COLOR_FONDO_CLIENTES,
                           state=DISABLED,
                           width=60,
                           textvariable=self.talla,
                           height=25,
                           justify=CENTER,
                           fg_color=COLOR_FONDO_CLIENTES)
        self.txt_talla_venta.place(x=470, y=20)

        CTkLabel(master=self.panel_detalle, text="Cant.", font=("Roboto", 11, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=540, y=0)
        vcmd3 = (self.panel_detalle.register(validate_numeric_input), "%P", "8")
        
        self.txt_cantidad_venta = CTkEntry(master=self.panel_detalle, 
                           bg_color=COLOR_FONDO_CLIENTES,
                           state=DISABLED,
                           width=60,
                           validate="key", 
                           validatecommand=vcmd3,
                           textvariable=self.cantidad,
                           height=25,
                           justify=CENTER,
                           fg_color=COLOR_FONDO_CLIENTES)
        self.txt_cantidad_venta.place(x=540, y=20)

        self.txt_cantidad_venta.bind("<KeyRelease>", self.calcular_total)

        CTkLabel(master=self.panel_detalle, text="Precio", font=("Roboto", 11, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=610, y=0)
        vcmd3 = (self.panel_detalle.register(validar_numero_decimales), "%P")
        
        self.txt_precio_venta = CTkEntry(master=self.panel_detalle, 
                           bg_color=COLOR_FONDO_CLIENTES,
                           state=DISABLED,
                           width=60,
                           validate="key", 
                           validatecommand=vcmd3,
                           textvariable=self.precio,
                           height=25,
                           justify=CENTER,
                           fg_color=COLOR_FONDO_CLIENTES)
        self.txt_precio_venta.place(x=610, y=20)

        CTkLabel(master=self.panel_detalle, text="Total S/.", font=("Roboto", 11, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=680, y=0)
        
        self.txt_total_venta = CTkEntry(master=self.panel_detalle, 
                           bg_color=COLOR_FONDO_CLIENTES,
                           state=DISABLED,
                           width=80,
                           textvariable=self.total_parcial,
                           height=25,
                           text_color=COLOR_BOTON_VERDE,
                           justify=RIGHT,
                           fg_color=COLOR_FONDO_CLIENTES)
        self.txt_total_venta.place(x=680, y=20)

        self.lbl_image_ventas = CTkLabel(master=self.panel_imagen_ventas, text="")
        self.lbl_image_ventas.pack(expand=True)

        CTkLabel(master=self.panel_detalle, text="Sub_Total S/.", font=("Roboto", 11, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=590, y=205)

        CTkEntry(master=self.panel_detalle, 
                 bg_color=COLOR_FONDO_CLIENTES,
                 state=DISABLED,
                 width=90,
                 textvariable=self.sub_total,
                 height=25,
                 font=("Roboto", 12, "bold"),
                 justify=RIGHT,
                 fg_color=COLOR_FONDO_CLIENTES).place(x=680, y=205)

        CTkLabel(master=self.panel_detalle, text="IGV. 18% S/.", font=("Roboto", 11, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=590, y=235)

        CTkEntry(master=self.panel_detalle, 
                 bg_color=COLOR_FONDO_CLIENTES,
                 state=DISABLED,
                 width=90,
                 textvariable=self.igv,
                 font=("Roboto", 12, "bold"),
                 height=25,
                 justify=RIGHT,
                 fg_color=COLOR_FONDO_CLIENTES).place(x=680, y=235)

        CTkLabel(master=self.panel_detalle, text="Total S/.", font=("Roboto", 11, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=590, y=265)

        CTkEntry(master=self.panel_detalle, 
                 bg_color=COLOR_FONDO_CLIENTES,
                 state=DISABLED,
                 width=90,
                 textvariable=self.total,
                 font=("Roboto", 12, "bold"),
                 height=25,
                 justify=RIGHT,
                 fg_color=COLOR_FONDO_CLIENTES).place(x=680, y=265)


        self.btn_buscar_venta = CTkButton(master=self.panel_detalle,
                                    image=self.img_buscar,
                                    command=lambda: buscar_producto_saldo(self.app, self.sku, self.descripcion, self.talla, self.imagen, True, self.txt_cantidad_venta, self.cantidad, self.precio, self.total_parcial, self.saldo),
                                    state=DISABLED,
                                    text="",
                                    width=20,
                                    height=30,
                                    hover_color=COLOR_BOTON_HOVER,
                                    border_color="grey",
                                    border_width=1,
                                    fg_color=COLOR_FONDO_CLIENTES)
        self.btn_buscar_venta.place(x=770, y=14)

        self.btn_insertar_venta = CTkButton(master=self.panel_detalle,
                                    image=self.img_aceptar,
                                    command=self.insertar_venta_producto,
                                    state=DISABLED,
                                    text="",
                                    width=20,
                                    height=30,
                                    hover_color=COLOR_BOTON_HOVER,
                                    border_color="grey",
                                    border_width=1,
                                    fg_color=COLOR_FONDO_CLIENTES)
        self.btn_insertar_venta.place(x=900, y=14)

        self.btn_cancelar_venta = CTkButton(master=self.panel_detalle,
                                    image=self.img_cancelar,
                                    command=self.eliminar_producto_venta,
                                    state=DISABLED,
                                    text="",
                                    width=20,
                                    height=30,
                                    hover_color=COLOR_BOTON_HOVER,
                                    border_color="grey",
                                    border_width=1,
                                    fg_color=COLOR_FONDO_CLIENTES)
        self.btn_cancelar_venta.place(x=945, y=14)


        tree_scroll_venta = ttk.Scrollbar(self.panel_tree_venta)
        tree_scroll_venta.pack(side=RIGHT, fill=Y)

        self.my_tree_ventas = ttk.Treeview(self.panel_tree_venta, show="headings", yscrollcommand=tree_scroll_venta.set, height=150)

        #Definimos nuestras columnas del treeview
        self.my_tree_ventas["columns"] = ("SKU", "Descripcion", "Talla", "Cantidad", "Precio", "Total", "Imagen", "Movimiento")
        
        #Formateamos las columnas
        self.my_tree_ventas.column("#0", width=0, stretch=NO)
        self.my_tree_ventas.column("SKU", anchor=CENTER, width=95)
        self.my_tree_ventas.column("Descripcion", anchor=W, width=360)
        self.my_tree_ventas.column("Talla", anchor=CENTER, width=70)
        self.my_tree_ventas.column("Cantidad", anchor=E, width=70)
        self.my_tree_ventas.column("Precio", anchor=E, width=70)
        self.my_tree_ventas.column("Total", anchor=E, width=130)
        self.my_tree_ventas.column("Imagen", anchor=W, width=0)
        self.my_tree_ventas.column("Movimiento", anchor=W, width=0)

        #Creamos los encabezados de las columnas
        self.my_tree_ventas.heading("#0", text="", anchor=CENTER)
        self.my_tree_ventas.heading("SKU", text="SKU", anchor=CENTER)
        self.my_tree_ventas.heading("Descripcion", text="Descripción", anchor=CENTER)
        self.my_tree_ventas.heading("Talla", text="Talla", anchor=CENTER)
        self.my_tree_ventas.heading("Cantidad", text="Cant.", anchor=CENTER)
        self.my_tree_ventas.heading("Precio", text="Precio", anchor=CENTER)
        self.my_tree_ventas.heading("Total", text="Total S/.", anchor=CENTER)
        self.my_tree_ventas.heading("Imagen", text="", anchor=CENTER)
        self.my_tree_ventas.heading("Movimiento", text="", anchor=CENTER)

        self.my_tree_ventas.pack(expand=True, fill=BOTH)

        self.my_tree_ventas.bind("<<TreeviewSelect>>", self.seleccionar_treeview_ventas)

        self.my_tree_ventas.tag_configure("oddrow", background="#ffffe0")
        self.my_tree_ventas.tag_configure("evenrow", background="#e9edc9")  

        self.lbl_contador_ventas = CTkLabel(master=self.panel_detalle, text="Reg. 0", text_color=COLOR_BOTONE_AMBAR, font=("Roboto", 11, "bold"), height=25)
        self.lbl_contador_ventas.place(x=10, y=200)


    def iniciar_controles(self):

        self.documento.set("")
        self.numero_venta.set("")
        self.numero_documento.set("")
        self.tipo_documento.set("")
        self.fecha.set("")
        self.dni.set("")
        self.nombre.set("")
        self.celular.set("")
        self.direccion.set("")
        self.sku.set("")
        self.descripcion.set("")
        self.talla.set("")
        self.total_parcial.set("")
        self.total.set("")
        self.igv.set("")
        self.sub_total.set("")
        self.cantidad.set("")
        self.imagen.set("")
        self.ruta.set("")
        self.precio.set("")
        self.mes.set("")
        self.ano.set("")
        self.item.set("")

        self.dato = []
        self.verifica_sku = []

        ##########################
       
        self.rdb_libre.configure(state=NORMAL)
        self.rdb_factura.configure(state=NORMAL)
        self.rdb_boleta.configure(state=NORMAL)

        self.txt_ruc.configure(state=NORMAL, fg_color=COLOR_COMBO_FONDO)

        self.lbl_documento_numero.configure(text="Documento N#*")

        for registro in self.my_tree_ventas.get_children():
            self.my_tree_ventas.delete(registro)

        self.btn_calendario.configure(state=NORMAL, border_color=COLOR_BOTONE_AMBAR)
        self.txt_fecha.bind("<Button-1>", self.seleccionar_fecha)

        self.btn_buscar_venta.configure(state=NORMAL, border_color=COLOR_BOTONE_AMBAR)
        self.btn_insertar_venta.configure(state=NORMAL, border_color=COLOR_BOTONE_AMBAR)
        self.btn_cancelar_venta.configure(state=NORMAL, border_color=COLOR_BOTONE_AMBAR)

        self.btn_guardar.place(y=15, x=1250)
        self.btn_borrar.place_forget()

        #self.txt_descripcion.focus()


    def desactivar_controles(self):
        
        self.documento.set("")
        self.numero_venta.set("")
        self.numero_documento.set("")
        self.tipo.set("")
        self.fecha.set("")
        self.dni.set("")
        self.nombre.set("")
        self.celular.set("")
        self.direccion.set("")
        self.sku.set("")
        self.descripcion.set("")
        self.talla.set("")
        self.total_parcial.set("")
        self.total.set("")
        self.igv.set("")
        self.sub_total.set("")
        self.cantidad.set("")
        self.imagen.set("")
        self.ruta.set("")
        self.precio.set("")
        self.mes.set("")
        self.ano.set("")
        self.item.set("")

        self.dato = []
        self.verifica_sku = []

        ##########################

        self.txt_documento.configure(state=DISABLED, fg_color=COLOR_FONDO_CLIENTES)
        self.lbl_documento_numero.configure(text="Documento N#*")

        #self.txt_cantidad_inv.configure(state=NORMAL, fg_color=COLOR_COMBO_FONDO)

        self.rdb_libre.configure(state=DISABLED)
        self.rdb_factura.configure(state=DISABLED)
        self.rdb_boleta.configure(state=DISABLED)

        self.txt_ruc.configure(state=DISABLED, fg_color=COLOR_FONDO_CLIENTES)

        self.btn_calendario.configure(state=DISABLED, border_color="grey")
        self.txt_fecha.bind("<Button-1>", None)

        self.btn_buscar_venta.configure(state=DISABLED, border_color="grey")
        self.btn_insertar_venta.configure(state=DISABLED, border_color="grey")
        self.btn_cancelar_venta.configure(state=DISABLED, border_color="grey")


        self.btn_guardar.place_forget()
        self.btn_borrar.place_forget()


    def seleccionar_fecha(self, event):
        abrir_calendario(self.app, self.fecha)

    def calcular_total(self, event):
        if self.cantidad.get():
            if float(self.cantidad.get()) <= float(self.saldo.get()):
                self.total_parcial.set(int(self.cantidad.get()) * float(self.precio.get()))
                #self.total_parcial.set("")
            else:
                messagebox.showerror(title="Control de Tienda", message=f"Cantidad no puede ser mayor a saldo {self.saldo.get()}, Verificar...")
                self.cantidad.set("")
                self.total_parcial.set("")
        else:
            self.cantidad.set("")
            self.total_parcial.set("")


    def formato_moneda(self, event=None):
        value = self.precio.get()
        try:
            formatted = "{:,.2f}".format(float(value))
            self.precio.set(formatted)
        except ValueError:
            pass  # ignorar errores de conversión


    def buscar_numero(self):
        
        existe = Controlador_Ventas.buscar_id()
        
        if existe:
            dato = existe.id + 1
            self.numero_venta.set(f"C_{str(dato).zfill(8)}")
        else:
            self.numero_venta.set("C_00000001")

        if self.documento.get() == "LIBRE":
            self.lbl_documento_numero.configure(text="Libre N#.")
            self.txt_documento.configure(state=DISABLED, fg_color=COLOR_FONDO_CLIENTES)
            self.numero_documento.set(self.numero_venta.get())
            self.fecha.set(datetime.now().strftime("%Y-%m-%d"))
        
        elif self.documento.get() == "FACTURA":    
            self.lbl_documento_numero.configure(text="Factura N#.")
            self.txt_documento.configure(state=NORMAL, fg_color=COLOR_BOTON_HOVER)
            self.numero_documento.set("")
            self.fecha.set(datetime.now().strftime("%Y-%m-%d"))

        
        elif self.documento.get() == "BOLETA":    
            self.lbl_documento_numero.configure(text="Boleta N#.")
            self.txt_documento.configure(state=NORMAL, fg_color=COLOR_BOTON_HOVER)
            self.numero_documento.set("")
            self.fecha.set(datetime.now().strftime("%Y-%m-%d"))
    
    
    def actualizar_facturas(self):

        contador = 0

        for registro in self.my_tree_facturas.get_children():
            self.my_tree_facturas.delete(registro)

        data_facturas = []
        for elemento in Controlador_Ventas.consultar_documentos():
            data_facturas.append(elemento)

        for ref, record in enumerate(data_facturas):
            color = ("evenrow",) if ref % 2 else ("oddrow",)
            self.my_tree_facturas.insert(parent="", index=ref, iid=ref, text="", tags=color, values=(record[0], record[1], record[2], record[3], record[4], record[5]))
            contador += 1
        
        self.lbl_contador_facturas.configure(text=f"Reg. : {contador}")


    def buscar_numero(self):
        
        existe = Controlador_Ventas.buscar_id()
        
        if existe:
            dato = existe.id + 1
            self.numero_venta.set(f"VEN_{str(dato).zfill(6)}")
        else:
            self.numero_venta.set("C_000001")

        if self.documento.get() == "LIBRE":
            self.lbl_documento_numero.configure(text="Libre N#.")
            self.txt_documento.configure(state=DISABLED, fg_color=COLOR_FONDO_CLIENTES)
            self.numero_documento.set(self.numero_venta.get())
            self.fecha.set(datetime.now().strftime("%Y-%m-%d"))
        
        elif self.documento.get() == "FACTURA":    
            self.lbl_documento_numero.configure(text="Factura N#.")
            self.txt_documento.configure(state=NORMAL, fg_color=COLOR_BOTON_HOVER)
            self.numero_documento.set("")
            self.fecha.set(datetime.now().strftime("%Y-%m-%d"))

        
        elif self.documento.get() == "BOLETA":    
            self.lbl_documento_numero.configure(text="Boleta N#.")
            self.txt_documento.configure(state=NORMAL, fg_color=COLOR_BOTON_HOVER)
            self.numero_documento.set("")
            self.fecha.set(datetime.now().strftime("%Y-%m-%d"))


    def verificar_ruc(self, event=None):
        if self.dni.get():
            dato = Controlador_Clientes.verificar(self.dni.get())
            if dato:
                self.dni.set(dato.dni)
                self.nombre.set(dato.nombre)
                self.celular.set(dato.celular)
                self.direccion.set(dato.direccion)
            else:
                messagebox.showerror(title="Control de Tienda", message=f"ERROR: Ruc o Dni {self.dni.get()} no existe...")
                self.nombre.set("")
                self.celular.set("")
                self.direccion.set("")


    def seleccionar_treeview_facturas(self, event):
        
        self.desactivar_controles()
        
        seleccion = event.widget.selection()
        if seleccion:
            item = event.widget.item(seleccion[0], "values")   
            if item:
                self.numero_venta.set(item[1])
                self.fecha.set(item[0])
                self.numero_documento.set(item[3])
                self.documento.set(item[2])
                
                documento = Controlador_Ventas.buscar_documento(self.numero_venta.get())
                detalle = Controlador_Movimientos.buscar_documento(self.numero_venta.get())

                self.dni.set(documento[1])

                self.verificar_ruc()

                self.sub_total.set(documento[2])
                self.igv.set(documento[3])
                self.total.set(documento[4])
                
                self.dato = []
                contador = 0

                for elemento in detalle:
                    item = f"{elemento[2]}, {elemento[3]}, {elemento[4]}, {elemento[5]}, {elemento[6]}, {elemento[7]}, {elemento[8]}, {elemento[0]}"
                    self.dato.append(item.split(","))

                for registro in self.my_tree_ventas.get_children():
                    self.my_tree_ventas.delete(registro)

                for ref, record in enumerate(self.dato):
                    color = ("evenrow",) if ref % 2 else ("oddrow",)
                    self.my_tree_ventas.insert(parent="", index=ref, iid=ref, text="", tags=color, values=(record[0], record[1], record[2], record[3], record[4], record[5], record[6], record[7]))
                    contador += 1

                self.lbl_contador_ventas.configure(text=f"Reg. : {contador}")

                self.btn_guardar.place_forget()
                self.btn_borrar.place(y=15, x=1250)



    def seleccionar_treeview_ventas(self, event):
        seleccion = event.widget.selection()
        if seleccion:
            item = event.widget.item(seleccion[0], "values")
            if item:
                self.sku.set(item[0])
                self.descripcion.set(item[1])
                self.talla.set(item[2])
                self.cantidad.set(item[3])
                self.precio.set(item[4])
                self.total_parcial.set(item[5])
                self.ruta.set(item[6].strip())

                imagen = CTkImage(light_image=Image.open(self.ruta.get()), size=(145, 165))

                self.lbl_image_ventas.configure(image=imagen)
                self.lbl_image_ventas.image = imagen  # guardar referencia para evitar garbage collection


    def insertar_venta_producto(self):
        
        if self.sku.get() and self.cantidad.get() and self.precio.get():

            contador = 0
            total_documento = 0
            
            elemento = f"{self.sku.get()}, {self.descripcion.get()}, {self.talla.get()}, {self.cantidad.get()}, {self.precio.get()}, {self.total_parcial.get()}, {self.imagen.get()}"
            
            if self.sku.get() in self.verifica_sku:
                messagebox.showerror(title="Control de Tienda", message=f"Producto {self.descripcion.get()} ya fue ingresado...")
               
            else:
                self.dato.append(elemento.split(","))
                self.verifica_sku.append(self.sku.get())

                for registro in self.my_tree_ventas.get_children():
                    self.my_tree_ventas.delete(registro)
                
                for ref, record in enumerate(self.dato):
                    color = ("evenrow",) if ref % 2 else ("oddrow",)
                    self.my_tree_ventas.insert(parent="", index=ref, iid=ref, text="", tags=color, values=(record[0], record[1], record[2], record[3], record[4], record[5], record[6]))
                    contador += 1
                    total_documento += float(record[5].strip())
            
            self.sku.set("")
            self.descripcion.set("")
            self.talla.set("")
            self.cantidad.set("")
            self.precio.set("")
            self.total_parcial.set("")
            self.imagen.set("")

            subtotal = round((total_documento / 1.18), 2)
            igv = round((total_documento - subtotal), 2)
            total = round(total_documento, 2)

            self.sub_total.set(subtotal)
            self.igv.set(igv)
            self.total.set(total)

            self.txt_cantidad_venta.configure(state=DISABLED, fg_color=COLOR_FONDO_CLIENTES)
            self.txt_precio_venta.configure(state=DISABLED, fg_color=COLOR_FONDO_CLIENTES)
        
            self.lbl_contador_ventas.configure(text=f"Reg. : {contador}")


        else:
            messagebox.showerror(title="Control de Tienda", message="Debe registrar un producto y cantidad...")


    def eliminar_producto_venta(self):

        if self.sku.get():
            contador = 0
            total_documento = 0

            self.dato = [sublista for sublista in self.dato if self.sku.get() not in sublista]

            for registro in self.my_tree_ventas.get_children():
                    self.my_tree_ventas.delete(registro)

            for ref, record in enumerate(self.dato):
                    color = ("evenrow",) if ref % 2 else ("oddrow",)
                    self.my_tree_ventas.insert(parent="", index=ref, iid=ref, text="", tags=color, values=(record[0], record[1], record[2], record[3], record[4], record[5], record[6]))
                    contador += 1
                    total_documento += float(record[5].strip())   

            self.sku.set("")
            self.descripcion.set("")
            self.talla.set("")
            self.cantidad.set("")
            self.precio.set("")
            self.total_parcial.set("")
            self.imagen.set("")     

            subtotal = round((total_documento / 1.18), 2)
            igv = round((total_documento - subtotal), 2)
            total = round(total_documento, 2)

            self.sub_total.set(subtotal)
            self.igv.set(igv)
            self.total.set(total)

            self.lbl_image_ventas.configure(image=None)   
            self.lbl_image_ventas.image = None  # guardar referencia para evitar garbage collection

            self.lbl_contador_ventas.configure(text=f"Reg. : {contador}")


    def guardar_venta(self):

        if self.numero_venta.get() and self.documento.get() and self.fecha.get() and self.nombre.get() and self.dato:
            mes, año = nombrar_mes_ano(self.fecha.get()) 
            self.mes.set(mes)
            self.ano.set(año)
            total_documento = float(self.total.get()) if self.total.get() else 0.00

            Controlador_Ventas.crear(venta_doc=self.numero_venta.get(), 
                                     fecha=self.fecha.get(), 
                                     tipo_doc=self.documento.get(), 
                                     numero=self.numero_documento.get(), 
                                     dni=self.dni.get(), 
                                     total=total_documento, 
                                     mes=self.mes.get(), 
                                     ano=self.ano.get(), 
                                     estado="EMITIDO")

            for item in self.dato:

                Controlador_Movimientos.crear(numero_doc=self.numero_venta.get(),
                                              tipo="VENTA",
                                              tipo_doc=self.documento.get(), 
                                              numero=self.numero_documento.get(), 
                                              dni=self.dni.get(), 
                                              sku=item[0], 
                                              cantidad=item[3],
                                              precio=item[4], 
                                              total=item[5], 
                                              desc_gasto="", 
                                              mes=self.mes.get(), 
                                              ano=self.ano.get())

                Controlador_Productos.actualizar_venta(cantidad=item[3], sku=item[0])


            for registro in self.my_tree_ventas.get_children():
                self.my_tree_ventas.delete(registro)

            self.actualizar_facturas()
            self.desactivar_controles()


        else:
            messagebox.showerror(title="Control de Tienda", message="Completar todos los datos para ingresar venta...")
    