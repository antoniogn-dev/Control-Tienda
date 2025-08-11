from customtkinter import * 
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from tkinter import filedialog
from util.formatos import validar_textos, validar_numero_decimales, limitar_entry_mayusculas_con_espacios
from app.controlador import Controlador_Tallas, Controlador_Categoria, Controlador_Ubicacion, Controlador_Productos
from config import *
from PIL import Image, ImageTk

import re
import os


class Ventana_Productos:
    def __init__(self, panel):

        self.panel_principal = panel

        self.variables()
        self.imagenes()
        self.crear_panel()
        self.crear_controles()



    def variables(self):

        self.sku = StringVar()
        self.descripcion = StringVar()
        self.categoria = StringVar()
        self.talla = StringVar()
        self.precio = StringVar()
        self.ubicacion = StringVar()
        self.imagen = StringVar()
        self.ruta = StringVar()
        self.buscar = StringVar()


        self.lista_tallas = []
        for elemento in Controlador_Tallas.consultar():
            self.lista_tallas.append(elemento)

        self.lista_categoria = []
        for elemento in Controlador_Categoria.consultar():
            self.lista_categoria.append(elemento)

        self.lista_ubicacion = []
        for elemento in Controlador_Ubicacion.consultar():
            self.lista_ubicacion.append(elemento)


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
        
        self.img_archivo = CTkImage(light_image=Image.open(os.path.join("asset", "file.png")), 
                                     dark_image=Image.open(os.path.join("asset", "file.png")), 
                                     size=(18, 18))


    def crear_panel(self):

        self.panel_productos = Frame(master=self.panel_principal, 
                                    width=900,
                                    height=400,
                                    bg=COLOR_FONDO_CLIENTES)
        self.panel_productos.pack(fill=BOTH, expand=True)

        self.panel_datos = CTkFrame(master=self.panel_productos, 
                               border_width=2, 
                               width=770,
                               bg_color=COLOR_FONDO_CLIENTES,
                               fg_color=COLOR_FONDO_CLIENTES)
        self.panel_datos.place(x=200, y=50)

        self.panel_botones = LabelFrame(master=self.panel_productos,
                                        text="Botones",
                                        height=210,
                                        width=160,
                                        bg=COLOR_FONDO_CLIENTES,
                                        fg=COLOR_BOTONE_AMBAR)
        #self.panel_botones.pack_propagate(False)
        self.panel_botones.place(x=20, y=40)

        self.panel_imagen = LabelFrame(master=self.panel_datos,
                                        text=" Imagen ",
                                        height=170,
                                        width=150,
                                        bg=COLOR_FONDO_CLIENTES,
                                        fg=COLOR_BOTONE_AMBAR)
        self.panel_imagen.pack_propagate(False)
        self.panel_imagen.place(x=600, y=15)

        #Creamos el Frame del Treeview
        self.panel_tree = CTkFrame(master=self.panel_productos, 
                                width=950, 
                                height=225,
                                bg_color=COLOR_FONDO_CLIENTES)
        self.panel_tree.pack_propagate(False)
        self.panel_tree.place(x=20, y=268)

        #Creamos el Frame de buscar
        self.panel_buscar = LabelFrame(master=self.panel_productos,
                                       text=" Buscar por producto ", 
                                       width=590, 
                                       height=70,
                                       bg=COLOR_FONDO_CLIENTES,
                                       fg=COLOR_BOTONE_AMBAR)
        self.panel_buscar.place(x=20, y=510)
       


    def crear_controles(self):

        titulo = CTkLabel(master=self.panel_productos, 
                 text="Ingreso de Productos",
                 font=("Roboto", 19, "bold"),
                 text_color=COLOR_BOTONE_AMBAR)
        titulo.place(y=10, x=20)

        
        # Configuracion de los botones

        self.btn_nuevo = CTkButton(master=self.panel_botones, 
                              text="NUEVO", 
                              command=self.iniciar_controles,
                              image=self.img_nuevo,
                              bg_color=COLOR_FONDO_CLIENTES,
                              border_width=1,
                              width=130,
                              border_spacing=8,
                              hover_color=COLOR_BOTON_HOVER,
                              corner_radius=50,
                              border_color=COLOR_BOTON_BLANCO, 
                              fg_color=COLOR_FONDO_CLIENTES)
        self.btn_nuevo.place(y=10, x=15) 


        self.btn_guardar = CTkButton(master=self.panel_botones, 
                              text="GUARDAR", 
                              image=self.img_guardar,
                              bg_color=COLOR_FONDO_CLIENTES,
                              command=self.guardar_producto,
                              border_width=2,
                              width=130,
                              border_spacing=8,
                              hover_color=COLOR_BOTON_HOVER,
                              corner_radius=50,
                              border_color=COLOR_BOTON_VERDE, 
                              fg_color=COLOR_FONDO_CLIENTES)

        self.btn_modificar = CTkButton(master=self.panel_botones, 
                              text="MODIFICAR", 
                              image=self.img_modificar,
                              bg_color=COLOR_FONDO_CLIENTES,
                              command=self.modificar_producto,
                              border_width=2,
                              width=130,
                              border_spacing=8,
                              hover_color=COLOR_BOTON_HOVER,
                              corner_radius=50,
                              border_color=COLOR_BOTONE_AMBAR, 
                              fg_color=COLOR_FONDO_CLIENTES)

        self.btn_borrar = CTkButton(master=self.panel_botones, 
                              text="ELIMINAR",
                              image=self.img_eliminar,
                              bg_color=COLOR_FONDO_CLIENTES,
                              command=self.borrar_producto,
                              border_width=2,
                              width=130,
                              border_spacing=8,
                              hover_color=COLOR_BOTON_HOVER,
                              corner_radius=50,
                              border_color=COLOR_BOTON_ROJO, 
                              fg_color=COLOR_FONDO_CLIENTES)



        CTkLabel(master=self.panel_datos, text="Descripcion Producto*", font=("Roboto", 12, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=20, y=10)
       
        #self.sku.set("PROD_00015")
        self.lbl_sku = CTkLabel(master=self.panel_datos, textvariable=self.sku, text_color=COLOR_LETRA_CODIGO, font=("Roboto", 14, "bold"))
        self.lbl_sku.place(x=273, y=11)


        vcmd = (self.panel_datos.register(validar_textos), "%P", "50")

        self.txt_descripcion = CTkEntry(master=self.panel_datos, 
                           bg_color=COLOR_FONDO_CLIENTES,
                           width=350,
                           textvariable=self.descripcion,
                           state=DISABLED,
                           validate="key", 
                           validatecommand=vcmd,
                           height=30,
                           fg_color=COLOR_FONDO_CLIENTES)
        self.txt_descripcion.place(x=20, y=33)

        limitar_entry_mayusculas_con_espacios(self.txt_descripcion, 50)

        CTkLabel(master=self.panel_datos, text="Talla*", font=("Roboto", 12, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=390, y=10)

        self.cmb_talla = CTkOptionMenu(master=self.panel_datos,
                                     width=80,
                                     variable=self.talla,
                                     state=DISABLED,
                                     values=self.lista_tallas,
                                     fg_color=COLOR_BOTON_HOVER,
                                     dropdown_fg_color=COLOR_COMBO_FONDO,
                                     button_color=COLOR_BOTON_HOVER,
                                     anchor=CENTER)
        self.cmb_talla.place(x=390, y=33)


        CTkLabel(master=self.panel_datos, text="Categoría*", font=("Roboto", 12, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=20, y=70)

        self.cmb_categoria = CTkOptionMenu(master=self.panel_datos,
                                     width=150,
                                     variable=self.categoria,
                                     state=DISABLED,
                                     button_color=COLOR_BOTON_HOVER,
                                     fg_color=COLOR_BOTON_HOVER,
                                     dropdown_fg_color=COLOR_COMBO_FONDO,
                                     values=self.lista_categoria,
                                     anchor=CENTER)
        self.cmb_categoria.place(x=20, y=94)

        CTkLabel(master=self.panel_datos, text="Ubicación*", font=("Roboto", 12, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=190, y=70)

        self.cmb_ubicacion = CTkOptionMenu(master=self.panel_datos,
                                     width=180,
                                     variable=self.ubicacion,
                                     state=DISABLED,
                                     button_color=COLOR_BOTON_HOVER,
                                     fg_color=COLOR_BOTON_HOVER,
                                     dropdown_fg_color=COLOR_COMBO_FONDO,
                                     values=self.lista_ubicacion,
                                     anchor=CENTER)
        self.cmb_ubicacion.place(x=190, y=94)

        CTkLabel(master=self.panel_datos, text="Precio*", font=("Roboto", 12, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=390, y=70)

        vcmd3 = (self.panel_datos.register(validar_numero_decimales), "%P")

        self.txt_precio = CTkEntry(master=self.panel_datos, 
                           bg_color=COLOR_FONDO_CLIENTES,
                           width=80,
                           textvariable=self.precio,
                           state=DISABLED,
                           validate="key", 
                           validatecommand=vcmd3,
                           height=30,
                           justify=RIGHT,
                           fg_color=COLOR_FONDO_CLIENTES)
        self.txt_precio.place(x=390, y=94)

        self.txt_precio.bind("<Enter>", self.formato_moneda)
        self.txt_precio.bind("<FocusOut>", self.formato_moneda)

        self.btn_archivo = CTkButton(master=self.panel_datos,
                                     text="",
                                     command=self.cargar_imagen,
                                     image=self.img_archivo,
                                     state=DISABLED,
                                     fg_color=COLOR_CUERPO_PRINCIPAL,
                                     border_color=COLOR_COMBO_FONDO,
                                     hover_color=COLOR_COMBO_FONDO,
                                     border_width=1,
                                     height=35,
                                     width=30)
        self.btn_archivo.place(x=555, y=150)

        self.lbl_image = CTkLabel(master=self.panel_imagen, text="")
        self.lbl_image.pack(expand=True)

        CTkLabel(master=self.panel_datos, text="Ruta", font=("Roboto", 12, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=20, y=140)

        self.txt_ruta = CTkEntry(master=self.panel_datos,
                                 textvariable=self.ruta,
                                 bg_color=COLOR_FONDO_CLIENTES,
                                 width=500,
                                 state=DISABLED,
                                 height=30,
                                 fg_color=COLOR_FONDO_CLIENTES,
                                 text_color=COLOR_BOTONE_AMBAR)
        self.txt_ruta.place(x=20, y=160)

        self.lbl_contador_registros = Label(master=self.panel_productos, 
                                               text=f"Reg: ", 
                                               bg=COLOR_FONDO_CLIENTES,
                                               font=("Roboto", 10),
                                               fg=COLOR_BOTON_VERDE)
        self.lbl_contador_registros.place(x=900, y=497)


        # Caja de texto de buscar productos
        self.txt_buscar = CTkEntry(master=self.panel_buscar, 
                           bg_color=COLOR_ACTIVO,
                           width=400,
                           textvariable=self.buscar,
                           height=30,
                           fg_color=COLOR_ACTIVO)
        self.txt_buscar.place(x=20, y=10)

        limitar_entry_mayusculas_con_espacios(self.txt_buscar, 50)

        self.btn_buscar = CTkButton(master=self.panel_buscar, 
                                    text="Buscar", 
                                    command= lambda : self.buscar_producto(self.buscar.get()),
                                    width=130)
        self.btn_buscar.place(y=10, x=440)      

        stylo = ttk.Style()
        stylo.theme_use("clam")
        stylo.configure("Treeview", background="#eafbea", foreground="#000000", fieldbackground="#000000")
        stylo.configure("Treeview.Heading", background="#6f9a8d", foreground="#ffffff")

        tree_scroll = ttk.Scrollbar(self.panel_tree)
        tree_scroll.pack(side=RIGHT, fill=Y)

        self.my_tree = ttk.Treeview(self.panel_tree, show="headings", yscrollcommand=tree_scroll.set)

        #Definimos nuestras columnas del treeview
        self.my_tree["columns"] = ("SKU", "Descripcion", "Talla", "Categoria", "Stock", "Precio", "Ubicacion", "Imagen")
        
        #Formateamos las columnas
        self.my_tree.column("#0", width=0, stretch=NO)
        self.my_tree.column("SKU", anchor=CENTER, width=80)
        self.my_tree.column("Descripcion", anchor=W, width=370)
        self.my_tree.column("Talla", anchor=CENTER, width=60)
        self.my_tree.column("Categoria", anchor=W, width=120)
        self.my_tree.column("Stock", anchor=E, width=70)
        self.my_tree.column("Precio", anchor=E, width=60)
        self.my_tree.column("Ubicacion", anchor=CENTER, width=100)
        self.my_tree.column("Imagen", anchor=E, width=0)

        #Creamos los encabezados de las columnas
        self.my_tree.heading("#0", text="", anchor=CENTER)
        self.my_tree.heading("SKU", text="SKU", anchor=CENTER)
        self.my_tree.heading("Descripcion", text="Descripción", anchor=CENTER)
        self.my_tree.heading("Talla", text="Talla", anchor=CENTER)
        self.my_tree.heading("Categoria", text="Categoría", anchor=CENTER)
        self.my_tree.heading("Stock", text="Stock", anchor=CENTER)
        self.my_tree.heading("Precio", text="Precio", anchor=CENTER)
        self.my_tree.heading("Ubicacion", text="Ubicación", anchor=CENTER)
        self.my_tree.heading("Imagen", text="", anchor=W)

        self.my_tree.pack(expand=True, fill=BOTH)

        self.my_tree.bind("<<TreeviewSelect>>", self.seleccionar_treeview)

        self.my_tree.tag_configure("oddrow", background="#ffffe0")
        self.my_tree.tag_configure("evenrow", background="#e9edc9")  

        self.actualizar_registros()


    def actualizar_registros(self):

        contador = 0

        for registro in self.my_tree.get_children():
            self.my_tree.delete(registro)

        data = []
        for ele in Controlador_Productos.consultar():
            elemento = ele.split(",")
            data.append(elemento)

        for ref, record in enumerate(data):
            color = ("evenrow",) if ref % 2 else ("oddrow",)
            self.my_tree.insert(parent="", index=ref, iid=ref, text="", tags=color, values=(record[0], record[1], record[2], record[3], record[9], record[4], record[5], record[6]))
            contador += 1
        
        self.lbl_contador_registros.configure(text=f"Reg. :  {contador}")


    def seleccionar_treeview(self, event):
        seleccion = event.widget.selection()
        if seleccion:
            item = event.widget.item(seleccion[0], "values")
            if item:
                self.iniciar_controles()
                self.sku.set(item[0].strip())
                self.descripcion.set(item[1].strip())
                self.talla.set(item[2].strip())
                self.categoria.set(item[3].strip())
                self.precio.set(item[5].strip())
                self.ubicacion.set(item[6].strip())
                self.ruta.set(item[7].strip())

                imagen = CTkImage(light_image=Image.open(self.ruta.get()), size=(145, 165))

                self.lbl_image.configure(image=imagen)
                self.lbl_image.image = imagen  # guardar referencia para evitar garbage collection

                self.btn_guardar.pack_forget()
                self.btn_modificar.place(y=100, x=15)
                self.btn_borrar.place(y=145, x=15)


    def formato_moneda(self, event=None):
        value = self.precio.get()
        try:
            formatted = "{:,.2f}".format(float(value))
            self.precio.set(formatted)
        except ValueError:
            pass  # ignorar errores de conversión



    def cargar_imagen(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Archivos de imagen", "*.png;*.jpg;*.jpeg;*.gif;*.bmp;*.webp")]
        )
        if file_path:
            #print(f"FILE_PATH:  {file_path}")
            tk_image = CTkImage(light_image=Image.open(file_path), size=(145, 165))
            self.lbl_image.configure(image=tk_image)
            self.ruta.set(file_path)
            self.lbl_image.image = tk_image  # guardar referencia para evitar garbage collection


    def iniciar_controles(self):
        self.sku.set("")
        self.descripcion.set("")
        self.categoria.set("")
        self.talla.set("")
        self.precio.set("")
        self.ubicacion.set("")
        self.imagen.set("")
        self.ruta.set("")

        self.txt_descripcion.configure(state=NORMAL, fg_color=COLOR_COMBO_FONDO)
        self.cmb_talla.configure(state=NORMAL, fg_color=COLOR_COMBO_FONDO, button_color=COLOR_COMBO_BOTON)
        self.cmb_categoria.configure(state=NORMAL, fg_color=COLOR_COMBO_FONDO, button_color=COLOR_COMBO_BOTON)
        self.cmb_ubicacion.configure(state=NORMAL, fg_color=COLOR_COMBO_FONDO, button_color=COLOR_COMBO_BOTON)
        self.txt_precio.configure(state=NORMAL, fg_color=COLOR_COMBO_FONDO)
        self.btn_archivo.configure(state=NORMAL, border_color=COLOR_BOTONE_AMBAR)

        self.lbl_image.configure(image=None)
        self.lbl_image.image = None

        self.btn_guardar.place(y=145, x=15)
        self.btn_modificar.place_forget()
        self.btn_borrar.place_forget()

        #self.txt_descripcion.focus()


    def desactivar_controles(self):
        self.sku.set("")
        self.descripcion.set("")
        self.categoria.set("")
        self.talla.set("")
        self.precio.set("")
        self.ubicacion.set("")
        self.imagen.set("")
        self.ruta.set("")

        self.txt_descripcion.configure(state=DISABLED, fg_color=COLOR_FONDO_CLIENTES)
        self.cmb_talla.configure(state=DISABLED, fg_color=COLOR_BOTON_HOVER, button_color=COLOR_BOTON_HOVER)
        self.cmb_categoria.configure(state=DISABLED, fg_color=COLOR_BOTON_HOVER, button_color=COLOR_BOTON_HOVER)
        self.cmb_ubicacion.configure(state=DISABLED, fg_color=COLOR_BOTON_HOVER, button_color=COLOR_BOTON_HOVER)
        self.txt_precio.configure(state=DISABLED, fg_color=COLOR_FONDO_CLIENTES)
        self.btn_archivo.configure(state=DISABLED, border_color=COLOR_BOTON_HOVER)

        self.lbl_image.configure(image=None)
        self.lbl_image.image = None

        self.btn_guardar.place_forget()
        self.btn_modificar.place_forget()
        self.btn_borrar.place_forget()


    def guardar_producto(self):
        
        if self.descripcion.get() and self.talla.get() and self.categoria.get() and self.ubicacion.get() and self.precio.get() and self.ruta.get():
            Controlador_Productos.crear(descripcion=self.descripcion.get(), 
                                       talla=self.talla.get(), 
                                       categoria=self.categoria.get(), 
                                       ubicacion=self.ubicacion.get(), 
                                       precio=self.precio.get(), 
                                       imagen=self.ruta.get())
            
            self.desactivar_controles()
            self.actualizar_registros()
            
            #messagebox.showinfo(title="Control de Tienda", message="Todos los datos fueron guardados correctamente...")

        else:
            messagebox.showerror(title="Control de Tienda", message="ERROR: Ingrese todos los datos...")


    def modificar_producto(self):

        if self.descripcion.get() and self.talla.get() and self.categoria.get() and self.ubicacion.get() and self.precio.get() and self.ruta.get():
            Controlador_Productos.modificar(descripcion=self.descripcion.get(), 
                                            talla=self.talla.get(), 
                                            categoria=self.categoria.get(), 
                                            precio=self.precio.get(), 
                                            ubicacion=self.ubicacion.get(),
                                            imagen=self.ruta.get(),
                                            sku=self.sku.get())
            
            self.desactivar_controles()
            self.actualizar_registros()

            messagebox.showinfo(title="Control de Tienda", message="Los datos fueron modificados correctamente...")
            
        else:
            messagebox.showerror(title="Control de Tienda", message="ERROR: Ingrese todos los datos...")


    def borrar_producto(self):
        
        respuesta = messagebox.askyesno(title="Control de Tienda", message=f"¿Seguro de eliminar registro de {self.sku.get()}?")
        
        if respuesta:
            Controlador_Productos.borrar(cod_sku=self.sku.get())
            self.desactivar_controles()
            self.actualizar_registros()

    
    def buscar_producto(self, dato):

        self.desactivar_controles()

        contador = 0
        
        for registro in self.my_tree.get_children():
            self.my_tree.delete(registro)

        data = []
        for ele in Controlador_Productos.buscar(descripcion=dato):
            elemento = ele.split(",")
            data.append(elemento)

        for ref, record in enumerate(data):
            color = ("evenrow",) if ref % 2 else ("oddrow",)
            self.my_tree.insert(parent="", index=ref, iid=ref, text="", tags=color, values=(record[0], record[1], record[2], record[3], record[4], record[5], record[6]))
            contador += 1
        
        self.lbl_contador_registros.configure(text=f"Reg. : {contador}")


    def limpiar_panel(self, panel):
        
        for widget in panel.winfo_children():
            widget.destroy()    
    