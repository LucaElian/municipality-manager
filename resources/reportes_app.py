from resources.imports_app import *
from database.database import database_reportes_recoger, filtrar_reportes_sql
from datetime import datetime, timedelta

class ReportesApp:
    def __init__(self, pantalla):
        S2.CTkLabel(pantalla, text="Reportes", font=(Font, 30), text_color=("#000000", "#FFFFFF")).place(relx=0.5, rely=0.05, anchor="center")

        lista_reportes = S2.CTkScrollableFrame(pantalla, width=350, height=450)
        lista_reportes.place(relx=0.02, rely=0.15)

        reportes = database_reportes_recoger()

        filtro_var = S2.IntVar(value=1)

        def actualizar_lista_reportes(reportes):
            for widget in lista_reportes.winfo_children():
                widget.destroy()

            # Agregar los nuevos reportes filtrados
            for i, datos in enumerate(reportes):
                id_legajo, id_ticket, fecha, accion = datos

                contenedor_reportes = S2.CTkFrame(lista_reportes, fg_color=("#D6D3CE", "#27282D"), 
                                                    border_width=1, border_color=("#3F4247", "#DEDEDE"), 
                                                    width=350, height=70)
                contenedor_reportes.grid(row=i, column=0, pady=5)

                S2.CTkLabel(contenedor_reportes, text=f"{id_legajo} {accion} {f'(# {id_ticket})' if id_ticket else ''}", 
                                                fg_color=("#D6D3CE", "#27282D"), 
                                                width=0, height=0, corner_radius=0, 
                                                font=(Font, 14), justify="left").place(relx=0.03, rely=0.2)

                fecha = (datetime.strptime(fecha, "%Y-%m-%d %H:%M:%S") - timedelta(hours=3)).strftime("%d-%m-%Y %H:%M:%S")
                S2.CTkLabel(contenedor_reportes, text=f"{fecha}", 
                            fg_color=("#D6D3CE", "#27282D"), 
                            width=0, height=0, corner_radius=0, 
                            font=(Font, 12)).place(relx=0.03, rely=0.65)

        def actualizar_checkbox():
            if filtro_var.get() == 1:
                checkbox_nofiltro_ticket_reporte.select() 
                checkbox_filtro_ticket_reporte.deselect()
                checkbox_filtro_ticket_reporte.configure(state="normal")
                checkbox_nofiltro_ticket_reporte.configure(state="disabled")


                checkbox_crea_ticket_reporte.select() 
                checkbox_crea_usuario_reporte.select() 
                checkbox_modifica_usuario_reporte.select() 
                checkbox_todos_reporte.select()

                filtrar_reportes()

                checkbox_crea_ticket_reporte.place_forget()
                checkbox_crea_usuario_reporte.place_forget()
                checkbox_modifica_usuario_reporte.place_forget()
                checkbox_todos_reporte.place_forget()

            elif filtro_var.get() == 0:
                checkbox_filtro_ticket_reporte.select()
                checkbox_nofiltro_ticket_reporte.deselect()
                checkbox_nofiltro_ticket_reporte.configure(state="normal")
                checkbox_filtro_ticket_reporte.configure(state="disabled")

                checkbox_crea_ticket_reporte.place(relx=0.15, rely=0.41)
                checkbox_crea_usuario_reporte.place(relx=0.15, rely=0.54)
                checkbox_modifica_usuario_reporte.place(relx=0.15, rely=0.67)
                checkbox_todos_reporte.place(relx=0.15, rely=0.8)
                checkbox_crea_ticket_reporte.select() 
                checkbox_crea_usuario_reporte.select() 
                checkbox_modifica_usuario_reporte.select() 
                checkbox_todos_reporte.select()

        def filtrar_reportes():
                crear_ticket = checkbox_crea_ticket_reporte.get()
                crear_usuario = checkbox_crea_usuario_reporte.get()
                modificar_usuario = checkbox_modifica_usuario_reporte.get()
                desactivar_usuario = checkbox_todos_reporte.get()

                # Llamar a la función que filtra los reportes
                reportes_filtrados = filtrar_reportes_sql(crear_ticket, crear_usuario, modificar_usuario, desactivar_usuario)

                # Actualizar la interfaz con los reportes filtrados
                actualizar_lista_reportes(reportes_filtrados) 


        for i, (id_legajo, id_ticket, fecha, accion) in enumerate(reportes):
            contenedor_reportes = S2.CTkFrame(lista_reportes, fg_color=("#D6D3CE", "#27282D"), 
                                                border_width=1, border_color=("#3F4247", "#DEDEDE"), 
                                                width=350, height=70)
            contenedor_reportes.grid(row=i, column=0, pady=5)

            S2.CTkLabel(contenedor_reportes, text=f"{id_legajo} {accion} {f'(# {id_ticket})' if id_ticket else ''}", 
                                            fg_color=("#D6D3CE", "#27282D"), 
                                            width=0, height=0, corner_radius=0, 
                                            font=(Font, 14), justify="left").place(relx=0.03, rely=0.2)

            fecha = (datetime.strptime(fecha, "%Y-%m-%d %H:%M:%S") - timedelta(hours=3)).strftime("%d-%m-%Y %H:%M:%S")

            S2.CTkLabel(contenedor_reportes, text=f"{fecha}", 
                fg_color=("#D6D3CE", "#27282D"), 
                width=0, height=0, corner_radius=0, 
                font=(Font, 12)).place(relx=0.03, rely=0.65)


        frame_filtrar = S2.CTkFrame(pantalla, fg_color=("#D6D3CE", "#27282D"), 
                                            border_width=1, border_color=("#3F4247", "#DEDEDE"), 
                                            width=170, height=300)
        frame_filtrar.place(relx=0.685, rely=0.155)

        S2.CTkLabel(frame_filtrar, text="Filtrar", text_color=("#000000", "#FFFFFF"), font=(Font, 16)).place(relx=0.5, rely=0.05, anchor="center")


        checkbox_nofiltro_ticket_reporte = S2.CTkCheckBox(frame_filtrar, text=f"Sin Filtro", font=(Font, 14), variable=filtro_var, onvalue=1, offvalue=1, text_color=("#000000", "#FFFFFF"), fg_color=("#FFFFFF", "#000000"), checkbox_width=20, checkbox_height=20, command=actualizar_checkbox)
        checkbox_nofiltro_ticket_reporte.place(relx=0.1, rely=0.12)

        checkbox_filtro_ticket_reporte = S2.CTkCheckBox(frame_filtrar, text=f"Con Filtro", font=(Font, 14), variable=filtro_var, onvalue=0, offvalue=0, text_color=("#000000", "#FFFFFF"), fg_color=("#FFFFFF", "#000000"), checkbox_width=20, checkbox_height=20, command=actualizar_checkbox)
        checkbox_filtro_ticket_reporte.place(relx=0.1, rely=0.26)

        checkbox_crea_ticket_reporte = S2.CTkCheckBox(frame_filtrar, text=f"Creó ticket", font=(Font, 13), text_color=("#000000", "#FFFFFF"), fg_color=("#FFFFFF", "#000000"), checkbox_width=16, checkbox_height=16, command=filtrar_reportes)

        checkbox_crea_usuario_reporte = S2.CTkCheckBox(frame_filtrar, text=f"Creó usuario", font=(Font, 13), text_color=("#000000", "#FFFFFF"), fg_color=("#FFFFFF", "#000000"), checkbox_width=16, checkbox_height=16, command=filtrar_reportes)

        checkbox_modifica_usuario_reporte = S2.CTkCheckBox(frame_filtrar, text=f"Activó usuario", font=(Font, 13), text_color=("#000000", "#FFFFFF"), fg_color=("#FFFFFF", "#000000"), checkbox_width=16, checkbox_height=16, command=filtrar_reportes)

        checkbox_todos_reporte = S2.CTkCheckBox(frame_filtrar, text=f"Desactivó usuario", font=(Font, 13), text_color=("#000000", "#FFFFFF"), fg_color=("#FFFFFF", "#000000"), checkbox_width=16, checkbox_height=16, command=filtrar_reportes)

        actualizar_checkbox()
