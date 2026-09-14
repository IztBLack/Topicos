"""Actividad 5 - Calculadora.

Calculadora de cuatro operaciones construida con CustomTkinter. La ventana
se divide en dos contenedores: arriba el visor, que muestra la operacion en
curso y el resultado, y abajo el teclado de botones colocado con grid.

Ademas de las cuatro operaciones basicas incluye porcentaje, borrado de un
digito (<-) y reinicio total (C). La division entre cero no interrumpe el
programa: se atrapa y se avisa en el visor.
"""

import customtkinter

# Paleta de la ventana
COLORES = {
    "fondo": "#D7E8E0",
    "tarjeta": "#F3F8F6",
    "visor": "#22303A",
    "acento": "#2E7D66",
    "borrar": "#C0563E",
    "igual": "#2E4A7D",
    "texto": "#22303A",
    "texto_visor": "#FFFFFF",
    "borde": "#B6C7C1",
}

# Distribucion del teclado: (texto, fila, columna, ancho en columnas, tipo)
TECLAS = [
    ("C", 0, 0, 1, "borrar"), ("<-", 0, 1, 1, "borrar"),
    ("%", 0, 2, 1, "operador"), ("/", 0, 3, 1, "operador"),
    ("7", 1, 0, 1, "numero"), ("8", 1, 1, 1, "numero"),
    ("9", 1, 2, 1, "numero"), ("*", 1, 3, 1, "operador"),
    ("4", 2, 0, 1, "numero"), ("5", 2, 1, 1, "numero"),
    ("6", 2, 2, 1, "numero"), ("-", 2, 3, 1, "operador"),
    ("1", 3, 0, 1, "numero"), ("2", 3, 1, 1, "numero"),
    ("3", 3, 2, 1, "numero"), ("+", 3, 3, 1, "operador"),
    ("0", 4, 0, 1, "numero"), (".", 4, 1, 1, "numero"),
    ("=", 4, 2, 2, "igual"),
]


