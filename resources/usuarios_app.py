from database.database import obtener_legajo_json, agregar_usuario_sql, sacar_datos_usuarios_sql, database_barra_izquierda_rol_nombre, obtener_estado_usuarios_sql, desactivar_usuarios_sql, activar_usuarios_sql, obtener_fecha_egreso, database_reportes_insertar, filtrar_usuarios_sql
from resources.imports_app import *

class UsuariosApp:
    def __init__(self, pantalla, home):
        self.home = home
        self.legajo_creador = obtener_legajo_json() 
        S2.CTkLabel(pantalla, text="Usuarios", font=(Font, 30), text_color=("#000000", "#FFFFFF")).place(relx=0.5, rely=0.05, anchor="center")

        self.legajo_usuarios = S2.StringVar()
        self.nombre_usuarios = S2.StringVar()
        self.dni_usuarios = S2.StringVar()

        legajo = obtener_legajo_json()
        _, rol_usuario = database_barra_izquierda_rol_nombre(legajo)


        if rol_usuario == "User":
            S2.CTkLabel(pantalla, text="No disponible para usuarios", font=(Font, 30), text_color=("#000000", "#FFFFFF")).place(relx=0.5, rely=0.5, anchor="center")

        else:
            def filtrar_usuarios():
                rol = combobox_rol_user.get() if combobox_rol_user.get() != "" else None
                legajo = entry_legajo_user.get() if entry_legajo_user.get() != "" else None
                nombre = entry_nombre_user.get() if entry_nombre_user.get() != "" else None
                dni = entry_dni_user.get() if entry_dni_user.get() != "" else None

                filtrar = filtrar_usuarios_sql(rol, dni, legajo, nombre)

                for widget in lista_users.winfo_children():
                    widget.destroy()

                for i, usuario in enumerate(filtrar):

                    nombre, dni, rol, id_legajo, fecha_ingreso, fecha_egreso = usuario

                    if fecha_egreso == None: fecha_egreso = ""

                    fecha_ingreso = f"{fecha_ingreso.split('-')[0]}-{fecha_ingreso.split('-')[1]}-{fecha_ingreso.split('-')[2][-2:]}"
                    fecha_egreso = f"{fecha_egreso.split('-')[0]}-{fecha_egreso.split('-')[1]}-{fecha_egreso.split('-')[2][-2:]}" if fecha_egreso else ""

                    contenedor_user = S2.CTkFrame(lista_users, fg_color=("#D6D3CE", "#27282D"), 
                                                                border_width=1, border_color=("#3F4247", "#DEDEDE"), 
                                                                width=540, height=70)
                    contenedor_user.grid(row=i, column=0, pady=5)


                    nombre_de_usuario = S2.CTkLabel(contenedor_user, text=nombre.capitalize(), 
                                                    fg_color=("#D6D3CE", "#27282D"), 
                                                    width=0, height=0, corner_radius=0, 
                                                    font=(Font, 14), justify="left")
                    nombre_de_usuario.place(relx=0.01, rely=0.1)


                    dni_de_usuario = S2.CTkLabel(contenedor_user, text=str(dni).zfill(8), 
                                                    fg_color=("#D6D3CE", "#27282D"), 
                                                    width=0, height=0, corner_radius=0, 
                                                    font=(Font, 12))
                    dni_de_usuario.place(relx=0.01, rely=0.65)


                    S2.CTkFrame(contenedor_user, fg_color=("#3F4247", "#DEDEDE"), width=0, height=45, border_width=1).place(relx=0.2, rely=0.5, anchor="center") 


                    rol_de_usuario = S2.CTkLabel(contenedor_user, text=rol, 
                                                fg_color=("#D6D3CE", "#27282D"), 
                                                width=0, height=0, corner_radius=0, 
                                                font=(Font, 14))
                    rol_de_usuario.place(relx=0.26, rely=0.5, anchor="center")


                    S2.CTkFrame(contenedor_user, fg_color=("#3F4247", "#DEDEDE"), width=0, height=45, border_width=1).place(relx=0.32, rely=0.5, anchor="center") 


                    legajo_de_usuario = S2.CTkLabel(contenedor_user, text=id_legajo, 
                                                    fg_color=("#D6D3CE", "#27282D"), 
                                                    width=0, height=0, corner_radius=0, 
                                                    font=(Font, 14))
                    legajo_de_usuario.place(relx=0.34, rely=0.4)


                    S2.CTkFrame(contenedor_user, fg_color=("#3F4247", "#DEDEDE"), width=0, height=45, border_width=1).place(relx=0.47, rely=0.5, anchor="center")


                    fecha_ingresa_usuario = S2.CTkLabel(contenedor_user, text=fecha_ingreso, 
                                                        fg_color=("#D6D3CE", "#27282D"), 
                                                        width=0, height=0, corner_radius=0, 
                                                        font=(Font, 14))
                    fecha_ingresa_usuario.place(relx=0.49, rely=0.4)

                    S2.CTkFrame(contenedor_user, fg_color=("#3F4247", "#DEDEDE"), width=0, height=45, border_width=1).place(relx=0.61, rely=0.5, anchor="center")


                    fecha_egreso_usuario = S2.CTkLabel(contenedor_user, text=fecha_egreso, 
                                                        fg_color=("#D6D3CE", "#27282D"), 
                                                        width=0, height=0, corner_radius=0, 
                                                        font=(Font, 14))
                    fecha_egreso_usuario.place(relx=0.63, rely=0.4)

                    S2.CTkFrame(contenedor_user, fg_color=("#3F4247", "#DEDEDE"), width=0, height=45, border_width=1).place(relx=0.75, rely=0.5, anchor="center")

                    def actualizar_estado(id_legajo, fecha_egreso):
                        estado_usuario = obtener_estado_usuarios_sql(id_legajo)
                        fecha_egreso = obtener_fecha_egreso(id_legajo)

                        if estado_usuario == 'Activo':
                            desactivar_usuarios_sql(id_legajo)
                            fecha_egreso_usuario.configure(text=fecha_egreso)
                            database_reportes_insertar(self.legajo_creador, f"ha desactivado el usuario {id_legajo}")
                            estado_user.configure(text="Activar")

                        else:
                            activar_usuarios_sql(id_legajo)
                            fecha_egreso_usuario.configure(text=fecha_egreso)
                            database_reportes_insertar(self.legajo_creador, f"ha activado el usuario {id_legajo}")
                            estado_user.configure(text="Desactivar")

                        print(estado_usuario)
                        self.home.opcion_actual = None
                        self.home.cambiar_submenu("Usuarios")



                    estado_usuario = obtener_estado_usuarios_sql(id_legajo)

                    legajito = obtener_legajo_json()

                    if id_legajo == 'U000000':
                        estado_user = None
                    elif id_legajo == legajito:
                        estado_user = None
                    else:
                        estado_user = S2.CTkButton(contenedor_user, text="Desactivar" if estado_usuario == "Activo" else "Activar", 
                                                    fg_color="transparent", hover="disable", 
                                                    width=0, height=10, corner_radius=10, text_color=("#000000", "#FFFFFF"),
                                                    font=(Font, 14), command=lambda id_legajo=id_legajo: actualizar_estado(id_legajo, fecha_egreso))
                        estado_user.place(relx=0.87, rely=0.5, anchor="center")

                        estado_user.bind("<Enter>", lambda event, btn=estado_user: btn.configure(text_color=("#FFFFFF", "#000000"), fg_color=("#3F4247", "#DEDEDE")))
                        estado_user.bind("<Leave>", lambda event, btn=estado_user: btn.configure(text_color=("#000000", "#FFFFFF"), fg_color="transparent"))

            def limpiar_campos():
                entry_legajo_user.delete(0, 'end') # Limpia el campo de legajo
                entry_nombre_user.delete(0, 'end') # Limpia el campo de nombre
                entry_dni_user.delete(0, 'end') # Limpia el campo de dni
                combobox_rol_user.set("")
                filtrar_usuarios()


            def agregar_usuario():
                agregar = S2.CTkToplevel(pantalla)
                agregar.title("Agregar Usuario")
                x = (agregar.winfo_screenwidth() // 2) - (350 // 2)
                y = (agregar.winfo_screenheight() // 2) - (300 // 2)
                agregar.geometry(f"350x300+{x}+{y}")
                agregar.resizable(False, False)
                agregar.grab_set()

                S2.CTkLabel(agregar, text="Agregar usuario", font=(Font, 22)).place(relx=0.5, rely=0.05, anchor="center")


                self.legajo_agregar_usuarios = S2.StringVar()
                self.contraseña_agregar_usuarios = S2.StringVar()
                self.nombre_agregar_usuarios = S2.StringVar()
                self.dni_agregar_usuarios = S2.StringVar()


                def limpiar_campos_agregar():
                    contraseña_entry.delete(0, 'end') # Limpia el campo de apellido
                    nombre_entry.delete(0, 'end') # Limpia el campo de nombre
                    legajo_entry.delete(0, 'end') # Limpia el campo de legajo
                    dni_entry.delete(0, 'end') # Limpia el campo de DNI
                    rol_agregar_combobox.set("User") # Limpia el campo de combobox


                def filtrar_texto_agregar_usuarios(*args):
                    legajo = self.legajo_agregar_usuarios.get()
                    contraseña = self.contraseña_agregar_usuarios.get()
                    nombre = self.nombre_agregar_usuarios.get()
                    dni = self.dni_agregar_usuarios.get()
                    rol = rol_agregar_combobox.get()


                    if legajo:
                        if legajo[0] != "U" and not legajo.isdigit:
                                legajo = "U" + legajo[1:]  # Reemplaza el primer carácter por "U"

                        # Filtra solo dígitos después de la primera "U"
                        legajo_digitos = ''.join(filter(str.isdigit, legajo[1:]))  # Filtra solo los dígitos después de la "U"
                        legajo = "U" + legajo_digitos

                        self.legajo_agregar_usuarios.set(legajo)

                    if not nombre.isalpha(): 
                        self.nombre_agregar_usuarios.set(''.join(filter(str.isalpha, nombre))) 


                    if not dni.isdigit():
                        self.dni_agregar_usuarios.set(''.join(filter(str.isdigit, dni)))


                    if len(legajo) > 7 or len(dni) > 8 or len(contraseña) > 20 or len(nombre) > 12: # Si el legajo tiene + de 7 caracteres o el dni + de 8 ese ultimo caracter es borrado.
                        self.legajo_agregar_usuarios.set(legajo[:7])
                        self.dni_agregar_usuarios.set(dni[:8])
                        self.contraseña_agregar_usuarios.set(contraseña[:20])
                        self.nombre_agregar_usuarios.set(nombre[:12])

                    if len(legajo) in [7, 8] and len(dni) in [8, 9] and len(nombre) >= 3 and len(contraseña) >= 4:
                        agregar_usuarios_boton.configure(fg_color="#FFFFFF", state="normal", hover_color="#8A8A8A")

                    else:
                        agregar_usuarios_boton.configure(fg_color="#C4171E", state="disabled")

                def mandar_usuarios_sql():
                    legajo = self.legajo_agregar_usuarios.get()
                    contraseña = self.contraseña_agregar_usuarios.get()
                    nombre = self.nombre_agregar_usuarios.get()
                    dni = self.dni_agregar_usuarios.get()
                    rol = rol_agregar_combobox.get()

                    agregar_usuario_sql(legajo, nombre, contraseña, dni, rol, self)


                    database_reportes_insertar(self.legajo_creador, f"ha creado el usuario {legajo}")
                    agregar.destroy()

                S2.CTkLabel(agregar, text="CONTRASEÑA", font=(Font, 12), text_color="#8A8A8A").place(relx=0.05, rely=0.15)
                contraseña_entry = S2.CTkEntry(agregar, width=315, height=25, font=(Font, 15), fg_color="transparent", border_width=0, textvariable= self.contraseña_agregar_usuarios)
                contraseña_entry.place(relx=0.04, rely=0.23)
                S2.CTkFrame(agregar, width=315, height=1, fg_color=("#3F4247", "#DEDEDE"), border_width=1).place(relx=0.05, rely=0.31)
                self.contraseña_agregar_usuarios.trace_add("write", filtrar_texto_agregar_usuarios)


                S2.CTkLabel(agregar, text="NOMBRE", font=(Font, 12), text_color="#8A8A8A").place(relx=0.05, rely=0.35)
                nombre_entry = S2.CTkEntry(agregar, width=315, height=25, font=(Font, 15), fg_color="transparent", border_width=0, textvariable= self.nombre_agregar_usuarios)
                nombre_entry.place(relx=0.04, rely=0.43)
                S2.CTkFrame(agregar, width=315, height=1, fg_color=("#3F4247", "#DEDEDE"), border_width=1).place(relx=0.05, rely=0.51)
                self.nombre_agregar_usuarios.trace_add("write", filtrar_texto_agregar_usuarios)


                S2.CTkLabel(agregar, text="LEGAJO", font=(Font, 12), text_color="#8A8A8A").place(relx=0.05, rely=0.55)
                legajo_entry = S2.CTkEntry(agregar, width=80, height=25, font=(Font, 15), fg_color="transparent", border_width=0, textvariable= self.legajo_agregar_usuarios) 
                legajo_entry.place(relx=0.04, rely=0.63)
                S2.CTkFrame(agregar, width=80, height=1, fg_color=("#3F4247", "#DEDEDE"), border_width=1).place(relx=0.05, rely=0.71)
                self.legajo_agregar_usuarios.trace_add("write", filtrar_texto_agregar_usuarios)


                S2.CTkLabel(agregar, text="DNI", font=(Font, 12), text_color="#8A8A8A").place(relx=0.35, rely=0.55)
                dni_entry = S2.CTkEntry(agregar, width=85, height=25, font=(Font, 15), fg_color="transparent", border_width=0, textvariable= self.dni_agregar_usuarios) 
                dni_entry.place(relx=0.34, rely=0.63)
                S2.CTkFrame(agregar, width=85, height=1, fg_color=("#3F4247", "#DEDEDE"), border_width=1).place(relx=0.35, rely=0.71) 
                self.dni_agregar_usuarios.trace_add("write", filtrar_texto_agregar_usuarios)


                S2.CTkLabel(agregar, text="ROL", font=(Font, 12), text_color="#8A8A8A").place(relx=0.64, rely=0.55)
                rol_agregar_combobox = S2.CTkComboBox(agregar, width=100, height=25, font=(Font, 15), fg_color=("#EBEBEB", "#242424"), 
                                                border_color=("#3F4247", "#DEDEDE"), button_color=("#CDCDCD", "#323232"), 
                                                button_hover_color=("#CDCDCD", "#323232"), state="readonly", dropdown_font=(Font, 14), corner_radius=10, 
                                                values=["User", "Admin"])
                rol_agregar_combobox.set("User")
                rol_agregar_combobox.place(relx=0.64, rely=0.63)

                cancelar_usuarios_boton = S2.CTkButton(agregar, text="Cancelar", width=100, height=25, corner_radius=10, 
                                                    font=("Proxima Soft", 15), state="normal", text_color="#000000", fg_color="#FFFFFF", hover_color="#8A8A8A",
                                                    command=agregar.destroy)
                cancelar_usuarios_boton.place(relx=0.18, rely=0.85, anchor="center")

                limpiar_usuarios_boton = S2.CTkButton(agregar, text="Limpiar", width=100, height=25, corner_radius=10, 
                                                    font=("Proxima Soft", 15), state="normal", text_color="#000000", fg_color="#FFFFFF", hover_color="#8A8A8A", 
                                                    command=limpiar_campos_agregar)
                limpiar_usuarios_boton.place(relx=0.5, rely=0.85, anchor="center")

                agregar_usuarios_boton = S2.CTkButton(agregar, text="Agregar", width=100, height=25, corner_radius=10, 
                                                    font=("Proxima Soft", 15), state="disabled", text_color="#000000", 
                                                    fg_color="#C4171E", hover_color="#8A8A8A", command=mandar_usuarios_sql)
                agregar_usuarios_boton.place(relx=0.82, rely=0.85, anchor="center")

            def filtrar_texto_usuarios(*args):
                legajo = self.legajo_usuarios.get()
                nombre = self.nombre_usuarios.get()
                dni = self.dni_usuarios.get()

                if legajo: # Asegurarse que legajo tenga texto
                    if legajo[0] != "U":
                        legajo = "U" + legajo[1:]  # Reemplaza el primer carácter por "U"

                    # Filtra solo dígitos después de la primera "U"
                    legajo_digitos = ''.join(filter(str.isdigit, legajo[1:]))  # Filtra solo los dígitos después de la "U"
                    legajo = "U" + legajo_digitos

                self.legajo_usuarios.set(legajo)
                
                if not all(nombre.isalpha() or c.isspace() for c in nombre): # Si no es una letra lo borra.
                    self.nombre_usuarios.set(''.join(filter(lambda c: c.isalpha() or c.isspace(), nombre)))

                if not dni.isdigit():
                    self.dni_usuarios.set(''.join(filter(str.isdigit, dni)))

                if len(legajo) > 7 or len(dni) > 8: # Si el legajo tiene + de 7 caracteres o el dni + de 8 ese ultimo caracter es borrado.
                    self.legajo_usuarios.set(legajo[:7])
                    self.dni_usuarios.set(dni[:8])


            S2.CTkLabel(pantalla, text="Rol", fg_color="transparent", font=(Font, 18), text_color=("#000000", "#FFFFFF")).place(relx=0.035, rely=0.15)
            combobox_rol_user = S2.CTkComboBox(pantalla, width=100, height=35, font=(Font, 16), 
                                                    border_color=("#3F4247", "#DEDEDE"), corner_radius=10, 
                                                    fg_color=("#C3C3C3", "#3C3C3C"), text_color=("#000000", "#FFFFFF"), 
                                                    button_color=("#CDCDCD", "#323232"), button_hover_color=("#CDCDCD", "#323232"), 
                                                    dropdown_font=(Font, 14), state="readonly", values=["", "User", "Admin"])
            combobox_rol_user.place(relx=0.035, rely=0.2)


            S2.CTkLabel(pantalla, text="Legajo", fg_color="transparent", font=(Font, 18), text_color=("#000000", "#FFFFFF")).place(relx=0.25, rely=0.15)
            entry_legajo_user = S2.CTkEntry(pantalla, border_width=1, border_color=("#3F4247", "#DEDEDE"), 
                                            fg_color=("#C3C3C3", "#3C3C3C"), corner_radius=10, width=100, 
                                            height=35, font=(Font, 16), text_color=("#000000", "#FFFFFF"), textvariable=self.legajo_usuarios)
            entry_legajo_user.place(relx=0.25, rely=0.2)
            self.legajo_usuarios.trace_add("write", filtrar_texto_usuarios)


            S2.CTkLabel(pantalla, text="Nombre", fg_color="transparent", font=(Font, 18), text_color=("#000000", "#FFFFFF")).place(relx=0.465, rely=0.15)
            entry_nombre_user = S2.CTkEntry(pantalla, border_width=1, border_color=("#3F4247", "#DEDEDE"), 
                                            fg_color=("#C3C3C3", "#3C3C3C"), corner_radius=10, width=285, 
                                            height=35, font=(Font, 16), text_color=("#000000", "#FFFFFF"), textvariable=self.nombre_usuarios)
            entry_nombre_user.place(relx=0.465, rely=0.2)
            self.nombre_usuarios.trace_add("write", filtrar_texto_usuarios)


            S2.CTkLabel(pantalla, text="Dni", fg_color="transparent", font=(Font, 18), text_color=("#000000", "#FFFFFF")).place(relx=0.035, rely=0.3)
            entry_dni_user = S2.CTkEntry(pantalla, border_width=1, border_color=("#3F4247", "#DEDEDE"), 
                                            fg_color=("#C3C3C3", "#3C3C3C"), corner_radius=10, width=100, 
                                            height=35, font=(Font, 16), text_color=("#000000", "#FFFFFF"), textvariable=self.dni_usuarios)
            entry_dni_user.place(relx=0.035, rely=0.35)
            self.dni_usuarios.trace_add("write", filtrar_texto_usuarios)


            filtrar_usuario_boton = S2.CTkButton(pantalla, text="Filtrar", corner_radius=10, width=0, 
                                                    height=30, font=(Font, 16), hover="disabled", 
                                                    text_color=("#FFFFFF", "#000000"), fg_color=("#000000", "#FFFFFF"), 
                                                    image=(S2.CTkImage(light_image=Image.open("./imagenes/filtrar_blanco.png"), 
                                                    dark_image=Image.open("./imagenes/filtrar_negro.png"), size=(20, 20))),
                                                    command=filtrar_usuarios)
            filtrar_usuario_boton.place(relx=0.24, rely=0.35)


            reset_usuario_boton = S2.CTkButton(pantalla, text="Limpiar", corner_radius=10, 
                                                width=0, height=30, font=(Font, 16), hover="disabled", 
                                                text_color=("#FFFFFF", "#000000"), fg_color=("#000000", "#FFFFFF"), 
                                                image=(S2.CTkImage(light_image=Image.open("./imagenes/reset_blanco.png"), 
                                                dark_image=Image.open("./imagenes/reset_negro.png"), size=(20, 20))),
                                                command=limpiar_campos)
            reset_usuario_boton.place(relx=0.43, rely=0.35)


            agregar_usuario_boton = S2.CTkButton(pantalla, text="Agregar usuario", corner_radius=10, 
                                                    width=185, height=30, font=(Font, 16), hover="disabled", 
                                                    text_color=("#FFFFFF", "#000000"), fg_color=("#000000", "#FFFFFF"), 
                                                    image=(S2.CTkImage(light_image=Image.open("./imagenes/mas_blanco.png"), 
                                                    dark_image=Image.open("./imagenes/mas_negro.png"), size=(20, 20))),
                                                    command=lambda: agregar_usuario())
            agregar_usuario_boton.place(relx=0.64, rely=0.35)

            lista_users = S2.CTkScrollableFrame(pantalla, width=550, height=250)
            lista_users.place(relx=0.5, rely=0.7, anchor="center")

            #llamada a la base de datos
            users = sacar_datos_usuarios_sql()

            for i, (nombre, dni, rol, id_legajo, fecha_ingreso, fecha_egreso) in enumerate(users):
                fecha_ingreso = f"{fecha_ingreso.split('-')[0]}-{fecha_ingreso.split('-')[1]}-{fecha_ingreso.split('-')[2][-2:]}"
                fecha_egreso = f"{fecha_egreso.split('-')[0]}-{fecha_egreso.split('-')[1]}-{fecha_egreso.split('-')[2][-2:]}" if fecha_egreso else ""


                contenedor_user = S2.CTkFrame(lista_users, fg_color=("#D6D3CE", "#27282D"), 
                                            border_width=1, border_color=("#3F4247", "#DEDEDE"), 
                                            width=540, height=70)
                contenedor_user.grid(row=i, column=0, pady=5)


                nombre_de_usuario = S2.CTkLabel(contenedor_user, text=nombre.capitalize(), 
                                                fg_color=("#D6D3CE", "#27282D"), 
                                                width=0, height=0, corner_radius=0, 
                                                font=(Font, 14), justify="left")
                nombre_de_usuario.place(relx=0.01, rely=0.1)


                dni_de_usuario = S2.CTkLabel(contenedor_user, text=str(dni).zfill(8), 
                                                fg_color=("#D6D3CE", "#27282D"), 
                                                width=0, height=0, corner_radius=0, 
                                                font=(Font, 12))
                dni_de_usuario.place(relx=0.01, rely=0.65)


                S2.CTkFrame(contenedor_user, fg_color=("#3F4247", "#DEDEDE"), width=0, height=45, border_width=1).place(relx=0.2, rely=0.5, anchor="center") 


                rol_de_usuario = S2.CTkLabel(contenedor_user, text=rol, 
                                            fg_color=("#D6D3CE", "#27282D"), 
                                            width=0, height=0, corner_radius=0, 
                                            font=(Font, 14))
                rol_de_usuario.place(relx=0.26, rely=0.5, anchor="center")


                S2.CTkFrame(contenedor_user, fg_color=("#3F4247", "#DEDEDE"), width=0, height=45, border_width=1).place(relx=0.32, rely=0.5, anchor="center") 


                legajo_de_usuario = S2.CTkLabel(contenedor_user, text=id_legajo, 
                                                fg_color=("#D6D3CE", "#27282D"), 
                                                width=0, height=0, corner_radius=0, 
                                                font=(Font, 14))
                legajo_de_usuario.place(relx=0.34, rely=0.4)


                S2.CTkFrame(contenedor_user, fg_color=("#3F4247", "#DEDEDE"), width=0, height=45, border_width=1).place(relx=0.47, rely=0.5, anchor="center")


                fecha_ingresa_usuario = S2.CTkLabel(contenedor_user, text=fecha_ingreso, 
                                                    fg_color=("#D6D3CE", "#27282D"), 
                                                    width=0, height=0, corner_radius=0, 
                                                    font=(Font, 14))
                fecha_ingresa_usuario.place(relx=0.49, rely=0.4)

                S2.CTkFrame(contenedor_user, fg_color=("#3F4247", "#DEDEDE"), width=0, height=45, border_width=1).place(relx=0.61, rely=0.5, anchor="center")


                fecha_egreso_usuario = S2.CTkLabel(contenedor_user, text=fecha_egreso, 
                                                    fg_color=("#D6D3CE", "#27282D"), 
                                                    width=0, height=0, corner_radius=0, 
                                                    font=(Font, 14))
                fecha_egreso_usuario.place(relx=0.63, rely=0.4)


                S2.CTkFrame(contenedor_user, fg_color=("#3F4247", "#DEDEDE"), width=0, height=45, border_width=1).place(relx=0.75, rely=0.5, anchor="center")


                def actualizar_estado(id_legajo, fecha_egreso):
                    estado_usuario = obtener_estado_usuarios_sql(id_legajo)
                    fecha_egreso = obtener_fecha_egreso(id_legajo)

                    if estado_usuario == 'Activo':
                        desactivar_usuarios_sql(id_legajo)
                        fecha_egreso_usuario.configure(text=fecha_egreso)
                        database_reportes_insertar(self.legajo_creador, f"ha desactivado el usuario {id_legajo}")
                        estado_user.configure(text="Activar")

                    else:
                        activar_usuarios_sql(id_legajo)
                        fecha_egreso_usuario.configure(text=fecha_egreso)
                        database_reportes_insertar(self.legajo_creador, f"ha activado el usuario {id_legajo}")
                        estado_user.configure(text="Desactivar")

                    print(estado_usuario)
                    self.home.opcion_actual = None
                    self.home.cambiar_submenu("Usuarios")


                estado_usuario = obtener_estado_usuarios_sql(id_legajo)

                legajito = obtener_legajo_json()

                if id_legajo == 'U000000':
                    estado_user = None
                elif id_legajo == legajito:
                    estado_user = None
                else:
                    estado_user = S2.CTkButton(contenedor_user, text="Desactivar" if estado_usuario == "Activo" else "Activar", 
                                                fg_color="transparent", hover="disable", 
                                                width=0, height=10, corner_radius=10, text_color=("#000000", "#FFFFFF"),
                                                font=(Font, 14), command=lambda id_legajo=id_legajo: actualizar_estado(id_legajo, fecha_egreso))
                    estado_user.place(relx=0.87, rely=0.5, anchor="center")

                    estado_user.bind("<Enter>", lambda event, btn=estado_user: btn.configure(text_color=("#FFFFFF", "#000000"), fg_color=("#3F4247", "#DEDEDE")))
                    estado_user.bind("<Leave>", lambda event, btn=estado_user: btn.configure(text_color=("#000000", "#FFFFFF"), fg_color="transparent"))