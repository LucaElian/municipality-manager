from resources.imports_app import *

class Errores(S2.CTkToplevel):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        x = (self.winfo_screenwidth() // 2) - (200 // 2)
        y = (self.winfo_screenheight() // 2) - (150 // 2)
        self.geometry(f"200x150+{x}+{y}")
        self.resizable(False, False)
        self.grab_set() 
        
    def anuncios(self, text_var):
        self.title("Error")
        
        S2.CTkLabel(self, text=text_var, font=(Font, 16), text_color=("#000000", "#FFFFFF")).place(relx=0.5, rely=0.4, anchor="center")
        
        self.salir_boton = S2.CTkButton(self, text="Cerrar", font=(Font, 15), text_color=("#FFFFFF", "#000000"), fg_color=("#000000", "#FFFFFF"), hover="disable", cursor="hand2", command=self.destroy)
        self.salir_boton.place(relx=0.5, rely=0.8, anchor="center")