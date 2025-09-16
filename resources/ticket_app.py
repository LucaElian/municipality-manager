from resources.imports_app import *
from database.database import obtener_legajo_json, database_recojer_datos_ticket, database_ticket_ingresar, database_reportes_insertar

class TicketApp:
    def __init__(self, pantalla, home):
        self.home = home
        S2.CTkLabel(pantalla, text="Ticket", font=(Font, 30), text_color=("#000000", "#FFFFFF")).place(relx=0.5, rely=0.05, anchor="center")

        legajo = obtener_legajo_json()
        ticket_cantidad, usuario = database_recojer_datos_ticket(legajo)


        def id_actualizar():
            comprobaciones()
            
            ticket_cantidad_str = str(ticket_cantidad).zfill(6)
            if int(ticket_cantidad_str) > 999999:
                ticket_cantidad_str = "000001"
            self.entry_ticket.insert(0, f"# {ticket_cantidad_str}") # Para que en vez de 0 aparezca 000000 y quede esteticamente mejor.
            self.home.cambiar_submenu("Inicio") # Nos mande despues de hacer el ticket al inicio.

        
        def comprobaciones(*args):
            legajo = self.entry_id.get()
            relevar = self.optionmenu_relevar.get()
            problematica = self.optionmenu_problematica.get()
            descripcion = self.textbox_descripcion.get("1.0", "end")
            
            id_ticket = database_ticket_ingresar(legajo, relevar, problematica, descripcion)
            ticket_cantidad_str = str(id_ticket).zfill(6)
            id_ticket_r = f"# {ticket_cantidad_str}" 

            database_reportes_insertar(legajo, f"ha creado el ticket {id_ticket_r}")

        S2.CTkLabel(pantalla, text="ID ticket", font=(Font, 20), text_color=("#3F4247", "#DEDEDE")).place(relx=0.04, rely=0.15)
        self.entry_ticket = S2.CTkEntry(pantalla, fg_color="transparent", border_width=0, font=(Font, 17), text_color=("#A1A19F", "#565A61"))
        self.entry_ticket.place(relx=0.04, rely=0.2)
        self.entry_ticket.insert(0, f"# {str(ticket_cantidad).zfill(6)}") # FALTA BASE DE DATOS. Muestra el n° del ticket.
        self.entry_ticket.configure(state="disabled") # No sera posible modificarlos, seran quietos.
        S2.CTkFrame(pantalla, fg_color=("#3F4247", "#DEDEDE"), width=140, height=0, border_width=1).place(relx=0.04, rely=0.245)


        S2.CTkLabel(pantalla, text="User", font=(Font, 20), text_color=("#3F4247", "#DEDEDE")).place(relx=0.385, rely=0.15)
        self.entry_user = S2.CTkEntry(pantalla, fg_color="transparent", border_width=0, font=(Font, 17), text_color=("#A1A19F", "#565A61"))
        self.entry_user.place(relx=0.385, rely=0.2)
        self.entry_user.insert(0, usuario) # Muestra el user del que realiza el ticket.
        self.entry_user.configure(state="disabled")
        S2.CTkFrame(pantalla, fg_color=("#3F4247", "#DEDEDE"), width=140, height=0, border_width=1).place(relx=0.385, rely=0.245)



        S2.CTkLabel(pantalla, text="Legajo", font=(Font, 20), text_color=("#3F4247", "#DEDEDE")).place(relx=0.72, rely=0.15)
        self.entry_id = S2.CTkEntry(pantalla, fg_color="transparent", border_width=0, font=(Font, 17), text_color=("#A1A19F", "#565A61"), show="\u2022")
        self.entry_id.place(relx=0.72, rely=0.2)
        self.entry_id.insert(0, legajo) # Muestra el legajo del que realiza el ticket.
        self.entry_id.configure(state="disabled")
        S2.CTkFrame(pantalla, fg_color=("#3F4247", "#DEDEDE"), width=140, height=0, border_width=1).place(relx=0.72, rely=0.245)




        S2.CTkLabel(pantalla, text="Relevar a", font=(Font, 20), text_color=("#3F4247", "#DEDEDE")).place(relx=0.04, rely=0.3)
        self.optionmenu_relevar = S2.CTkOptionMenu(pantalla, font=(Font, 17), corner_radius=10, fg_color=("#C3C3C3", "#3C3C3C"), text_color=("#000000", "#FFFFFF"), button_color=("#CDCDCD", "#323232"), button_hover_color=("#CDCDCD", "#323232"), dropdown_font=(Font, 14), values=["Sin relevamiento", "Capital Humano", "Desarrollo", "Base de datos", "Redes", "Infraestructura"])
        self.optionmenu_relevar.place(relx=0.04, rely=0.35)

        S2.CTkLabel(pantalla, text="Problematica", font=(Font, 20), text_color=("#3F4247", "#DEDEDE")).place(relx=0.385, rely=0.3)
        self.optionmenu_problematica = S2.CTkOptionMenu(pantalla, font=(Font, 17), width=310, corner_radius=10, fg_color=("#C3C3C3", "#3C3C3C"), text_color=("#000000", "#FFFFFF"), button_color=("#CDCDCD", "#323232"), button_hover_color=("#CDCDCD", "#323232"), dropdown_font=(Font, 14), values=["Alta de usuarios", "Baja de usuarios", "Error de impresora", "Error de conectividad", "Problema de permisos", "Otro"])
        self.optionmenu_problematica.place(relx=0.385, rely=0.35)

        S2.CTkLabel(pantalla, text="Descripcion", font=(Font, 20), text_color=("#3F4247", "#DEDEDE")).place(relx=0.04, rely=0.45)
        self.textbox_descripcion = S2.CTkTextbox(pantalla, width=530, height=150, font=(Font, 16), wrap="word")
        self.textbox_descripcion.place(relx=0.04, rely=0.5)



        self.boton_confirmar_ticket = S2.CTkButton(pantalla, text="Confirmar", font=(Font, 20), text_color=("#FFFFFF", "#000000"), 
                                                    fg_color=("#000000", "#FFFFFF"), hover_color="#8A8A8A", width=200, height=30, 
                                                    command=id_actualizar)
        self.boton_confirmar_ticket.place(relx=0.5, rely=0.9, anchor="center")