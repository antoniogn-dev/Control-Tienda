from tkinter import *
from tkinter.font import BOLD
from customtkinter import *
from tkinter import messagebox
from config import *

import util.generic as utl
import os


class Ventana_Login(CTkToplevel):

    def __init__(self, ventana):
        super().__init__(ventana)
        
        self.overrideredirect(1)   #Quita el marco de la ventana

        self.ventana = ventana

        self.grid_columnconfigure(0, weight=2)
        self.grid_columnconfigure(1, weight=8)

        self.title("Loguin")
        centrar = utl.centrar_ventana(self, 800, 500)
        self.geometry(centrar)
        self.iconbitmap(os.path.join("asset", "logo.ico"))
        self.resizable(False, False)

        self.imagenes()
        self.crear_widgets()

        self.protocol("WM_DELETE_WINDOW", lambda: self.ventana.deiconify())  # Maneja el cierre de la ventana


    def imagenes(self):

        self.logo = utl.leer_imagen(os.path.join("asset", "logo2.png"), (300, 500))        
        self.fondo = utl.leer_imagen(os.path.join("asset", "fondo_ventana.png"), (500, 500))     
        self.login = utl.leer_imagen(os.path.join("asset", "entrar.png"), (20, 20)) 
        self.cerrar = utl.leer_imagen(os.path.join("asset", "cerrar.png"), (20, 20)) 

        

    def crear_widgets(self):

        frame_logo = CTkFrame(self, width=300)
        frame_logo.grid(row=0, column=0)

        frame_fondo = CTkFrame(self, width=500)
        frame_fondo.grid(row=0, column=1, sticky=EW)

        lbl_logo = CTkLabel(frame_logo, text=NO, image=self.logo)
        lbl_logo.grid(row=0, column=0, sticky=NSEW)

        
        
        lbl_fondo = CTkLabel(frame_fondo, text="", image=self.fondo)
        lbl_fondo.pack(expand=YES, fill=BOTH)

        frame_login = CTkFrame(lbl_fondo, width=400, height=350, bg_color=COLOR_FONDO_PASSWORD, corner_radius=15)
        frame_login.grid(row=0, column=0)


        lbl_titulo = CTkLabel(master=frame_login, 
                              text="BIENVENIDO!", 
                              font=("Century Gothic", 25, BOLD), 
                              text_color=COLOR_LETRAS_PASSWORD)
        lbl_titulo.place(x=50, y=45, anchor=W)

        self.txt_usuario = CTkEntry(master=frame_login, 
                                    width=220, 
                                    height=35, 
                                    placeholder_text="Usuario", 
                                    font=("Roboto", 16, BOLD), 
                                    validate="key")
        self.txt_usuario.place(x=80, y=110)

        self.txt_password = CTkEntry(master=frame_login, 
                                     width=220, height=35, 
                                     placeholder_text="Password", 
                                     font=("Roboto", 16, BOLD), 
                                     show="*", 
                                     validate="key")
        self.txt_password.place(x=80, y=165)

        self.switch = CTkSwitch(master=frame_login,
                       text=None,
                       command=self.seleccion_evento,
                       onvalue="Activado",
                       offvalue="Desactivado",
                       switch_height=15,
                       switch_width=30,
                       width=5,
                       fg_color="#3C3D37", 
                       button_length=2,)
        self.switch.place(x=310, y=173)
        
        btn_login = CTkButton(master=frame_login, 
                              text="Login", 
                              image=self.login,
                              height=40,
                              compound=RIGHT,
                              fg_color="transparent",
                              border_width=2,
                              border_color="#4B70F5",
                              command=self.verificar)
        btn_login.place(x=45, y=250)
        btn_login.bind("<Return>", (lambda event: self.verificar()))

        btn_cerrar = CTkButton(master=frame_login, 
                               text="Cerrar", 
                               height=40,
                               fg_color="transparent", 
                               hover_color="#FF8A8A",
                               image=self.cerrar,
                               compound=RIGHT, 
                               border_width=2,
                               border_color="#C62300",
                               command=self.cerrar_ventana)
        btn_cerrar.place(x=205, y=250)



    def verificar(self):

        if self.txt_usuario.get().upper() == USUARIO_PRINCIPAL:
            if self.txt_password.get().upper() == CLAVE_PRINCIPAL:
                self.ventana.deiconify()  # Mostrar la principal
                self.destroy()  # Cerrar la secundaria
            else:
                messagebox.showerror(title="Mensaje", message="El usuario o contraseña no es correcta.")

        elif self.txt_usuario.get().upper() == USUARIO_SECUNDARIO:
            if self.txt_password.get().upper() == CLAVE_SECUNDARIA:
                self.ventana.deiconify()  # Mostrar la principal
                self.destroy()  # Cerrar la secundaria
            else:
                messagebox.showerror(title="Mensaje", message="El usuario o contraseña no es correcta.")
        else:
            messagebox.showerror(title="Mensaje", message="El usuario o contraseña no es correcta.")

    def seleccion_evento(self):
        if self.switch.get() == "Activado":
            self.txt_password.configure(show="")
        elif self.switch.get() == "Desactivado":
            self.txt_password.configure(show="*")


    
    def cancelar_tareas_programadas(self):
        for task in self.ventana.tk.call('after', 'info'):
            self.ventana.after_cancel(task)
        
    def cerrar_ventana(self):
        quit()

    

        




