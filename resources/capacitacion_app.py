from resources.imports_app import *

class CapacitacionApp:
        def __init__(self, pantalla):
            S2.CTkLabel(pantalla, text="Capacitacion", font=(Font, 30), text_color=("#000000", "#FFFFFF")).place(relx=0.5, rely=0.05, anchor="center")


            self.valor_activo_capacitacion = 0
            capacitacion_frame = S2.CTkFrame(pantalla, border_width=1, fg_color=("#CCCCCC", "#333333"), border_color=("#BCBDB7", "#3F4247"), corner_radius=0, width=570, height=300)


            def ocultar_capacitacion(valor):
                
                capacitacion_frame.place(relx=0, rely=0.225)

                if self.valor_activo_capacitacion == valor:
                    valor = 0

                self.valor_activo_capacitacion = valor

                def ocultar_widgets(frame):
                    for widget in frame.winfo_children():
                        widget.destroy()

                if valor == 0:
                    capacitacion1.place(relx=0, rely=0.155)
                    capacitacion2.place(relx=0, rely=0.225)
                    capacitacion3.place(relx=0, rely=0.295)
                    capacitacion4.place(relx=0, rely=0.365)
                    capacitacion_frame.place_forget() 

                elif valor == 1:
                    ocultar_widgets(capacitacion_frame)

                    capacitacion1.place(relx=0, rely=0.155)
                    capacitacion2.place(relx=0, rely=0.765)
                    capacitacion3.place(relx=0, rely=0.835)
                    capacitacion4.place(relx=0, rely=0.905)

                    descripcion = S2.CTkLabel(capacitacion_frame, fg_color="transparent", font=(Font, 13), 
                    justify="left",  height=0, text_color=("#000000", "#FFFFFF"), 
                    text=f"Estimado equipo,\n\nNos complace anunciar que hemos completado la capacitación en los nuevos programas.\n\nEstos programas mejorarán la eficiencia y la experiencia del usuario en nuestras\n\noperaciones diarias. Para familiarizarse con estas herramientas, hemos preparado\n\nuna serie de videos instructivos que cubren todos los aspectos esenciales.\n\nLes recomendamos revisar estos materiales para aprovechar al máximo sus funcionalidades.\n\nA continuación, los enlaces a los videos:").place(relx=0.03, rely=0.05)

                    S2.CTkButton(capacitacion_frame, text="Video 1:\nIntroducción al programa", font=(Font, 13), fg_color="transparent", hover_color=("#D0CFCB", "#27282D"), text_color=("#000000", "#FFFFFF"), border_width=0, width=100, corner_radius=10, command=lambda:webbrowser.open("https://www.youtube.com/watch?v=WIcr6Xo04vk")).place(relx=0.02, rely=0.78)
                    S2.CTkButton(capacitacion_frame, text="Video 2:\nAlta y baja de usuarios", font=(Font, 13), fg_color="transparent", hover_color=("#D0CFCB", "#27282D"), text_color=("#000000", "#FFFFFF"), border_width=0, width=100, corner_radius=10, command=lambda:webbrowser.open("https://www.youtube.com/watch?v=BMWVm_sSGNo")).place(relx=0.4, rely=0.78)
                    S2.CTkButton(capacitacion_frame, text="Video 3:\nSistema de tickets", font=(Font, 13), fg_color="transparent", hover_color=("#D0CFCB", "#27282D"), text_color=("#000000", "#FFFFFF"), border_width=0, width=100, corner_radius=10, command=lambda:webbrowser.open("https://www.youtube.com/watch?v=chm3Ld1nwGY")).place(relx=0.75, rely=0.78)

                elif valor == 2: 
                    ocultar_widgets(capacitacion_frame)

                    capacitacion1.place(relx=0, rely=0.765)
                    capacitacion2.place(relx=0, rely=0.155)
                    capacitacion3.place(relx=0, rely=0.835)
                    capacitacion4.place(relx=0, rely=0.905)

                    S2.CTkLabel(capacitacion_frame, fg_color="transparent", font=(Font, 13), 
                    justify="left", height=0, text_color=("#000000", "#FFFFFF"), 
                    text=f"Bienvenido a nuestra segunda capacitación. Hoy nos enfocaremos en el programa SIGEMI,\n\nuna herramienta esencial para la gestión de expedientes municipales. Este programa nos\n\nproporciona una plataforma centralizada y fácil de usar que garantiza mayor eficiencia\n\nen nuestras tareas diarias. Además, su capacidad para integrarse con otros sistemas\n\nmunicipales lo convierte en una solución integral que se adapta perfectamente a nuestras\n\nnecesidades específicas.\n\nA continuación, los videos explicativos:").place(relx=0.03, rely=0.05)

                    S2.CTkButton(capacitacion_frame, text="Video 1:\nIntroducción a SIGEMI", font=(Font, 13), fg_color="transparent", hover_color=("#D8D7D2", "#27282D"), text_color=("#000000", "#FFFFFF"), border_width=0, width=100, corner_radius=10, command=lambda:webbrowser.open("https://www.youtube.com/watch?v=OTlVmfO_j0Q")).place(relx=0.02, rely=0.78)
                    S2.CTkButton(capacitacion_frame, text="Video 2:\nHerramientas de SIGEMI", font=(Font, 13), fg_color="transparent", hover_color=("#D8D7D2", "#27282D"), text_color=("#000000", "#FFFFFF"), border_width=0, width=100, corner_radius=10, command=lambda:webbrowser.open("https://www.youtube.com/watch?v=dSR8myPwUCw")).place(relx=0.365, rely=0.78)
                    S2.CTkButton(capacitacion_frame, text="Video 3:\nUso diario de SIGEMI", font=(Font, 13), fg_color="transparent", hover_color=("#D8D7D2", "#27282D"), text_color=("#000000", "#FFFFFF"), border_width=0, width=100, corner_radius=10, command=lambda:webbrowser.open("https://www.youtube.com/watch?v=w0Qqbevrldo")).place(relx=0.73, rely=0.78)
                    
                if valor == 3:
                    ocultar_widgets(capacitacion_frame)

                    capacitacion1.place(relx=0, rely=0.765)
                    capacitacion2.place(relx=0, rely=0.835)
                    capacitacion3.place(relx=0, rely=0.155)
                    capacitacion4.place(relx=0, rely=0.905)

                    S2.CTkLabel(capacitacion_frame, fg_color="transparent", font=(Font, 13), 
                    justify="left", height=0, text_color=("#000000", "#FFFFFF"), 
                    text=f"Bienvenido a nuestra tercera capacitación. Hoy nos enfocaremos en el programa RAFAM,\n\nuna herramienta esencial para la gestión financiera municipal. Este programa nos\n\nproporciona una plataforma que permite un seguimiento de los ingresos y gastos,\n\nasegurando una administración financiera más precisa y efectiva. Su capacidad para\n\ngenerar informes y análisis detallados lo convierte en una solución indispensable\n\npara nuestras necesidades contables y presupuestarias.\n\nA continuación, los videos explicativos:").place(relx=0.03, rely=0.05)

                    S2.CTkButton(capacitacion_frame, text="Video 1:\nIntroducción a RAFAM", font=(Font, 13), fg_color="transparent", hover_color=("#D8D7D2", "#27282D"), text_color=("#000000", "#FFFFFF"), border_width=0, width=100, corner_radius=10, command=lambda:webbrowser.open("https://www.youtube.com/watch?v=UaMBtjxvuMA")).place(relx=0.02, rely=0.78)
                    S2.CTkButton(capacitacion_frame, text="Video 2:\nHerramientas de RAFAM", font=(Font, 13), fg_color="transparent", hover_color=("#D8D7D2", "#27282D"), text_color=("#000000", "#FFFFFF"), border_width=0, width=100, corner_radius=10, command=lambda:webbrowser.open("https://www.youtube.com/watch?v=om_aRSx9YJY")).place(relx=0.365, rely=0.78)
                    S2.CTkButton(capacitacion_frame, text="Video 3:\nUso diario de RAFAM", font=(Font, 13), fg_color="transparent", hover_color=("#D8D7D2", "#27282D"), text_color=("#000000", "#FFFFFF"), border_width=0, width=100, corner_radius=10, command=lambda:webbrowser.open("https://www.youtube.com/watch?v=BKWt-j5YyzY")).place(relx=0.73, rely=0.78)

                if valor == 4:
                    ocultar_widgets(capacitacion_frame)

                    capacitacion1.place(relx=0, rely=0.765)
                    capacitacion2.place(relx=0, rely=0.835)
                    capacitacion3.place(relx=0, rely=0.905)
                    capacitacion4.place(relx=0, rely=0.155)

                    S2.CTkLabel(capacitacion_frame, fg_color="transparent", font=(Font, 13), 
                    justify="left", height=0, text_color=("#000000", "#FFFFFF"), 
                    text=f"Bienvenidos a nuestra última capacitación. Hoy nos enfocaremos en GDE,\n\nuna herramienta clave para la gestión eficiente de documentos en el ámbito municipal.\n\nproporciona una plataforma que garantiza la integridad y confidencialidad de la información,\n\nademás de permitir una colaboración más efectiva entre diferentes departamentos.\n\nA continuación, los videos explicativos:").place(relx=0.03, rely=0.05)


                    S2.CTkButton(capacitacion_frame, text="Video 1:\nIntroducción a GDE", font=(Font, 13), fg_color="transparent", hover_color=("#D8D7D2", "#27282D"), text_color=("#000000", "#FFFFFF"), border_width=0, width=100, corner_radius=10, command=lambda:webbrowser.open("https://www.youtube.com/watch?v=avIiGbLc3_A")).place(relx=0.02, rely=0.78)
                    S2.CTkButton(capacitacion_frame, text="Video 2:\nHerramientas de GDE", font=(Font, 13), fg_color="transparent", hover_color=("#D8D7D2", "#27282D"), text_color=("#000000", "#FFFFFF"), border_width=0, width=100, corner_radius=10, command=lambda:webbrowser.open("https://www.youtube.com/watch?v=gMrV-dFwS9A")).place(relx=0.365, rely=0.78)
                    S2.CTkButton(capacitacion_frame, text="Video 3:\nUso diario de GDE", font=(Font, 13), fg_color="transparent", hover_color=("#D8D7D2", "#27282D"), text_color=("#000000", "#FFFFFF"), border_width=0, width=100, corner_radius=10, command=lambda:webbrowser.open("https://www.youtube.com/watch?v=-T6ThDEySls")).place(relx=0.73, rely=0.78)


            capacitacion1 = S2.CTkButton(pantalla, text="Capacitacion 1: Introducción a gestor.", text_color=("#000000", "#FFFFFF"), fg_color=("#DAD7D2", "#27282D"), border_width=1, font=(Font, 16), hover_color=("#D0CFCB", "#2E3036"), border_color=("#BCBDB7", "#3F4247"), corner_radius=0, width=570, height=40, command=lambda: ocultar_capacitacion(1))
            capacitacion1.place(relx=0, rely=0.155)

            capacitacion2 = S2.CTkButton(pantalla, text="Capacitacion 2: Programa SIGEMI.", text_color=("#000000", "#FFFFFF"), fg_color=("#DAD7D2", "#27282D"), border_width=1, font=(Font, 16), hover_color=("#D0CFCB", "#2E3036"), border_color=("#BCBDB7", "#3F4247"), corner_radius=0, width=570, height=40, command=lambda: ocultar_capacitacion(2))
            capacitacion2.place(relx=0, rely=0.225)

            capacitacion3 = S2.CTkButton(pantalla, text="Capacitacion 3: Programa RAFAM.", text_color=("#000000", "#FFFFFF"), fg_color=("#DAD7D2", "#27282D"), border_width=1, font=(Font, 16), hover_color=("#D0CFCB", "#2E3036"), border_color=("#BCBDB7", "#3F4247"), corner_radius=0, width=570, height=40, command=lambda: ocultar_capacitacion(3))
            capacitacion3.place(relx=0, rely=0.295)

            capacitacion4 = S2.CTkButton(pantalla, text="Capacitacion 4: Programa GDE.", text_color=("#000000", "#FFFFFF"), fg_color=("#DAD7D2", "#27282D"), border_width=1, font=(Font, 16), hover_color=("#D0CFCB", "#2E3036"), border_color=("#BCBDB7", "#3F4247"), corner_radius=0, width=570, height=40, command=lambda: ocultar_capacitacion(4))
            capacitacion4.place(relx=0, rely=0.365) 