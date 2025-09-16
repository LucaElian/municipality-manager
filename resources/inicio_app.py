from resources.imports_app import *
from database.database import database_dashboard_ticket_relevar, database_dashboard_ticket_problematica, database_dashboard_ticket_cantidad, database_dashboard_usuarios_estadistica, database_dashboard_usuario_cantidad

class InicioApp:
        def __init__(self, pantalla):
                S2.CTkLabel(pantalla, text="Inicio", font=(Font, 30), text_color=("#000000", "#FFFFFF")).place(relx=0.5, rely=0.05, anchor="center")

                contenedor_de_info_de_tickets = S2.CTkButton(pantalla, text="TICKETS", font=(Font, 18), text_color=("#000000", "#FFFFFF"), fg_color=("#70B0E0", "#1E2A3A"), border_width=1, border_color=("#1E2A3A", "#70B0E0"), hover="disabled", width=538, height=250, corner_radius=10, anchor="n", border_spacing=8)
                contenedor_de_info_de_tickets.place(relx=0.028, rely=0.18)

                S2.CTkLabel(contenedor_de_info_de_tickets, text="Relevar a", font=(Font, 14), text_color=("#000000", "#FFFFFF"), width=0, height=0).place(relx=0.03, rely=0.15)


                cantidad_sector_tickets = database_dashboard_ticket_relevar()
                total_sector_tickets = sum(cantidad_sector_tickets)
                categorias_sector = ["Sin Relev.", "Cap.Hum.", "Desar.", "B.Datos", "Redes", "Infra."]
                porcentajes_sector = [(cantidad_sector / total_sector_tickets * 100 if total_sector_tickets > 0 else 0) for cantidad_sector in cantidad_sector_tickets]


                for i, (categoria, porcentaje) in enumerate(zip(categorias_sector, porcentajes_sector)):
                        S2.CTkLabel(contenedor_de_info_de_tickets, text=categoria, font=(Font, 12), text_color=("#64656A"), width=0, height=0).place(relx=0.03, rely=0.265 + (i * 0.12))
                        S2.CTkFrame(contenedor_de_info_de_tickets, fg_color=("#1E2A3A", "#70B0E0"), width=porcentaje, height=12, border_width=1, corner_radius=2).place(relx=0.15, rely=0.27 + (i * 0.12))
                        S2.CTkLabel(contenedor_de_info_de_tickets, text=f"{round(float(porcentaje), 1)}%", font=(Font, 10), fg_color="transparent", text_color=("#1E2A3A", "#70B0E0"), width=0, height=0).place(relx=0.35, rely=0.27 + (i * 0.12))

#----------------

                S2.CTkFrame(contenedor_de_info_de_tickets, fg_color=("#3F4247", "#DEDEDE"), width=0, height=150, border_width=1).place(relx=0.5, rely=0.6, anchor="center")

#----------------

                S2.CTkLabel(contenedor_de_info_de_tickets, text="Problematica", font=(Font, 14), text_color=("#000000", "#FFFFFF"), width=0, height=0).place(relx=0.54, rely=0.15) 

                cantidad_problema_tickets = database_dashboard_ticket_problematica()
                total_problema_ticket = sum(cantidad_problema_tickets)
                categorias_problema = ["Alta Us.", "Baja Us.", "Error Imp.", "Error Con.", "Pro. Perm.", "Otro"]
                porcentajes_problema = [(cantidad_problema / total_problema_ticket * 100 if total_problema_ticket > 0 else 0) for cantidad_problema in cantidad_problema_tickets]

                for i, (categoria, porcentaje) in enumerate(zip(categorias_problema, porcentajes_problema)):
                        S2.CTkLabel(contenedor_de_info_de_tickets, text=categoria, font=(Font, 12), text_color=("#64656A"), width=0, height=0).place(relx=0.54, rely=0.265 + (i * 0.12))
                        S2.CTkFrame(contenedor_de_info_de_tickets, fg_color=("#1E2A3A", "#70B0E0"), width=porcentaje, height=12, border_width=1, corner_radius=2).place(relx=0.66, rely=0.27 + (i * 0.12))
                        S2.CTkLabel(contenedor_de_info_de_tickets, text=f"{round(float(porcentaje), 1)}%", font=(Font, 10), fg_color="transparent", text_color=("#1E2A3A", "#70B0E0"), width=0, height=0).place(relx=0.86, rely=0.27 + (i * 0.12))

