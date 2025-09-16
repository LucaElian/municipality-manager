from database.database import *
from resources.herrero import HomeApp
from resources.errores import Errores
from resources.imports_app import *

class LoginApp(S2.CTk):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        try:
            with open('sesion_activa.json', 'r') as json_file:
                legajo = json.load(json_file)['legajo']
                if legajo: 
                    self.destroy()
                    homeapp = HomeApp()
                    homeapp.mainloop()
        except (FileNotFoundError, json.JSONDecodeError):
            pass

        x = (self.winfo_screenwidth() // 2) - (400 // 2)
        y = (self.winfo_screenheight() // 2) - (450 // 2)
        self.geometry(f"350x500+{x}+{y}")
        self.resizable(False, False)
        self.title("Inicio de sesión")
        self.login()

    def login(self):
        def verificacion(): 
            legajo = "U" + self.id_entry.get()
            contraseña = self.contraseña_entry.get()

            existe = verificar_login_sql(legajo, contraseña)

            if existe:
                with open('sesion_activa.json', 'w') as json_file:
                    json.dump({
                        'legajo': legajo
                    },json_file)
                self.destroy()
                homeapp = HomeApp()
                homeapp.mainloop()

            else: 
                aviso = Errores(self)
                aviso.anuncios("Usuario incorrecto")


        def filtro(*args):
            id = self.id_var.get()
            contraseña = self.contraseña_var.get()

            if not id.isdigit(): # Si no es un digito lo borra.
                self.id_var.set(''.join(filter(str.isdigit, id)))

            if len(id) > 6 or len(contraseña) > 20: # Si el id tiene + de 6 caracteres o la contraseña + de 20 ese ultimo caracter es borrado.
                self.id_var.set(id[:6])
                self.contraseña_var.set(contraseña[:20])

            if len(id) < 6: # Si la contraseña es - a 6 digitos se muestra un cartel de alerta.
                self.aviso.place(relx=0.05, rely=0.555) 
            else:
                self.aviso.place_forget()

            if len(id) in [6, 7] and len(contraseña) >= 4: # Si id entre 6 y 7 [realmente solo va a poder 6, pero hay una probabilidad de error] y contraseña tiene 4 o + digitos, se puede usar el boton de login.
                self.ingresar_boton.configure(fg_color="#FFFFFF", state="normal", hover_color="#8A8A8A")

            else:
                self.ingresar_boton.configure(fg_color="#C4171E", state="disabled")


        self.id_var = S2.StringVar()
        self.contraseña_var = S2.StringVar()

        foto_user_img = S2.CTkImage(Image.open('./imagenes/icon.png'), size=(130,130))
        S2.CTkLabel(self, image=foto_user_img, text="").place(relx=0.5, rely=0.2, anchor="center")


        print("HOLA MUDNOasdsadsadadawda")
        S2.CTkLabel(self, text="LOGIN", font=(Font, 22)).place(relx=0.05, rely=0.35)



        S2.CTkLabel(self, text="Legajo", font=(Font, 11), text_color="#8A8A8A").place(relx=0.05, rely=0.44)
        self.id_entry = S2.CTkEntry(self, width=320, height=25, font=(Font, 15), fg_color="transparent", border_width=0, textvariable=self.id_var) 
        self.id_entry.place(relx=0.07, rely=0.5)
        S2.CTkLabel(self, text="U", width=0, height=0, font=(Font, 15), text_color="#8A8A8A").place(relx=0.05, rely=0.505)
        self.aviso = S2.CTkButton(self, text="*Obligatoriamente 6 numeros", width=0, height=0, 
                                    fg_color="transparent", border_width=0, hover="disable", text_color="#C4171E", font=(Font, 10))
        self.aviso.place(relx=0.05, rely=0.555)
        self.id_var.trace_add("write", filtro) # Cada que se escribe un dato se comprueba si ya se cumple la condicion. 
        S2.CTkFrame(self, width=110, height=1, fg_color="#8A8A8A", border_width=1).place(relx=0.05, rely=0.55) 



        S2.CTkLabel(self, text="Password", font=(Font, 11), text_color="#8A8A8A").place(relx=0.05, rely=0.61)
        self.contraseña_entry = S2.CTkEntry(self, width=320, height=25, font=(Font, 20), fg_color="transparent", border_width=0, show="\u2022", textvariable=self.contraseña_var)
        self.contraseña_entry.place(relx=0.03, rely=0.67)
        self.contraseña_var.trace_add("write", filtro)
        S2.CTkFrame(self, width=320, height=1, fg_color="#8A8A8A", border_width=1).place(relx=0.05, rely=0.72) 



        self.ingresar_boton = S2.CTkButton(self, text="Ingresar", height=30, 
                                            corner_radius=10, font=("Proxima Soft", 15), 
                                            state="disabled", text_color="#000000", fg_color="#C4171E", command=verificacion)
        self.ingresar_boton.place(relx=0.5, rely=0.85, anchor="center")



        self.mainloop()



if __name__ == "__main__":
    crear_tablas()
    agregar_administrador()

    app = LoginApp()
    app.login()