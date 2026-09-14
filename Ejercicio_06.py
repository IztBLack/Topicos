"""Actividad 6 - Diseno con IA.

Pantalla de inicio de sesion construida con CustomTkinter a partir de una
propuesta de diseno generada con IA: tarjeta blanca redondeada sobre un
fondo azul, con los controles acomodados dentro de la tarjeta usando pack.

Incluye validacion de campos vacios, comprobacion de credenciales, casilla
para revelar la contrasena y una lista desplegable para elegir el rol. Cada
aviso al usuario se da con messagebox.
"""

from tkinter import messagebox

import customtkinter

# Paleta tomada de la propuesta de diseno
COLORES = {
    "fondo": "#1F506E",
    "tarjeta": "#FFFFFF",
    "titulo": "#0F2A3D",
    "acento": "#1F8FCD",
    "acento_hover": "#1A79AC",
    "gris": "#93A7B3",
    "gris_hover": "#7D919D",
    "borde": "#CBDCE6",
    "texto": "#22303A",
}

# Credenciales registradas y roles disponibles
USUARIO = "mario"
CONTRASENA = "topicos2026"
ROLES = ["Seleccionar", "Administrador", "Docente", "Alumno"]


class InicioDeSesion(customtkinter.CTk):
    """Ventana de acceso con validacion de datos."""

    def __init__(self):
        super().__init__()
        self.title("Inicio de sesión")
        self.geometry("460x560")
        self.resizable(False, False)
        self.configure(fg_color=COLORES["fondo"])

        self._construir_tarjeta()

    # ------------------------------------------------------------------
    def _construir_tarjeta(self):
        """Tarjeta blanca centrada con todos los controles."""
        self.tarjeta = customtkinter.CTkFrame(
            self, corner_radius=24, fg_color=COLORES["tarjeta"])
        self.tarjeta.pack(expand=True, fill="both", padx=30, pady=30)

        self.titulo = customtkinter.CTkLabel(
            self.tarjeta, text="Login", text_color=COLORES["titulo"],
            font=customtkinter.CTkFont(family="DejaVu Sans", size=34,
                                       weight="bold"))
        self.titulo.pack(pady=(34, 26))

        self.entrada_usuario = customtkinter.CTkEntry(
            self.tarjeta, width=260, height=40, corner_radius=20,
            placeholder_text="Ingresar usuario...",
            fg_color=COLORES["tarjeta"], border_color=COLORES["borde"],
            text_color=COLORES["texto"],
            font=customtkinter.CTkFont(family="DejaVu Sans", size=14))
        self.entrada_usuario.pack(pady=(0, 14))

        self.entrada_contrasena = customtkinter.CTkEntry(
            self.tarjeta, width=260, height=40, corner_radius=20, show="*",
            placeholder_text="Ingresar password...",
            fg_color=COLORES["tarjeta"], border_color=COLORES["borde"],
            text_color=COLORES["texto"],
            font=customtkinter.CTkFont(family="DejaVu Sans", size=14))
        self.entrada_contrasena.pack(pady=(0, 14))

        self.mostrar = customtkinter.CTkCheckBox(
            self.tarjeta, text="Mostrar contraseña",
            text_color=COLORES["titulo"], fg_color=COLORES["acento"],
            hover_color=COLORES["acento_hover"],
            border_color=COLORES["borde"], corner_radius=6,
            command=self.al_cambiar_casilla,
            font=customtkinter.CTkFont(family="DejaVu Sans", size=13,
                                       weight="bold"))
        self.mostrar.pack(anchor="w", padx=40, pady=(0, 18))

        self.etiqueta_rol = customtkinter.CTkLabel(
            self.tarjeta, text="Rol", text_color=COLORES["titulo"],
            font=customtkinter.CTkFont(family="DejaVu Sans", size=14,
                                       weight="bold"))
        self.etiqueta_rol.pack(anchor="w", padx=40)

        self.rol = customtkinter.CTkOptionMenu(
            self.tarjeta, values=ROLES, width=260, height=38,
            corner_radius=8, fg_color=COLORES["tarjeta"],
            button_color=COLORES["acento"],
            button_hover_color=COLORES["acento_hover"],
            text_color=COLORES["texto"],
            font=customtkinter.CTkFont(family="DejaVu Sans", size=14))
        self.rol.set("Seleccionar")
        self.rol.pack(pady=(8, 26))

        self.marco_botones = customtkinter.CTkFrame(
            self.tarjeta, fg_color="transparent")
        self.marco_botones.pack()

        self.boton_ingresar = customtkinter.CTkButton(
            self.marco_botones, text="Ingresar", width=130, height=42,
            corner_radius=10, fg_color=COLORES["acento"],
            hover_color=COLORES["acento_hover"],
            command=self.al_ingresar,
            font=customtkinter.CTkFont(family="DejaVu Sans", size=15,
                                       weight="bold"))
        self.boton_ingresar.pack(side="left", padx=(0, 12))

        self.boton_cancelar = customtkinter.CTkButton(
            self.marco_botones, text="Cancelar", width=130, height=42,
            corner_radius=10, fg_color=COLORES["gris"],
            hover_color=COLORES["gris_hover"],
            command=self.al_cancelar,
            font=customtkinter.CTkFont(family="DejaVu Sans", size=15,
                                       weight="bold"))
        self.boton_cancelar.pack(side="left")

    # ------------------------------------------------------------------
    def al_cambiar_casilla(self):
        """Revela u oculta los caracteres de la contrasena."""
        visible = bool(self.mostrar.get())
        self.entrada_contrasena.configure(show="" if visible else "*")
        print(f"Mostrar contraseña: {'si' if visible else 'no'}")

    # ------------------------------------------------------------------
    def al_ingresar(self):
        """Valida los campos y comprueba las credenciales."""
        usuario = self.entrada_usuario.get().strip()
        contrasena = self.entrada_contrasena.get().strip()
        rol = self.rol.get()

        if not usuario or not contrasena or rol == "Seleccionar":
            messagebox.showwarning("Campos incompletos",
                                   "Por favor, completa todos los campos.")
            print("Validacion: campos incompletos")
            return

        if usuario != USUARIO or contrasena != CONTRASENA:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos.")
            print(f"Acceso denegado para {usuario}")
            return

        messagebox.showinfo("Login", f"Bienvenido {usuario}\nRol: {rol}")
        print(f"Acceso concedido a {usuario} con rol {rol}")

    # ------------------------------------------------------------------
    def al_cancelar(self):
        """Limpia la ventana y la deja como al abrirla."""
        self.entrada_usuario.delete(0, "end")
        self.entrada_contrasena.delete(0, "end")
        self.mostrar.deselect()
        self.entrada_contrasena.configure(show="*")
        self.rol.set("Seleccionar")
        print("Formulario cancelado")


if __name__ == "__main__":
    customtkinter.set_appearance_mode("light")
    InicioDeSesion().mainloop()