#----------------

                total_tickets = database_dashboard_ticket_cantidad()

                contenedor_de_cantidad_de_tickets = S2.CTkButton(pantalla, text="Cantidad de tickets", font=(Font, 14), text_color=("#64656A"), fg_color=("#70B0E0", "#1E2A3A"), border_width=1, border_color=("#1E2A3A", "#70B0E0"), hover="disabled", width=200, height=75, corner_radius=10, anchor="s", border_spacing=10)
                contenedor_de_cantidad_de_tickets.place(relx=0.028, rely=0.66)
                S2.CTkLabel(contenedor_de_cantidad_de_tickets, text=total_tickets, font=(Font, 20), text_color=("#000000", "#FFFFFF"), justify="left", width=0, height=0).place(relx=0.5, rely=0.4, anchor="center")


                total_usuarios = database_dashboard_usuario_cantidad()

                contenedor_de_cantidad_de_usuarios = S2.CTkButton(pantalla, text="Cantidad de usuarios", font=(Font, 14), text_color=("#64656A"), fg_color=("#70B0E0", "#1E2A3A"), border_width=1, border_color=("#1E2A3A", "#70B0E0"), hover="disabled", width=200, height=75, corner_radius=10, anchor="s", border_spacing=10)
                contenedor_de_cantidad_de_usuarios.place(relx=0.028, rely=0.82)
                S2.CTkLabel(contenedor_de_cantidad_de_usuarios, text=total_usuarios, font=(Font, 20), text_color=("#000000", "#FFFFFF"), justify="left", width=0, height=0).place(relx=0.5, rely=0.4, anchor="center")

#----------------

                contenedor_de_info_de_usuarios = S2.CTkButton(pantalla, text="USUARIOS", font=(Font, 18), text_color=("#000000", "#FFFFFF"), fg_color=("#70B0E0", "#1E2A3A"), border_width=1, border_color=("#1E2A3A", "#70B0E0"), hover="disabled", width=325, height=165, corner_radius=10, anchor="n", border_spacing=10)
                contenedor_de_info_de_usuarios.place(relx=0.4, rely=0.66)

                users_rol, admins_rol, activo_estado, inactivo_estado = database_dashboard_usuarios_estadistica()
                roles = [users_rol, admins_rol]
                total_usuarios_rol = sum(roles)
                categorias_roles = ["User", "Admin"]
                porcentajes_rol = [(cantidad_rol / total_usuarios_rol * 100 if total_usuarios_rol > 0 else 0) for cantidad_rol in roles]

                S2.CTkLabel(contenedor_de_info_de_usuarios, text="Roles", font=(Font, 14), text_color=("#000000", "#FFFFFF"), width=0, height=0).place(relx=0.05, rely=0.2)

                for i, (categoria, porcentaje) in enumerate(zip(categorias_roles, porcentajes_rol)):
                        S2.CTkLabel(contenedor_de_info_de_usuarios, text=categoria, font=(Font, 12), text_color=("#64656A"), justify="left", width=0, height=0).place(relx=0.05, rely=0.32 + (i * 0.13))
                        S2.CTkFrame(contenedor_de_info_de_usuarios, fg_color=("#1E2A3A", "#70B0E0"), width=porcentaje * 2, height=12, border_width=1, corner_radius=2).place(relx=0.2, rely=0.325 + (i * 0.13))
                        S2.CTkLabel(contenedor_de_info_de_usuarios, text=f"{round(float(porcentaje), 1)}%", font=(Font, 10), fg_color="transparent", text_color=("#1E2A3A", "#70B0E0"), width=0, height=0).place(relx=0.83, rely=0.325 + (i * 0.13))

#----------------

                estados = [activo_estado, inactivo_estado]
                total_usuarios_estado = sum(estados)
                categorias_estados = ["Activo", "Inactivo"]
                porcentajes_estados = [(cantidad_estado / total_usuarios_estado * 100 if total_usuarios_estado > 0 else 0) for cantidad_estado in estados]

                S2.CTkLabel(contenedor_de_info_de_usuarios, text="Estado", font=(Font, 14), text_color=("#000000", "#FFFFFF"), width=0, height=0).place(relx=0.05, rely=0.59)

                for i, (categoria, porcentaje) in enumerate(zip(categorias_estados, porcentajes_estados)):
                        S2.CTkLabel(contenedor_de_info_de_usuarios, text=categoria, font=(Font, 12), text_color=("#64656A"), justify="left", width=0, height=0).place(relx=0.05, rely=0.71 + (i * 0.13))
                        S2.CTkFrame(contenedor_de_info_de_usuarios, fg_color=("#1E2A3A", "#70B0E0"), width=porcentaje * 2, height=12, border_width=1, corner_radius=2).place(relx=0.2, rely=0.72 + (i * 0.13))
                        S2.CTkLabel(contenedor_de_info_de_usuarios, text=f"{round(float(porcentaje), 1)}%", font=(Font, 10), fg_color="transparent", text_color=("#1E2A3A", "#70B0E0"), width=0, height=0).place(relx=0.83, rely=0.72 + (i * 0.13))
