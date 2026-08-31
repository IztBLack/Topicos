"""
Ejercicio 2 - Clicker con Programacion Orientada a Objetos.

Mismo comportamiento que el ejercicio 1, pero aplicando fundamentos de POO:

- Abstraccion:   la clase Contador modela "que es un contador" sin saber nada de la
                 interfaz grafica. La clase Clicker modela "que es la ventana".
- Encapsulamiento: el estado (__valor) es privado y solo se toca por metodos/propiedad.
- Composicion:   Clicker *tiene un* Contador (relacion "has-a").
- Herencia:      Clicker *es una* tk.Tk (relacion "is-a"), asi que hereda title(),
                 geometry(), mainloop(), etc.
"""

import tkinter as tk


class Contador:
    """Modela el estado del clicker, independiente de la interfaz."""

    def __init__(self, inicial=0):
        self.__valor = inicial  # atributo privado (encapsulamiento)

    @property
    def valor(self):
        """Lectura publica del estado; no se puede asignar desde fuera."""
        return self.__valor

    def incrementar(self):
        """Suma uno y devuelve el nuevo valor."""
        self.__valor += 1
        return self.__valor

    def reiniciar(self):
        self.__valor = 0
        return self.__valor

    def __str__(self):
        return f"Clicks: {self.__valor}"


class Clicker(tk.Tk):
    """Ventana del clicker. Hereda de tk.Tk y compone un Contador."""

    def __init__(self, titulo="Ejercicio 2 - Clicker POO"):
        super().__init__()  # inicializa la parte heredada de tk.Tk

        self.contador = Contador()  # composicion

        self.title(titulo)
        self.geometry("300x180")
        self.resizable(False, False)

        self._construir_interfaz()

    def _construir_interfaz(self):
        """Crea los widgets. El guion bajo indica uso interno de la clase."""
        self.etiqueta = tk.Label(self, text=str(self.contador), font=("Segoe UI", 20))
        self.etiqueta.pack(pady=30)

        self.boton = tk.Button(
            self,
            text="Clickeame",
            font=("Segoe UI", 12),
            width=14,
            command=self.al_hacer_click,
        )
        self.boton.pack()

    def al_hacer_click(self):
        """Manejador del evento: actualiza el modelo y luego la vista."""
        self.contador.incrementar()
        self._refrescar()

    def _refrescar(self):
        self.etiqueta.config(text=str(self.contador))


if __name__ == "__main__":
    app = Clicker()
    app.mainloop()