class Calculadora(customtkinter.CTk):
    """Ventana de la calculadora y toda su logica de operacion."""

    def __init__(self):
        super().__init__()
        self.title("Calculadora")
        self.geometry("380x560")
        self.resizable(False, False)
        self.configure(fg_color=COLORES["fondo"])

        # Estado de la calculadora
        self.actual = "0"          # lo que se esta capturando
        self.acumulado = None      # primer operando ya confirmado
        self.operacion = None      # operacion pendiente
        self.reiniciar_captura = False

        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=2)
        self.rowconfigure(1, weight=5)

        self._construir_visor()
        self._construir_teclado()

    # ------------------------------------------------------------------
    def _construir_visor(self):
        """Zona superior: la operacion en curso y el resultado."""
        self.marco_visor = customtkinter.CTkFrame(
            self, corner_radius=16, fg_color=COLORES["visor"])
        self.marco_visor.grid(row=0, column=0, sticky="nsew",
                              padx=16, pady=(16, 8))
        self.marco_visor.columnconfigure(0, weight=1)
        self.marco_visor.rowconfigure(0, weight=1)
        self.marco_visor.rowconfigure(1, weight=2)

        self.etiqueta_operacion = customtkinter.CTkLabel(
            self.marco_visor, text="", anchor="e", text_color="#9BB0BC",
            font=customtkinter.CTkFont(family="DejaVu Sans", size=14))
        self.etiqueta_operacion.grid(row=0, column=0, sticky="sew",
                                     padx=18, pady=(10, 0))

        self.etiqueta_resultado = customtkinter.CTkLabel(
            self.marco_visor, text="0", anchor="e",
            text_color=COLORES["texto_visor"],
            font=customtkinter.CTkFont(family="DejaVu Sans", size=38))
        self.etiqueta_resultado.grid(row=1, column=0, sticky="new",
                                     padx=18, pady=(0, 12))

    # ------------------------------------------------------------------
    def _construir_teclado(self):
        """Zona inferior: la tarjeta con los botones."""
        self.marco_teclado = customtkinter.CTkFrame(
            self, corner_radius=16, fg_color=COLORES["tarjeta"])
        self.marco_teclado.grid(row=1, column=0, sticky="nsew",
                                padx=16, pady=(8, 16))
        for columna in range(4):
            self.marco_teclado.columnconfigure(columna, weight=1)
        for fila in range(5):
            self.marco_teclado.rowconfigure(fila, weight=1)

        for texto, fila, columna, ancho, tipo in TECLAS:
            boton = customtkinter.CTkButton(
                self.marco_teclado, text=texto, corner_radius=10,
                fg_color=self._color_de(tipo),
                hover_color=self._color_hover(tipo),
                text_color=COLORES["texto"] if tipo == "numero" else "#FFFFFF",
                border_width=1 if tipo == "numero" else 0,
                border_color=COLORES["borde"],
                font=customtkinter.CTkFont(family="DejaVu Sans", size=18),
                command=lambda t=texto: self.al_pulsar(t))
            boton.grid(row=fila, column=columna, columnspan=ancho,
                       sticky="nsew", padx=5, pady=5)

    # ------------------------------------------------------------------
    @staticmethod
    def _color_de(tipo):
        """Color de fondo que le toca a cada tipo de tecla."""
        return {"numero": COLORES["tarjeta"], "operador": COLORES["acento"],
                "borrar": COLORES["borrar"], "igual": COLORES["igual"]}[tipo]

    @staticmethod
    def _color_hover(tipo):
        """Color al pasar el raton por encima."""
        return {"numero": "#E4EDEA", "operador": "#25604F",
                "borrar": "#9C4430", "igual": "#243C66"}[tipo]

    # ------------------------------------------------------------------
    def al_pulsar(self, tecla):
        """Reparte cada tecla hacia la accion que le corresponde."""
        if tecla.isdigit() or tecla == ".":
            self._capturar(tecla)
        elif tecla == "C":
            self._reiniciar()
        elif tecla == "<-":
            self._borrar_digito()
        elif tecla == "%":
            self._porcentaje()
        elif tecla == "=":
            self._resolver()
        else:
            self._guardar_operacion(tecla)

    # ------------------------------------------------------------------
    def _capturar(self, tecla):
        """Agrega un digito o el punto decimal al numero en captura."""
        if self.reiniciar_captura:
            self.actual = "0"
            self.reiniciar_captura = False

        if tecla == ".":
            if "." in self.actual:
                return
            self.actual += "."
        elif self.actual == "0":
            self.actual = tecla
        else:
            self.actual += tecla

        self._mostrar(self.actual)

    # ------------------------------------------------------------------
    def _guardar_operacion(self, operacion):
        """Guarda el primer operando y deja la operacion pendiente."""
        self.acumulado = self._como_numero(self.actual)
        self.operacion = operacion
        self.reiniciar_captura = True
        self.etiqueta_operacion.configure(
            text=f"{self._con_formato(self.acumulado)} {operacion}")
        self._mostrar(self.actual)

    # ------------------------------------------------------------------
    def _resolver(self):
        """Aplica la operacion pendiente y muestra el resultado."""
        if self.operacion is None:
            return

        segundo = self._como_numero(self.actual)
        izquierda = self._con_formato(self.acumulado)
        derecha = self._con_formato(segundo)

        if self.operacion == "/" and segundo == 0:
            self.etiqueta_operacion.configure(
                text="No se puede dividir entre cero")
            self._mostrar("Error")
            print(f"Operacion invalida: {izquierda} / {derecha}")
            self.acumulado = None
            self.operacion = None
            self.reiniciar_captura = True
            return

        if self.operacion == "+":
            resultado = self.acumulado + segundo
        elif self.operacion == "-":
            resultado = self.acumulado - segundo
        elif self.operacion == "*":
            resultado = self.acumulado * segundo
        else:
            resultado = self.acumulado / segundo

        texto_resultado = self._con_formato(resultado)
        self.etiqueta_operacion.configure(
            text=f"{izquierda} {self.operacion} {derecha} =")
        self._mostrar(texto_resultado)
        print(f"{izquierda} {self.operacion} {derecha} = {texto_resultado}")

        self.actual = texto_resultado
        self.acumulado = None
        self.operacion = None
        self.reiniciar_captura = True

    # ------------------------------------------------------------------
    def _porcentaje(self):
        """Convierte el numero en captura a su valor porcentual."""
        valor = self._como_numero(self.actual) / 100
        self.actual = self._con_formato(valor)
        self._mostrar(self.actual)

    # ------------------------------------------------------------------
    def _borrar_digito(self):
        """Quita el ultimo caracter capturado."""
        self.actual = self.actual[:-1] or "0"
        self._mostrar(self.actual)

    # ------------------------------------------------------------------
    def _reiniciar(self):
        """Deja la calculadora como al abrirla."""
        self.actual = "0"
        self.acumulado = None
        self.operacion = None
        self.reiniciar_captura = False
        self.etiqueta_operacion.configure(text="")
        self._mostrar("0")
        print("Calculadora reiniciada")

    # ------------------------------------------------------------------
    def _mostrar(self, texto):
        """Escribe el texto en la linea grande del visor."""
        self.etiqueta_resultado.configure(text=texto)

    @staticmethod
    def _como_numero(texto):
        """Convierte el texto del visor a numero."""
        try:
            return float(texto)
        except ValueError:
            return 0.0

    @staticmethod
    def _con_formato(valor):
        """Muestra los enteros sin decimales y recorta los muy largos."""
        if float(valor).is_integer():
            return str(int(valor))
        return f"{valor:.6f}".rstrip("0").rstrip(".")


if __name__ == "__main__":
    customtkinter.set_appearance_mode("light")
    Calculadora().mainloop()
