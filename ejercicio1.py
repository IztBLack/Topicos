"""
Ejercicio 1 - Clicker sencillo con Tkinter (version procedimental).

Una ventana con un contador y un unico boton clickeable.
Cada click incrementa el contador y actualiza la etiqueta.
"""

import tkinter as tk

# Estado global del programa: cuantas veces se ha presionado el boton.
clicks = 0


def al_hacer_click():
    """Incrementa el contador y refresca el texto de la etiqueta."""
    global clicks
    clicks += 1
    etiqueta.config(text=f"Clicks: {clicks}")


# --- Ventana principal ---
ventana = tk.Tk()
ventana.title("Ejercicio 1 - Clicker")
ventana.geometry("300x180")
ventana.resizable(False, False)

# --- Widgets ---
etiqueta = tk.Label(ventana, text=f"Clicks: {clicks}", font=("Segoe UI", 20))
etiqueta.pack(pady=30)

boton = tk.Button(
    ventana,
    text="Clickeame",
    font=("Segoe UI", 12),
    width=14,
    command=al_hacer_click,
)
boton.pack()

# --- Arranque del ciclo de eventos ---
ventana.mainloop()
