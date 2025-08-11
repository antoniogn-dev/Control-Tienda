from customtkinter import * 
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from config import *
from util.formatos import validate_numeric_input, validar_textos, validar_textos_sin_espacios
from app.controlador import Controlador_Tallas, Controlador_Tipos, Controlador_Categoria, Controlador_Ubicacion



class Ventana_Configuraciones:
    def __init__(self, panel):

        self.panel_principal = panel

        self.variables()
        self.crear_panel()
        self.crear_controles()



    def variables(self):

        self.talla = StringVar()
        self.talla.trace_add("write", self.to_uppercase)  # Cada vez que se escribe, se convierte en mayúsculas

        self.tipo = StringVar()
        self.tipo.trace_add("write", self.to_uppercase)  # Cada vez que se escribe, se convierte en mayúsculas

        self.categoria = StringVar()
        self.categoria.trace_add("write", self.to_uppercase)  # Cada vez que se escribe, se convierte en mayúsculas

        self.ubicacion = StringVar()
        self.ubicacion.trace_add("write", self.to_uppercase)  # Cada vez que se escribe, se convierte en mayúsculas

    
    def to_uppercase(self, *args):
        self.talla.set(self.talla.get().upper())
        self.tipo.set(self.tipo.get().upper())
        self.categoria.set(self.categoria.get().upper())
        self.ubicacion.set(self.ubicacion.get().upper())


    def crear_panel(self):

        self.panel_configuracion = Frame(master=self.panel_principal, 
                                    width=900,
                                    height=400,
                                    bg=COLOR_FONDO_CLIENTES)
        self.panel_configuracion.pack(fill=BOTH, expand=True)

        # TALLAS
        self.panel_tallas = LabelFrame(master=self.panel_configuracion,
                                       text=" Tallas ",
                                       fg=COLOR_BOTONE_AMBAR,
                                       bg=COLOR_CUERPO_PRINCIPAL,
                                       width=150,
                                       height=370)
        self.panel_tallas.place(x=30, y=100)

        self.panel_tree_tallas = Frame(master=self.panel_tallas,
                                       width=100,
                                       height=200)
        self.panel_tree_tallas.place(x=20, y=110)


        # TIPOS
        self.panel_tipos = LabelFrame(master=self.panel_configuracion,
                                       text=" Tipos ",
                                       fg=COLOR_BOTONE_AMBAR,
                                       bg=COLOR_CUERPO_PRINCIPAL,
                                       width=250,
                                       height=370)
        self.panel_tipos.place(x=190, y=100)

        self.panel_tree_tipos = Frame(master=self.panel_tipos,
                                       width=200,
                                       height=200)
        self.panel_tree_tipos.place(x=20, y=110)

        # CATEGORIA
        self.panel_categoria = LabelFrame(master=self.panel_configuracion,
                                       text=" Categorias ",
                                       fg=COLOR_BOTONE_AMBAR,
                                       bg=COLOR_CUERPO_PRINCIPAL,
                                       width=250,
                                       height=370)
        self.panel_categoria.place(x=450, y=100)

        self.panel_tree_categoria = Frame(master=self.panel_categoria,
                                       width=200,
                                       height=200)
        self.panel_tree_categoria.place(x=20, y=110)

        # UBICACIONES
        self.panel_ubicacion = LabelFrame(master=self.panel_configuracion,
                                       text=" Ubicaciones ",
                                       fg=COLOR_BOTONE_AMBAR,
                                       bg=COLOR_CUERPO_PRINCIPAL,
                                       width=250,
                                       height=370)
        self.panel_ubicacion.place(x=710, y=100)

        self.panel_tree_ubicacion = Frame(master=self.panel_ubicacion,
                                       width=200,
                                       height=200)
        self.panel_tree_ubicacion.place(x=20, y=110)




    def crear_controles(self):

        titulo = CTkLabel(master=self.panel_configuracion, 
                 text="Configuraciones",
                 font=("Roboto", 19, "bold"),
                 text_color=COLOR_BOTONE_AMBAR)
        titulo.place(y=10, x=20)

        self.btn_limpiar = CTkButton(master=self.panel_configuracion,
                                    text="Limpiar Campos",
                                    command=self.activar_controles,
                                    text_color=COLOR_LETRAS_SECUNDARIA,
                                    bg_color=COLOR_CUERPO_PRINCIPAL,
                                    fg_color=COLOR_BOTONE_AMBAR,
                                    font=("Roboto", 14, "bold"),
                                    width=150)
        self.btn_limpiar.place(x=30, y=60)

        # CONFIGURACION TALLAS

        vcmd = (self.panel_configuracion.register(validar_textos_sin_espacios), "%P", "5")

        self.txt_talla = CTkEntry(master=self.panel_tallas,
                                  textvariable=self.talla,
                                  placeholder_text="Ingrese talla",
                                  validate="key", 
                                  validatecommand=vcmd,
                                  placeholder_text_color=COLOR_BOTONE_AMBAR,
                                  width=100)
        self.txt_talla.place(x=20, y=20)

        self.txt_talla.bind("<Return>", self.guardar_tallas)

        self.btn_grabar = CTkButton(master=self.panel_tallas,
                                    text="Grabar",
                                    command=self.guardar_tallas,
                                    font=("Roboto", 14, "bold"),
                                    width=100)
        self.btn_grabar.place(x=20, y=60)

        self.btn_borrar = CTkButton(master=self.panel_tallas,
                                    text="Borrar",
                                    font=("Roboto", 14, "bold"),
                                    command=self.borrar_tallas,
                                    hover_color="#780000",
                                    fg_color=COLOR_BOTON_ROJO,
                                    width=100)

        #Treeview (tabla TALLAS)

        stylo = ttk.Style()
        stylo.theme_use("clam")
        stylo.configure("Treeview", background="#eafbea", foreground="#000")
        stylo.configure("Treeview.Heading", background="#6f9a8d", foreground="#fff")

        tree_scroll = ttk.Scrollbar(self.panel_tree_tallas)
        tree_scroll.pack(side=RIGHT, fill=Y)

        self.my_tree = ttk.Treeview(self.panel_tree_tallas, show="headings", yscrollcommand=tree_scroll.set)

        #Definimos nuestras columnas del treeview
        self.my_tree["columns"] = ("Tallas")
        
        #Formateamos las columnas
        self.my_tree.column("#0", width=0, stretch=NO)
        self.my_tree.column("Tallas", anchor=CENTER, width=80)

        #Creamos los encabezados de las columnas
        self.my_tree.heading("#0", text="", anchor=CENTER)
        self.my_tree.heading("Tallas", text="Tallas", anchor=CENTER)

        self.my_tree.pack(expand=True, fill=BOTH)

        self.my_tree.bind("<<TreeviewSelect>>", self.seleccionar_treeview_tallas)

        self.my_tree.tag_configure("oddrow", background="#ffffe0")
        self.my_tree.tag_configure("evenrow", background="#e9edc9")  
        
        self.actualizar_registros()


        # CONFIGURACIÓN TIPOS

        vcmd1 = (self.panel_configuracion.register(validar_textos_sin_espacios), "%P", "20")

        self.txt_tipos = CTkEntry(master=self.panel_tipos,
                                  textvariable=self.tipo,
                                  validate="key", 
                                  validatecommand=vcmd1,
                                  placeholder_text_color=COLOR_BOTONE_AMBAR,
                                  width=205)
        self.txt_tipos.place(x=20, y=20)

        self.txt_tipos.bind("<Return>", self.guardar_tipos)

        self.btn_grabar_tipos = CTkButton(master=self.panel_tipos,
                                    text="Grabar Tipo",
                                    command=self.guardar_tipos,
                                    font=("Roboto", 14, "bold"),
                                    width=200)
        self.btn_grabar_tipos.place(x=20, y=60)

        self.btn_borrar_tipos = CTkButton(master=self.panel_tipos,
                                    text="Borrar Tipo",
                                    font=("Roboto", 14, "bold"),
                                    command=self.borrar_tipos,
                                    hover_color="#780000",
                                    fg_color=COLOR_BOTON_ROJO,
                                    width=200)
        

        # Treeview Tipos

        tree_scroll_tipos = ttk.Scrollbar(self.panel_tree_tipos)
        tree_scroll_tipos.pack(side=RIGHT, fill=Y)

        self.my_tree_tipos = ttk.Treeview(self.panel_tree_tipos, show="headings", yscrollcommand=tree_scroll_tipos.set)

        #Definimos nuestras columnas del treeview
        self.my_tree_tipos["columns"] = ("Tipos")
        
        #Formateamos las columnas
        self.my_tree_tipos.column("#0", width=0, stretch=NO)
        self.my_tree_tipos.column("Tipos", anchor=CENTER, width=180)

        #Creamos los encabezados de las columnas
        self.my_tree_tipos.heading("#0", text="", anchor=CENTER)
        self.my_tree_tipos.heading("Tipos", text="Tipos", anchor=CENTER)

        self.my_tree_tipos.pack(expand=True, fill=BOTH)

        self.my_tree_tipos.bind("<<TreeviewSelect>>", self.seleccionar_treeview_tipos)

        self.my_tree_tipos.tag_configure("oddrow", background="#ffffe0")
        self.my_tree_tipos.tag_configure("evenrow", background="#e9edc9")  
        
        self.actualizar_registros_tipos()

    
        # CONFIGURACIÓN CATEGORIA

        vcmd2 = (self.panel_configuracion.register(validar_textos_sin_espacios), "%P", "20")

        self.txt_categoria = CTkEntry(master=self.panel_categoria,
                                  textvariable=self.categoria,
                                  validate="key", 
                                  validatecommand=vcmd2,
                                  placeholder_text_color=COLOR_BOTONE_AMBAR,
                                  width=205)
        self.txt_categoria.place(x=20, y=20)

        self.txt_categoria.bind("<Return>", self.guardar_categoria)

        self.btn_grabar_categoria = CTkButton(master=self.panel_categoria,
                                    text="Grabar Categoría",
                                    command=self.guardar_categoria,
                                    font=("Roboto", 14, "bold"),
                                    width=200)
        self.btn_grabar_categoria.place(x=20, y=60)

        self.btn_borrar_categoria = CTkButton(master=self.panel_categoria,
                                    text="Borrar Categoria",
                                    font=("Roboto", 14, "bold"),
                                    command=self.borrar_categoria,
                                    hover_color="#780000",
                                    fg_color=COLOR_BOTON_ROJO,
                                    width=200)
        
        # Treeview Categoria

        tree_scroll_categoria = ttk.Scrollbar(self.panel_tree_categoria)
        tree_scroll_categoria.pack(side=RIGHT, fill=Y)

        self.my_tree_categoria = ttk.Treeview(self.panel_tree_categoria, show="headings", yscrollcommand=tree_scroll_categoria.set)

        #Definimos nuestras columnas del treeview
        self.my_tree_categoria["columns"] = ("Categoria")
        
        #Formateamos las columnas
        self.my_tree_categoria.column("#0", width=0, stretch=NO)
        self.my_tree_categoria.column("Categoria", anchor=CENTER, width=180)

        #Creamos los encabezados de las columnas
        self.my_tree_categoria.heading("#0", text="", anchor=CENTER)
        self.my_tree_categoria.heading("Categoria", text="Categoria", anchor=CENTER)

        self.my_tree_categoria.pack(expand=True, fill=BOTH)

        self.my_tree_categoria.bind("<<TreeviewSelect>>", self.seleccionar_treeview_categoria)

        self.my_tree_categoria.tag_configure("oddrow", background="#ffffe0")
        self.my_tree_categoria.tag_configure("evenrow", background="#e9edc9")  
        
        self.actualizar_registros_categoria()


        # CONFIGURACIÓN UBICACIÓN

        vcmd3= (self.panel_ubicacion.register(validar_textos_sin_espacios), "%P", "20")

        self.txt_ubicacion = CTkEntry(master=self.panel_ubicacion,
                                  textvariable=self.ubicacion,
                                  validate="key", 
                                  validatecommand=vcmd3,
                                  placeholder_text_color=COLOR_BOTONE_AMBAR,
                                  width=205)
        self.txt_ubicacion.place(x=20, y=20)

        self.txt_ubicacion.bind("<Return>", self.guardar_ubicacion)

        self.btn_grabar_ubicacion = CTkButton(master=self.panel_ubicacion,
                                    text="Grabar Ubicación",
                                    command=self.guardar_ubicacion,
                                    font=("Roboto", 14, "bold"),
                                    width=200)
        self.btn_grabar_ubicacion.place(x=20, y=60)

        self.btn_borrar_ubicacion = CTkButton(master=self.panel_ubicacion,
                                    text="Borrar Ubicación",
                                    font=("Roboto", 14, "bold"),
                                    command=self.borrar_ubicacion,
                                    hover_color="#780000",
                                    fg_color=COLOR_BOTON_ROJO,
                                    width=200)
        

        # Treeview Ubicación

        tree_scroll_ubicacion = ttk.Scrollbar(self.panel_tree_ubicacion)
        tree_scroll_ubicacion.pack(side=RIGHT, fill=Y)

        self.my_tree_ubicacion = ttk.Treeview(self.panel_tree_ubicacion, show="headings", yscrollcommand=tree_scroll_ubicacion.set)

        #Definimos nuestras columnas del treeview
        self.my_tree_ubicacion["columns"] = ("Ubicacion",)
        
        #Formateamos las columnas
        self.my_tree_ubicacion.column("#0", width=0, stretch=NO)
        self.my_tree_ubicacion.column("Ubicacion", anchor=W, width=180, stretch=YES)

        #Creamos los encabezados de las columnas
        self.my_tree_ubicacion.heading("#0", text="", anchor=CENTER)
        self.my_tree_ubicacion.heading("Ubicacion", text="Ubicacion", anchor=CENTER)

        self.my_tree_ubicacion.pack(expand=True, fill=BOTH)

        self.my_tree_ubicacion.bind("<<TreeviewSelect>>", self.seleccionar_treeview_ubicacion)

        self.my_tree_ubicacion.tag_configure("oddrow", background="#ffffe0")
        self.my_tree_ubicacion.tag_configure("evenrow", background="#e9edc9")  
        
        self.actualizar_registros_ubicacion()


    def actualizar_registros(self):

        for registro in self.my_tree.get_children():
            self.my_tree.delete(registro)

        data = []
        for ele in Controlador_Tallas.consultar():
            elemento = ele.split(",")
            data.append(elemento)

        for ref, record in enumerate(data):
            color = ("evenrow",) if ref % 2 else ("oddrow",)
            self.my_tree.insert(parent="", index=ref, iid=ref, text="", tags=color, values=(record[0]))
    

    def actualizar_registros_tipos(self):

        for registro in self.my_tree_tipos.get_children():
            self.my_tree_tipos.delete(registro)

        data = []
        for ele in Controlador_Tipos.consultar():
            elemento = ele.split(",")
            data.append(elemento)

        for ref, record in enumerate(data):
            color = ("evenrow",) if ref % 2 else ("oddrow",)
            self.my_tree_tipos.insert(parent="", index=ref, iid=ref, text="", tags=color, values=(record[0]))
        
    
    def actualizar_registros_categoria(self):

        for registro in self.my_tree_categoria.get_children():
            self.my_tree_categoria.delete(registro)

        data = []
        for ele in Controlador_Categoria.consultar():
            elemento = ele.split(",")
            data.append(elemento)

        for ref, record in enumerate(data):
            color = ("evenrow",) if ref % 2 else ("oddrow",)
            self.my_tree_categoria.insert(parent="", index=ref, iid=ref, text="", tags=color, values=(record[0]))

    
    def actualizar_registros_ubicacion(self):

        for registro in self.my_tree_ubicacion.get_children():
            self.my_tree_ubicacion.delete(registro)

        data = []
        for ele in Controlador_Ubicacion.consultar():
            elemento = ele.split(",")
            data.append(elemento)

        for ref, record in enumerate(data):
            color = ("evenrow",) if ref % 2 else ("oddrow",)
            self.my_tree_ubicacion.insert(parent="", index=ref, iid=ref, text="", tags=color, values=(record[0].strip(),))


    def seleccionar_treeview_tallas(self, event):
        seleccion = event.widget.selection()
        if seleccion:
            item = event.widget.item(seleccion[0], "values")
            if item:
                #self.iniciar_controles()
                self.txt_talla.configure(state=DISABLED)
                self.talla.set(item[0])

                self.btn_grabar.place_forget()
                self.btn_borrar.place(x=20, y=60)


    def seleccionar_treeview_tipos(self, event):
        seleccion = event.widget.selection()
        if seleccion:
            item = event.widget.item(seleccion[0], "values")
            if item:
                #self.iniciar_controles()
                self.txt_tipos.configure(state=DISABLED)
                self.tipo.set(item[0])

                self.btn_grabar_tipos.place_forget()
                self.btn_borrar_tipos.place(x=20, y=60)


    def seleccionar_treeview_categoria(self, event):
        seleccion = event.widget.selection()
        if seleccion:
            item = event.widget.item(seleccion[0], "values")
            if item:
                #self.iniciar_controles()
                self.txt_categoria.configure(state=DISABLED)
                self.categoria.set(item[0])

                self.btn_grabar_categoria.place_forget()
                self.btn_borrar_categoria.place(x=20, y=60)


    def seleccionar_treeview_ubicacion(self, event):
        seleccion = event.widget.selection()
        if seleccion:
            item = event.widget.item(seleccion[0], "values")
            if item:
                #self.iniciar_controles()
                self.txt_ubicacion.configure(state=DISABLED)
                self.ubicacion.set(item[0])

                self.btn_grabar_ubicacion.place_forget()
                self.btn_borrar_ubicacion.place(x=20, y=60)


    def guardar_tallas(self, event=None):

        if self.talla.get():

            if not Controlador_Tallas.verificar(self.talla.get()):
            
                Controlador_Tallas.crear(talla=self.talla.get()) 
            
                self.talla.set("")
                self.actualizar_registros()
            else:
                messagebox.showerror(title="Control de Tienda", message=f"ERROR: Talla {self.talla.get()} ya existe...")

        else:
            messagebox.showerror(title="Control de Tienda", message="ERROR: Ingrese talla...")


    def guardar_tipos(self, event=None):

        if self.tipo.get():

            if not Controlador_Tipos.verificar(self.tipo.get()):
            
                Controlador_Tipos.crear(tipo=self.tipo.get()) 
            
                self.tipo.set("")
                self.actualizar_registros_tipos()
            else:
                messagebox.showerror(title="Control de Tienda", message=f"ERROR: Tipo {self.tipo.get()} ya existe...")

        else:
            messagebox.showerror(title="Control de Tienda", message="ERROR: Ingrese tipo...")


    def guardar_categoria(self, event=None):

        if self.categoria.get():

            if not Controlador_Categoria.verificar(self.categoria.get()):
            
                Controlador_Categoria.crear(categoria=self.categoria.get()) 
            
                self.categoria.set("")
                self.actualizar_registros_categoria()
            else:
                messagebox.showerror(title="Control de Tienda", message=f"ERROR: Categoria {self.categoria.get()} ya existe...")

        else:
            messagebox.showerror(title="Control de Tienda", message="ERROR: Ingrese categoria...")

    
    def guardar_ubicacion(self, event=None):

        if self.ubicacion.get():

            if not Controlador_Ubicacion.verificar(self.ubicacion.get()):
            
                Controlador_Ubicacion.crear(ubicacion=self.ubicacion.get()) 
            
                self.ubicacion.set("")
                self.actualizar_registros_ubicacion()
            else:
                messagebox.showerror(title="Control de Tienda", message=f"ERROR: Ubicación {self.ubicacion.get()} ya existe...")

        else:
            messagebox.showerror(title="Control de Tienda", message="ERROR: Ingrese ubicación...")


    def borrar_tallas(self):
        
        respuesta = messagebox.askyesno(title="Control de Tienda", message=f"¿Seguro de eliminar talla {self.talla.get()} ?")
        
        if respuesta:
            Controlador_Tallas.borrar(ctalla=self.talla.get())
            self.actualizar_registros()
            self.activar_controles()


    def borrar_tipos(self):
        
        respuesta = messagebox.askyesno(title="Control de Tienda", message=f"¿Seguro de eliminar tipo {self.tipo.get()} ?")
        
        if respuesta:
            Controlador_Tipos.borrar(ctipo=self.tipo.get())
            self.actualizar_registros_tipos()
            self.activar_controles()


    def borrar_categoria(self):
        
        respuesta = messagebox.askyesno(title="Control de Tienda", message=f"¿Seguro de eliminar categoria {self.categoria.get()} ?")
        
        if respuesta:
            Controlador_Categoria.borrar(cCategoria=self.categoria.get())
            self.actualizar_registros_categoria()
            self.activar_controles()


    def borrar_ubicacion(self):
        
        respuesta = messagebox.askyesno(title="Control de Tienda", message=f"¿Seguro de eliminar ubicación {self.ubicacion.get()} ?")
        
        if respuesta:
            Controlador_Ubicacion.borrar(cUbicacion=self.ubicacion.get())
            self.actualizar_registros_ubicacion()
            self.activar_controles()


    def activar_controles(self):

        self.txt_talla.configure(state=NORMAL)
        self.txt_tipos.configure(state=NORMAL)
        self.txt_categoria.configure(state=NORMAL)
        self.txt_ubicacion.configure(state=NORMAL)

        self.talla.set("")
        self.tipo.set("")
        self.categoria.set("")
        self.ubicacion.set("")

        self.btn_borrar.place_forget()
        self.btn_borrar_tipos.place_forget()
        self.btn_borrar_categoria.place_forget()
        self.btn_borrar_ubicacion.place_forget()

        self.btn_grabar.place(x=20, y=60)
        self.btn_grabar_tipos.place(x=20, y=60)
        self.btn_grabar_categoria.place(x=20, y=60)
        self.btn_grabar_ubicacion.place(x=20, y=60)




    def limpiar_panel(self, panel):
        
        for widget in panel.winfo_children():
            widget.destroy()    
    