"""Actividad 4 - Mensaje con eventos.

Ventana construida con CustomTkinter que practica el manejo de eventos con
el metodo bind(). El boton responde a tres eventos distintos:

<Button-1>          muestra u oculta el mensaje escrito
<Double-Button-1>   alterna el esquema de color de la ventana
<Return> (en Entry) envia el mensaje sin usar el raton
"""

import customtkinter

# Dos esquemas de color: el doble clic alterna entre ellos
ESQUEMAS = [
    {"fondo": "#D7E8E0", "tarjeta": "#F3F8F6", "titulo": "#2E4A7D",
     "acento": "#2E7D66", "borde": "#B6C7C1", "texto": "#22303A"},
    {"fondo": "#F6E4D7", "tarjeta": "#FFFAF5", "titulo": "#7D452E",
     "acento": "#C2703B", "borde": "#D9C3B0", "texto": "#3A2A22"},
]


class MensajeConEventos(customtkinter.CTk):
    """Ventana que muestra u oculta un mensaje segun el evento recibido."""

    def __init__(self):
        super().__init__()
        self.title("Mensaje con eventos")
        self.geometry("420x520")
        self.resizable(False, False)

        self.indice_esquema = 0
        self.mensaje_visible = False

        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=3)
        self.rowconfigure(1, weight=2)

        self._construir_area_mensaje()
        self._construir_area_captura()
        self._aplicar_esquema()

        # El evento <Return> del Entry hace lo mismo que el clic del boton
        self.entrada.bind("<Return>", self.al_presionar)

    # ------------------------------------------------------------------
    def _construir_area_mensaje(self):
        """Zona superior: titulo y recuadro donde aparece el mensaje."""
        self.marco_mensaje = customtkinter.CTkFrame(self, corner_radius=0)
        self.marco_mensaje.grid(row=0, column=0, sticky="nsew")
        self.marco_mensaje.columnconfigure(0, weight=1)
        self.marco_mensaje.rowconfigure(0, weight=1)
        self.marco_mensaje.rowconfigure(1, weight=2)

        self.titulo = customtkinter.CTkLabel(
            self.marco_mensaje, text="Mensaje",
            font=customtkinter.CTkFont(family="DejaVu Sans", size=22))
        self.titulo.grid(row=0, column=0, sticky="s")

        self.caja = customtkinter.CTkLabel(
            self.marco_mensaje, text="", width=200, height=150,
            corner_radius=10, border_width=2, wraplength=180,
            font=customtkinter.CTkFont(family="DejaVu Sans", size=14))
        self.caja.grid(row=1, column=0, sticky="n", pady=(12, 0))

    # ------------------------------------------------------------------
    def _construir_area_captura(self):
        """Zona inferior: caja de texto, boton y aviso del ultimo evento."""
        self.marco_captura = customtkinter.CTkFrame(self, corner_radius=0)
        self.marco_captura.grid(row=1, column=0, sticky="nsew")
        self.marco_captura.columnconfigure(0, weight=1)

        self.entrada = customtkinter.CTkEntry(
            self.marco_captura, width=230, height=32, corner_radius=8,
            placeholder_text="Escribe tu mensaje",
            font=customtkinter.CTkFont(family="DejaVu Sans", size=13))
        self.entrada.grid(row=0, column=0, pady=(26, 14))

        self.boton = customtkinter.CTkButton(
            self.marco_captura, text="Enviar", width=130, height=34,
            corner_radius=8,
            font=customtkinter.CTkFont(family="DejaVu Sans", size=14))
        self.boton.grid(row=1, column=0)
        self.boton.bind("<Button-1>", self.al_presionar)
        self.boton.bind("<Double-Button-1>", self.al_doble_clic)

        self.estado = customtkinter.CTkLabel(
            self.marco_captura, text="Ultimo evento: ninguno",
            font=customtkinter.CTkFont(family="DejaVu Sans", size=11))
        self.estado.grid(row=2, column=0, pady=(16, 0))

    # ------------------------------------------------------------------
    def _aplicar_esquema(self):
        """Pinta la ventana con el esquema de color activo."""
        c = ESQUEMAS[self.indice_esquema]
        self.configure(fg_color=c["fondo"])
        for marco in (self.marco_mensaje, self.marco_captura):
            marco.configure(fg_color=c["fondo"])
        self.titulo.configure(text_color=c["titulo"])
        self.caja.configure(fg_color=c["tarjeta"], border_color=c["borde"],
                            text_color=c["texto"])
        self.entrada.configure(fg_color=c["tarjeta"], border_color=c["borde"],
                               text_color=c["texto"])
        self.boton.configure(fg_color=c["acento"], hover_color=c["titulo"])
        self.estado.configure(text_color=c["titulo"])

    # ------------------------------------------------------------------
    def al_presionar(self, event):
        """<Button-1> o <Return>: alterna entre mostrar y borrar el mensaje."""
        origen = "tecla Enter" if event.keysym == "Return" else "clic en el boton"

        if self.mensaje_visible:
            self.caja.configure(text="")
            self.boton.configure(text="Enviar")
            self.mensaje_visible = False
            print(f"Evento por {origen}: mensaje borrado")
        else:
            texto = self.entrada.get().strip()
            if not texto:
                self.estado.configure(text="Ultimo evento: caja de texto vacia")
                print(f"Evento por {origen}: no hay texto que mostrar")
                return
            self.caja.configure(text=texto)
            self.boton.configure(text="Borrar")
            self.mensaje_visible = True
            print(f"Evento por {origen}: mensaje mostrado -> {texto}")
            self.entrada.delete(0, "end")

        self.estado.configure(text=f"Ultimo evento: {origen}")

    # ------------------------------------------------------------------
    def al_doble_clic(self, event):
        """<Double-Button-1>: cambia el esquema de color de la ventana."""
        self.indice_esquema = (self.indice_esquema + 1) % len(ESQUEMAS)
        self._aplicar_esquema()
        self.estado.configure(text="Ultimo evento: doble clic (cambio de color)")
        print(f"Evento <Double-Button-1>: esquema de color {self.indice_esquema}")


if __name__ == "__main__":
    customtkinter.set_appearance_mode("light")
    MensajeConEventos().mainloop()
