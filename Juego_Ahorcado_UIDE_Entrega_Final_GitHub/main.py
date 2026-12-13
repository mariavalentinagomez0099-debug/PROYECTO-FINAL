"""Juego del Ahorcado (UIDE) - punto de inicio: python main.py.

Requiere Python 3.10+ y Tkinter; no necesita paquetes externos.
"""
import tkinter as tk
from tkinter import messagebox

from src.interfaz import InterfazAhorcado


def main() -> None:
    """Construye la ventana e inicia el bucle de eventos de la aplicación."""
    try:
        ventana = tk.Tk()
    except tk.TclError as error:
        print(f"No se pudo abrir la interfaz gráfica: {error}")
        print("Ejecuta este proyecto en una computadora con escritorio y Tkinter.")
        return

    try:
        InterfazAhorcado(ventana)
    except ValueError as error:
        messagebox.showerror("No se pudo iniciar el juego", str(error))
        ventana.destroy()
        return
    ventana.mainloop()


if __name__ == "__main__":
    main()
