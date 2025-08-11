from customtkinter import * 
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from config import *
from PIL import Image, ImageTk
from util.formatos import validate_numeric_input, validar_textos, validar_correo, limitar_entry_mayusculas_con_espacios
from app.controlador import Controlador_Clientes

import re
import os


class Ventana_Clientes_Proveedores:
    def __init__(self, panel):

        self.panel_principal = panel

        
        self.variables()
        self.imagenes()
        self.crear_panel()
        self.crear_widgets()
        #self.crear_treeview()

    def variables(self):

        self.dni = StringVar()
        self.nombre = StringVar()
        self.direccion = StringVar()
        self.celular = StringVar()
        self.correo = StringVar()
        self.tipo = StringVar()
        self.buscar = StringVar()

        self.estado_correo = False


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


    def crear_panel(self):

        self.panel_clientes = Frame(master=self.panel_principal, 
                                    width=900,
                                    height=400,
                                    bg=COLOR_FONDO_CLIENTES)
        self.panel_clientes.pack(fill=BOTH, expand=True)

        self.panel_datos = CTkFrame(master=self.panel_clientes, 
                               border_width=2, 
                               width=770,
                               bg_color=COLOR_FONDO_CLIENTES,
                               fg_color=COLOR_FONDO_CLIENTES)
        self.panel_datos.place(x=200, y=50)

        self.panel_botones = LabelFrame(master=self.panel_clientes,
                                        text="Botones",
                                        height=210,
                                        width=160,
                                        bg=COLOR_FONDO_CLIENTES,
                                        fg=COLOR_BOTONE_AMBAR)
        #self.panel_botones.pack_propagate(False)
        self.panel_botones.place(x=20, y=40)

        #Creamos el Frame del Treeview
        self.tree_frame = CTkFrame(master=self.panel_clientes, 
                                width=930, 
                                height=350,
                                bg_color=COLOR_FONDO_CLIENTES)
        #self.tree_frame.pack_propagate(False)
        self.tree_frame.place(x=20, y=268)

        #Creamos el Frame de buscar
        self.panel_buscar = LabelFrame(master=self.panel_clientes,
                                       text=" Buscar por nombre ", 
                                       width=590, 
                                       height=70,
                                       bg=COLOR_FONDO_CLIENTES,
                                       fg=COLOR_BOTONE_AMBAR)
        self.panel_buscar.place(x=20, y=510)
       
    
    def crear_widgets(self):

        titulo = CTkLabel(master=self.panel_clientes, 
                 text="Registro de Clientes y Proveedores",
                 font=("Roboto", 19, "bold"),
                 text_color=COLOR_BOTONE_AMBAR)
        titulo.place(y=10, x=20)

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

        CTkLabel(master=self.panel_datos, text="Ruc ó Dni*", font=("Roboto", 12, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=20, y=10)

        vcmd = (self.panel_clientes.register(validate_numeric_input), "%P", "11")
        
        self.txt_ruc = CTkEntry(master=self.panel_datos, 
                           bg_color=COLOR_FONDO_CLIENTES,
                           width=100,
                           textvariable=self.dni,
                           state=DISABLED,
                           validate="key", 
                           validatecommand=vcmd,
                           height=30,
                           fg_color=COLOR_FONDO_CLIENTES)
        self.txt_ruc.place(x=20, y=33)

        self.txt_ruc.bind("<Return>", self.verificar_ruc)
        self.txt_ruc.bind("<FocusOut>", self.verificar_ruc)

        self.rdb_cliente = CTkRadioButton(master=self.panel_datos, 
                                          text="CLIENTE", 
                                          variable=self.tipo,
                                          value="Cliente",
                                          radiobutton_height=14,
                                          state=DISABLED,
                                          radiobutton_width=14,
                                          hover=True,
                                          corner_radius=0,
                                          width=100,
                                          text_color=COLOR_BOTONE_AMBAR,
                                          fg_color="grey")
        self.rdb_cliente.place(y=10, x=550)

        self.rdb_proveedor = CTkRadioButton(master=self.panel_datos, 
                                          text="PROVEEDOR", 
                                          variable=self.tipo,
                                          value="Proveedor",
                                          state=DISABLED,
                                          radiobutton_height=14,
                                          radiobutton_width=14,
                                          corner_radius=0,
                                          width=100,
                                          text_color=COLOR_BOTONE_AMBAR,
                                          fg_color="grey")
        self.rdb_proveedor.place(y=10, x=650)


        CTkLabel(master=self.panel_datos, text="Razón Social*", font=("Roboto", 12, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=20, y=65)

        self.txt_nombre = CTkEntry(master=self.panel_datos, 
                                   bg_color=COLOR_FONDO_CLIENTES,
                                   width=400,
                                   state=DISABLED,
                                   textvariable=self.nombre,
                                   height=30,
                                   fg_color=COLOR_FONDO_CLIENTES)
        self.txt_nombre.place(x=20, y=88)

        limitar_entry_mayusculas_con_espacios(self.txt_nombre, 55)

        CTkLabel(master=self.panel_datos, text="Correo*", font=("Roboto", 12, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=430, y=65)

        self.txt_correo = CTkEntry(master=self.panel_datos, 
                           bg_color=COLOR_FONDO_CLIENTES,
                           state=DISABLED,
                           textvariable=self.correo,
                           width=320,
                           height=30,
                           fg_color=COLOR_FONDO_CLIENTES)
        self.txt_correo.place(x=430, y=88)

        # Mensaje debajo del Entry de email
        self.email_msg = CTkLabel(master=self.panel_datos, text="", font=("Arial", 11), bg_color="transparent", fg_color="transparent")
        self.email_msg.place(y=118, x=670)
        self.txt_correo.bind("<KeyRelease>", self.validate_email)  # validar al escribir

        CTkLabel(master=self.panel_datos, text="Celular*", font=("Roboto", 12, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=20, y=120)

        vcmd3 = (self.panel_clientes.register(validate_numeric_input), "%P", "12")

        self.txt_celular = CTkEntry(master=self.panel_datos, 
                           bg_color=COLOR_FONDO_CLIENTES,
                           state=DISABLED,
                           width=100,
                           textvariable=self.celular,
                           validate="key",
                           validatecommand=vcmd3,
                           height=30,
                           fg_color=COLOR_FONDO_CLIENTES)
        self.txt_celular.place(x=20, y=143)

        CTkLabel(master=self.panel_datos, text="Dirección*", font=("Roboto", 12, "bold"), text_color=COLOR_BOTONE_AMBAR).place(x=130, y=120)

        self.txt_direccion = CTkEntry(master=self.panel_datos, 
                           bg_color=COLOR_FONDO_CLIENTES,
                           state=DISABLED,
                           width=620,
                           textvariable=self.direccion,
                           height=30,
                           fg_color=COLOR_FONDO_CLIENTES)
        self.txt_direccion.place(x=130, y=143)

        limitar_entry_mayusculas_con_espacios(self.txt_direccion, 180)


        self.lbl_contador_registros = Label(master=self.panel_clientes, 
                                               text=f"Reg: ", 
                                               bg=COLOR_FONDO_CLIENTES,
                                               font=("Roboto", 10),
                                               fg=COLOR_BOTON_VERDE)
        self.lbl_contador_registros.place(x=900, y=497)

        # Caja de texto de buscar cliente o proveedor
        self.txt_buscar = CTkEntry(master=self.panel_buscar, 
                           bg_color=COLOR_ACTIVO,
                           width=400,
                           textvariable=self.buscar,
                           height=30,
                           fg_color=COLOR_ACTIVO)
        self.txt_buscar.place(x=20, y=10)

        self.btn_buscar = CTkButton(master=self.panel_buscar, 
                                    text="Buscar", 
                                    command= lambda : self.buscar_datos(self.buscar.get()),
                                    width=130)
        self.btn_buscar.place(y=10, x=440)      

        # Configuracion de los botones
        self.btn_guardar = CTkButton(master=self.panel_botones, 
                              text="GUARDAR", 
                              image=self.img_guardar,
                              bg_color=COLOR_FONDO_CLIENTES,
                              command=self.guardar_datos,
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
                              command=self.modificar_datos,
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
                              command=self.borrar_datos,
                              border_width=2,
                              width=130,
                              border_spacing=8,
                              hover_color=COLOR_BOTON_HOVER,
                              corner_radius=50,
                              border_color=COLOR_BOTON_ROJO, 
                              fg_color=COLOR_FONDO_CLIENTES)


        #Treeview (tabla)

        stylo = ttk.Style()
        stylo.theme_use("clam")
        stylo.configure("Treeview", background="#eafbea", foreground="#000000", fieldbackground="#000000")
        stylo.configure("Treeview.Heading", background="#6f9a8d", foreground="#ffffff")

        tree_scroll = ttk.Scrollbar(self.tree_frame)
        tree_scroll.pack(side=RIGHT, fill=Y)

        self.my_tree = ttk.Treeview(self.tree_frame, show="headings", yscrollcommand=tree_scroll.set)

        #Definimos nuestras columnas del treeview
        self.my_tree["columns"] = ("Ruc/Dni", "Razon Social", "Celular", "Correo", "Tipo", "Direccion")
        
        #Formateamos las columnas
        self.my_tree.column("#0", width=0, stretch=NO)
        self.my_tree.column("Ruc/Dni", anchor=W, width=80)
        self.my_tree.column("Razon Social", anchor=W, width=230)
        self.my_tree.column("Celular", anchor=CENTER, width=100)
        self.my_tree.column("Correo", anchor=W, width=180)
        self.my_tree.column("Tipo", anchor=CENTER, width=80)
        self.my_tree.column("Direccion", anchor=W, width=260)

        #Creamos los encabezados de las columnas
        self.my_tree.heading("#0", text="", anchor=CENTER)
        self.my_tree.heading("Ruc/Dni", text="Ruc/Dni", anchor=CENTER)
        self.my_tree.heading("Razon Social", text="Razon Social", anchor=CENTER)
        self.my_tree.heading("Celular", text="Celular", anchor=CENTER)
        self.my_tree.heading("Correo", text="Correo", anchor=CENTER)
        self.my_tree.heading("Tipo", text="Tipo", anchor=CENTER)
        self.my_tree.heading("Direccion", text="Direccion", anchor=CENTER)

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
        for ele in Controlador_Clientes.consultar():
            elemento = ele.split(",")
            data.append(elemento)

        for ref, record in enumerate(data):
            color = ("evenrow",) if ref % 2 else ("oddrow",)
            self.my_tree.insert(parent="", index=ref, iid=ref, text="", tags=color, values=(record[0], record[1], record[3], record[4], record[5], record[2]))
            contador += 1
        
        self.lbl_contador_registros.configure(text=f"Reg. : {contador}")
       

    def seleccionar_treeview(self, event):
        seleccion = event.widget.selection()
        if seleccion:
            item = event.widget.item(seleccion[0], "values")
            if item:
                self.iniciar_controles()
                self.txt_ruc.configure(state=DISABLED)
                self.dni.set(item[0])
                self.nombre.set(item[1])
                self.celular.set(item[2])
                self.correo.set(item[3])
                self.tipo.set(item[4])
                self.direccion.set(item[5])

                self.btn_guardar.pack_forget()
                self.btn_modificar.place(y=100, x=15)
                self.btn_borrar.place(y=145, x=15)

    
    def verificar_ruc(self, event=None):
        if Controlador_Clientes.verificar(self.dni.get()):
            messagebox.showerror(title="Control de Tienda", message=f"ERROR: Ruc o Dni {self.dni.get()} ya existe...")
            self.iniciar_controles()


    def limpiar_panel(self, panel):
        
        for widget in panel.winfo_children():
            widget.destroy()    


    # Validación de email con expresión regular
    def validate_email(self, event=None):
        email = self.txt_correo.get()
        pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if re.match(pattern, email):
            self.email_msg.configure(text="Correo válido ✅", text_color="green")
            self.estado_correo = True
        else:
            self.email_msg.configure(text="Correo inválido ❌", text_color="red")
            self.estado_correo = False


    def iniciar_controles(self):
        self.txt_ruc.configure(state=NORMAL, fg_color=COLOR_ACTIVO)
        self.txt_nombre.configure(state=NORMAL, fg_color=COLOR_ACTIVO)
        self.txt_direccion.configure(state=NORMAL, fg_color=COLOR_ACTIVO)
        self.txt_celular.configure(state=NORMAL, fg_color=COLOR_ACTIVO)
        self.txt_correo.configure(state=NORMAL, fg_color=COLOR_ACTIVO)
        
        self.email_msg.configure(text="")
        self.estado_correo = False

        self.rdb_cliente.configure(state=NORMAL)
        self.rdb_proveedor.configure(state=NORMAL)

        self.dni.set("")
        self.nombre.set("")
        self.direccion.set("")
        self.celular.set("")
        self.correo.set("")
        self.tipo.set("")
        self.buscar.set("")

        self.btn_guardar.place(y=145, x=15)
        self.btn_modificar.place_forget()
        self.btn_borrar.place_forget()

        self.actualizar_registros()

        #self.txt_ruc.focus()

    def desactivar_controles(self):

        self.txt_ruc.configure(state=DISABLED, fg_color=COLOR_FONDO_CLIENTES)
        self.txt_nombre.configure(state=DISABLED, fg_color=COLOR_FONDO_CLIENTES)
        self.txt_direccion.configure(state=DISABLED, fg_color=COLOR_FONDO_CLIENTES)
        self.txt_celular.configure(state=DISABLED, fg_color=COLOR_FONDO_CLIENTES)
        self.txt_correo.configure(state=DISABLED, fg_color=COLOR_FONDO_CLIENTES)

        self.email_msg.configure(text="")

        self.rdb_cliente.configure(state=DISABLED)
        self.rdb_proveedor.configure(state=DISABLED)

        self.dni.set("")
        self.nombre.set("")
        self.direccion.set("")
        self.celular.set("")
        self.correo.set("")
        self.tipo.set("")
        self.buscar.set("")

        self.btn_guardar.place_forget()
        self.btn_modificar.place_forget()
        self.btn_borrar.place_forget()

        self.actualizar_registros()

        self.btn_nuevo.focus()


    def guardar_datos(self):

        if self.dni.get() and self.nombre.get() and self.direccion.get() and self.tipo.get() and self.estado_correo:
            Controlador_Clientes.crear(dni=self.dni.get(), 
                                       nombre=self.nombre.get(), 
                                       direccion=self.direccion.get(), 
                                       celular=self.celular.get(), 
                                       email=self.correo.get(), 
                                       tipo=self.tipo.get())
            
            #messagebox.showinfo(title="Control de Tienda", message="Todos los datos fueron guardados correctamente...")

            self.desactivar_controles()
            self.actualizar_registros()
            
        else:
            messagebox.showerror(title="Control de Tienda", message="ERROR: Ingrese todos los datos...")

    def modificar_datos(self):

        self.estado_correo = validar_correo(self.correo.get())

        if self.dni.get() and self.nombre.get() and self.direccion.get() and self.celular.get() and self.tipo.get() and self.estado_correo:
            Controlador_Clientes.actualizar(nombre=self.nombre.get(), 
                                            direccion=self.direccion.get(), 
                                            celular=self.celular.get(), 
                                            email=self.correo.get(), 
                                            tipo=self.tipo.get(),
                                            ide=self.dni.get())
            
            self.desactivar_controles()
            self.actualizar_registros()
            
            messagebox.showinfo(title="Control de Tienda", message="Los datos fueron modificados correctamente...")
            
        else:
            messagebox.showerror(title="Control de Tienda", message="ERROR: Ingrese todos los datos...")


    def borrar_datos(self):
        
        respuesta = messagebox.askyesno(title="Control de Tienda", message=f"¿Seguro de eliminar registro de {self.nombre.get()}?")
        
        if respuesta:
            Controlador_Clientes.borrar(ide=self.dni.get())
            self.desactivar_controles()
            self.actualizar_registros()


    def buscar_datos(self, dato):

        self.desactivar_controles()

        contador = 0
        
        for registro in self.my_tree.get_children():
            self.my_tree.delete(registro)

        data = []
        for ele in Controlador_Clientes.buscar(nombre=dato):
            elemento = ele.split(",")
            data.append(elemento)

        for ref, record in enumerate(data):
            color = ("evenrow",) if ref % 2 else ("oddrow",)
            self.my_tree.insert(parent="", index=ref, iid=ref, text="", tags=color, values=(record[0], record[1], record[3], record[4], record[5], record[2]))
            contador += 1
        
        self.lbl_contador_registros.configure(text=f"Reg. : {contador}")

