############################################################
from resources.ticket_app import TicketApp                 #
from resources.capacitacion_app import CapacitacionApp     #
from resources.errores import Errores                      #
from resources.imports_app import *                        #
from resources.inicio_app import InicioApp                 #
from resources.reportes_app import ReportesApp             #
from resources.usuarios_app import UsuariosApp             #
from database.database import *                            #
############################################################

class HomeApp(S2.CTk):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        x = (self.winfo_screenwidth() // 2) - (800 // 2)
        y = (self.winfo_screenheight() // 2) - (600 // 2)
        self.geometry(f"800x600+{x}+{y}")
        self.resizable(False, False)
        self.title("Municipalidad de San Miguel")
        self.inicio() # Cargamos primero el inicio, si no, no tendremos pantalla.
        self.opcion_actual = None
        self.vez = True # Sirve como bandera para no permitir que se borren la primera vez los widgets.
        self.cambiar_submenu("Inicio") # Nos lleva al apartado del menu que decidamos.
        self.barra_izquierda() # Tambien carga barra izquierda, donde se alojan las opciones.

    def inicio(self):
        self.pantalla = S2.CTkFrame(self, width=570, height=550, corner_radius=10)
        self.pantalla.place(relx=0.61, rely=0.5, anchor="center")


    def cambiar_submenu(self, argumento):
        if argumento == self.opcion_actual:  # Verificar si la opción es la misma
            return 

        if not self.vez: # Bandera que permite que la primera vez no se borren los widgets (asi por default tiene algo la pantalla)
            for widget in self.pantalla.winfo_children(): # Se desaparezcan los widgets anteriores.
                widget.destroy()
        S2.CTkFrame(self.pantalla, width=530, height=0, border_width=1, fg_color=("#3F4247", "#DEDEDE")).place(relx=0.5, rely=0.1, anchor="center")

        self.opcion_actual = argumento

        if argumento == "Crear ticket": 
            TicketApp(self.pantalla, self) # Nos llevara a la clase de Ticket

        elif argumento == "Inicio":
            InicioApp(self.pantalla) # Nos llevara a la clase de Inicio

        elif argumento == "Usuarios":
            UsuariosApp(self.pantalla, self) # Nos llevara a la clase de Usuarios

        elif argumento == "Reportes":
            ReportesApp(self.pantalla) # Nos llevara a la clase de Reportes

        elif argumento == "Capacitación":
            CapacitacionApp(self.pantalla) # Nos llevara a la clase de Capacitación
        self.vez = False # Ya lo hara normalmente, se borraran al cambiar de apartado




    def barra_izquierda(self):
        def apariencia():
            S2.set_appearance_mode("dark" if self.opcion_modo_check.get() == "oscuro" else "light") #  Modo claro y modo oscuro general.
            self.opcion_modo_check.configure(progress_color=("#FFFFFF", "#000000")) # Modo claro y modo oscuro de la ventana.

        def boton_icon(rel_y, imagen_blanco, imagen_negro, texto, opcion):
            boton = S2.CTkButton(self.barra, image=S2.CTkImage(light_image=Image.open(imagen_blanco), dark_image=Image.open(imagen_negro), 
                                                                size=(20, 20)), text=f" {texto}" if opcion == 2 else f"{texto}", font=(Font, 16), 
                                                                hover="disabled", text_color="#64656A" if opcion == 2 else ("#FFFFFF", "#000000"), 
                                                                fg_color="transparent" if opcion == 2 else ("#000000", "#FFFFFF"), width=160, 
                                                                height=38 if opcion == 2 else 25, corner_radius=10, compound="left", anchor="w", command=lambda: self.cambiar_submenu(texto) if texto != "Modo" else None)
            boton.place(relx=0.535, rely=rel_y, anchor="center")
            if opcion == 2 and texto != "Modo":
                boton.bind("<Enter>", lambda event: boton.configure(text_color=("#000000", "#FFFFFF"), fg_color=("#D0CFCB", "#2E3036")))
                boton.bind("<Leave>", lambda event: boton.configure(text_color="#64656A", fg_color="transparent"))
            return boton


        self.barra = S2.CTkFrame(self, width=190, height=600, corner_radius=10, fg_color=("#D6D3CE", "#27282D"), border_width=1, border_color=("#BCBDB7", "#3F4247"))
        self.barra.place(relx=0.1, rely=0.5, anchor="center")


        foto_logo_marca_img = S2.CTkImage(light_image=Image.open('./imagenes/logo_marca_blanco.png'), dark_image=Image.open('./imagenes/logo_marca_negro.png'), size=(30, 30))
        S2.CTkLabel(self.barra, image=foto_logo_marca_img, text="Korevia", font=(Font, 18), text_color=("#000000", "#FFFFFF"), compound="left", padx=10).place(relx=0.4, rely=0.05, anchor="center")
        S2.CTkFrame(self.barra, width=150, height=0, border_width=1, fg_color="#3F4247").place(relx=0.535, rely=0.18, anchor="center")


        boton_icon(0.125, './imagenes/mas_blanco.png', './imagenes/mas_negro.png', 'Crear ticket', 1)
        boton_icon(0.25, './imagenes/inicio_blanco.png', './imagenes/inicio_negro.png', 'Inicio', 2)
        boton_icon(0.33, './imagenes/usuarios_blanco.png', './imagenes/usuarios_negro.png', 'Usuarios', 2)
        boton_icon(0.41, './imagenes/reportes_blanco.png', './imagenes/reportes_negro.png', 'Reportes', 2)
        boton_icon(0.49, './imagenes/capacitacion_blanco.png', './imagenes/capacitacion_negro.png', 'Capacitación', 2)  
        S2.CTkFrame(self.barra, width=150, height=0, border_width=1, fg_color="#3F4247").place(relx=0.535, rely=0.56, anchor="center")


        self.opcion_modo = boton_icon(0.63, './imagenes/modo_blanco.png', './imagenes/modo_negro.png', 'Modo', 2)
        self.opcion_modo_check = S2.CTkSwitch(self.opcion_modo, text="", width=0, height=0, fg_color=("#FFFFFF", "#000000"), button_color=("#000000", "#FFFFFF"), progress_color="#000000", onvalue="oscuro", offvalue="blanco", command=apariencia)
        self.opcion_modo_check.select()
        self.opcion_modo_check.place(relx=0.8, rely=0.5, anchor="center")
        for widget in (self.opcion_modo, self.opcion_modo_check): # Si no hago así, queda feo :[
            widget.bind("<Enter>", lambda event: self.opcion_modo.configure(text_color=("#000000", "#FFFFFF")))
            widget.bind("<Leave>", lambda event: self.opcion_modo.configure(text_color="#64656A")) 


        def cerrar_sesion():
            with open('sesion_activa.json', 'w') as json_file:
                json.dump({'legajo': ''}, json_file)

            from login_app import LoginApp
            self.destroy()
            login = LoginApp()
            login.mainloop()


        cerrar_sesion_boton = S2.CTkButton(self.barra, text="", width=160, height=60, corner_radius=10, fg_color="transparent", hover_color=("#D0CFCB", "#2E3036"), command=cerrar_sesion)
        cerrar_sesion_boton.place(relx=0.535, rely=0.92, anchor="center")


        legajo = obtener_legajo_json()
        nombre_usuario, rol_usuario = database_barra_izquierda_rol_nombre(legajo)

        foto_icon_img = S2.CTkImage(light_image=Image.open('./imagenes/user_blanco.png'), dark_image=Image.open('./imagenes/user_negro.png'), size=(50,50))
        S2.CTkLabel(self.barra, image=foto_icon_img, text="").place(relx=0.25, rely=0.92, anchor="center")
        self.identificador_nombre = S2.CTkLabel(self.barra, text=nombre_usuario, font=(Font, 12), text_color=("#000000", "#FFFFFF"), height=0, width=0).place(relx=0.42, rely=0.89)
        S2.CTkLabel(self.barra, text="Administrador" if rol_usuario == "Admin" else "Usuario", font=(Font, 10), text_color=("#000000", "#FFFFFF"), height=0, width=0).place(relx=0.42, rely=0.92)


        self.mainloop()