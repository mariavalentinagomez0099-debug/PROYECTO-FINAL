"""Interfaz gráfica del ahorcado (Tkinter, sin paquetes externos).

Presentación → lógica (PartidaAhorcado) → datos (BancoPalabras).
"""
from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from .juego import ALFABETO, MAX_ERRORES, PartidaAhorcado
from .palabras import BancoPalabras

FONDO = "#f0f4f9"
BLANCO = "#ffffff"
TINTA = "#15273f"
AZUL = "#1765a5"
AZUL_CLARO = "#e9f3fc"
VERDE = "#187e61"
ROJO = "#b33f4e"
GRIS = "#627287"
BORDE = "#d9e2ed"


class InterfazAhorcado:
    """Permite iniciar, configurar, jugar y reiniciar desde una sola ventana."""

    def __init__(self, raiz: tk.Tk):
        self.raiz = raiz
        self.raiz.title("Juego del Ahorcado | Proyecto Integrador UIDE")
        self.raiz.geometry("940x730")
        self.raiz.minsize(790, 660)
        self.raiz.configure(bg=FONDO)
        self.banco = BancoPalabras()
        self.partida: PartidaAhorcado | None = None
        self.pantalla: tk.Frame | None = None
        self.botones_letra: dict[str, tk.Button] = {}
        self.palabra_var = tk.StringVar(value="")
        self.restantes_var = tk.StringVar(value="")
        self.usadas_var = tk.StringVar(value="")
        self.mensaje_var = tk.StringVar(value="")
        self.raiz.bind("<Key>", self.al_pulsar_tecla)
        self.mostrar_menu()

    def nueva_pantalla(self) -> tk.Frame:
        if self.pantalla is not None:
            self.pantalla.destroy()
        self.pantalla = tk.Frame(self.raiz, bg=FONDO, padx=28, pady=18)
        self.pantalla.pack(fill="both", expand=True)
        return self.pantalla

    def encabezado(self, titulo: str, subtitulo: str) -> None:
        tk.Label(self.pantalla, text=titulo, bg=FONDO, fg=TINTA,
                 font=("Arial", 23, "bold")).pack(pady=(0, 2))
        tk.Label(self.pantalla, text=subtitulo, bg=FONDO, fg=GRIS,
                 font=("Arial", 11)).pack(pady=(0, 14))

    def boton(self, padre, texto: str, comando, *, ancho=22, fondo=AZUL) -> tk.Button:
        return tk.Button(
            padre, text=texto, command=comando, bg=fondo, fg="white",
            activebackground="#104c80", activeforeground="white",
            font=("Arial", 11, "bold"), relief="flat", bd=0,
            cursor="hand2", padx=13, pady=10, width=ancho,
        )

    def panel(self, padre, **opciones) -> tk.Frame:
        return tk.Frame(padre, bg=BLANCO, highlightbackground=BORDE,
                        highlightthickness=1, **opciones)

    def mostrar_menu(self) -> None:
        self.partida = None
        self.nueva_pantalla()
        self.encabezado("JUEGO DEL AHORCADO", "Proyecto de programación • Universidad Internacional del Ecuador")
        contenido = self.panel(self.pantalla, padx=40, pady=30)
        contenido.pack(expand=True)
        tk.Label(contenido, text="¿Puedes adivinar la palabra?", fg=TINTA, bg=BLANCO,
                 font=("Arial", 20, "bold")).pack(pady=(5, 10))
        tk.Label(contenido, text="Elige una categoría y descubre la palabra antes de cometer seis errores.",
                 fg=GRIS, bg=BLANCO, font=("Arial", 11), wraplength=520).pack(pady=(0, 22))
        self.boton(contenido, "Iniciar partida", self.mostrar_configuracion).pack(pady=8)
        self.boton(contenido, "Cómo jugar", self.mostrar_instrucciones).pack(pady=8)
        self.boton(contenido, "Salir", self.raiz.destroy, fondo=GRIS).pack(pady=8)
        tk.Label(self.pantalla, text="Proyecto integrador UIDE · 4 unidades de programación",
                 bg=FONDO, fg=GRIS, font=("Arial", 10)).pack(pady=10)

    def mostrar_instrucciones(self) -> None:
        self.nueva_pantalla()
        self.encabezado("CÓMO JUGAR", "Reglas y condiciones de la partida")
        contenido = self.panel(self.pantalla, padx=45, pady=27)
        contenido.pack(expand=True)
        pasos = (
            "1. Selecciona una categoría y un nivel de dificultad.",
            "2. El programa elige una palabra aleatoria y oculta sus letras.",
            "3. Escribe una letra o pulsa una letra del teclado en pantalla.",
            "4. Cada acierto revela todas las posiciones de esa letra.",
            "5. Cada error agrega una parte al dibujo: tienes seis oportunidades.",
            "6. Las entradas inválidas y repetidas NO restan oportunidades.",
            "7. Ganas cuando completas la palabra; pierdes con seis errores.",
            "8. Al terminar puedes repetir la configuración o cambiarla.",
        )
        # Bucle: una etiqueta para cada paso de las instrucciones.
        for paso in pasos:
            tk.Label(contenido, text=paso, bg=BLANCO, fg=TINTA,
                     justify="left", anchor="w", font=("Arial", 11),
                     wraplength=660).pack(fill="x", pady=6)
        self.boton(self.pantalla, "Volver al menú", self.mostrar_menu).pack(pady=14)

    def mostrar_configuracion(self) -> None:
        self.partida = None
        self.nueva_pantalla()
        self.encabezado("CONFIGURAR PARTIDA", "Selecciona los parámetros antes de comenzar")
        formulario = self.panel(self.pantalla, padx=48, pady=38)
        formulario.pack(expand=True)
        tk.Label(formulario, text="Categoría", bg=BLANCO, fg=TINTA,
                 font=("Arial", 13, "bold")).pack(pady=(0, 9))
        categoria = ttk.Combobox(formulario, values=self.banco.categorias(),
                                 width=29, state="readonly", font=("Arial", 12))
        categoria.current(0)
        categoria.pack(pady=(0, 25))
        tk.Label(formulario, text="Dificultad", bg=BLANCO, fg=TINTA,
                 font=("Arial", 13, "bold")).pack(pady=(0, 9))
        dificultad = ttk.Combobox(formulario, values=self.banco.dificultades(),
                                  width=29, state="readonly", font=("Arial", 12))
        dificultad.current(0)
        dificultad.pack(pady=(0, 26))
        self.boton(formulario, "Comenzar juego", lambda: self.iniciar_partida(
            categoria.get(), dificultad.get())).pack(pady=3)
        self.boton(self.pantalla, "Volver al menú", self.mostrar_menu,
                   fondo=GRIS).pack(pady=15)

    def iniciar_partida(self, categoria: str, dificultad: str) -> None:
        try:
            palabra = self.banco.elegir(categoria, dificultad)
        except ValueError as error:
            self.mensaje_var.set(str(error))
            return
        self.partida = PartidaAhorcado(palabra, categoria, dificultad)
        self.mensaje_var.set("¡Partida iniciada! Selecciona una letra.")
        self.mostrar_partida()

    def repetir_partida(self) -> None:
        if self.partida:
            self.iniciar_partida(self.partida.categoria, self.partida.dificultad)
        else:
            self.mostrar_configuracion()

    def mostrar_partida(self) -> None:
        assert self.partida is not None
        self.nueva_pantalla()
        self.encabezado("ADIVINA LA PALABRA", f"{self.partida.categoria}  •  Dificultad: {self.partida.dificultad}")

        cuerpo = tk.Frame(self.pantalla, bg=FONDO)
        cuerpo.pack(fill="both", expand=True, pady=(2, 0))
        izquierda = self.panel(cuerpo, padx=15, pady=16)
        izquierda.pack(side="left", fill="y", padx=(0, 12))
        derecha = self.panel(cuerpo, padx=18, pady=17)
        derecha.pack(side="left", fill="both", expand=True)

        tk.Label(izquierda, text="Errores del jugador", bg=BLANCO, fg=TINTA,
                 font=("Arial", 12, "bold")).pack(pady=(0, 9))
        self.lienzo = tk.Canvas(izquierda, width=275, height=302, bg=BLANCO,
                                highlightthickness=0)
        self.lienzo.pack()
        tk.Label(izquierda, text="Máximo: 6 errores", bg=BLANCO, fg=GRIS,
                 font=("Arial", 10)).pack(pady=(10, 0))

        tk.Label(derecha, text="PALABRA OCULTA", bg=BLANCO, fg=GRIS,
                 font=("Arial", 10, "bold")).pack(pady=(0, 8))
        tk.Label(derecha, textvariable=self.palabra_var, bg=BLANCO, fg=TINTA,
                 font=("Courier New", 21, "bold"), wraplength=490).pack(pady=(0, 12))
        tk.Label(derecha, textvariable=self.restantes_var, bg=BLANCO, fg=AZUL,
                 font=("Arial", 11, "bold")).pack()
        tk.Label(derecha, textvariable=self.usadas_var, bg=BLANCO, fg=GRIS,
                 font=("Arial", 9), wraplength=490).pack(pady=(7, 8))
        self.teclado = tk.Frame(derecha, bg=BLANCO)
        self.teclado.pack(pady=(0, 6))
        self.botones_letra.clear()
        # Bucle: crea 27 botones a partir del alfabeto.
        for posicion, letra in enumerate(ALFABETO):
            b = tk.Button(self.teclado, text=letra, width=3, padx=2, pady=6,
                          bg=AZUL_CLARO, fg=TINTA, relief="flat", cursor="hand2",
                          font=("Arial", 10, "bold"), command=lambda l=letra: self.intentar(l))
            b.grid(row=posicion // 9, column=posicion % 9, padx=2, pady=2)
            self.botones_letra[letra] = b

        self.mensaje = tk.Label(derecha, textvariable=self.mensaje_var, bg=BLANCO,
                                fg=VERDE, font=("Arial", 11, "bold"),
                                wraplength=490, justify="center")
        self.mensaje.pack(pady=(9, 3))
        self.etiqueta_fin = tk.Label(derecha, text="", bg=BLANCO,
                                     font=("Arial", 13, "bold"))
        self.etiqueta_fin.pack(pady=3)
        pie = tk.Frame(self.pantalla, bg=FONDO)
        pie.pack(pady=(13, 0))
        self.boton(pie, "Jugar otra vez", self.repetir_partida, ancho=16).pack(side="left", padx=6)
        self.boton(pie, "Cambiar opciones", self.mostrar_configuracion, ancho=16,
                   fondo=GRIS).pack(side="left", padx=6)
        self.boton(pie, "Menú principal", self.mostrar_menu, ancho=16,
                   fondo=GRIS).pack(side="left", padx=6)
        self.actualizar_vista()

    def intentar(self, letra: str) -> None:
        """Conecta la interfaz con las reglas y redibuja después de cada intento."""
        if not self.partida:
            return
        resultado = self.partida.intentar(letra)
        if resultado.tipo == "finalizada":
            return
        self.mensaje_var.set(resultado.mensaje)
        self.mensaje.configure(fg=(ROJO if resultado.tipo in ("error", "invalida") else VERDE))
        self.actualizar_vista()

    def actualizar_vista(self) -> None:
        if not self.partida:
            return
        juego = self.partida
        self.palabra_var.set(" ".join(juego.palabra) if juego.estado == "perdida"
                             else juego.palabra_oculta)
        self.restantes_var.set(f"Errores: {juego.errores}/{MAX_ERRORES}  |  "
                                 f"Oportunidades: {juego.intentos_restantes}")
        usadas = ", ".join(sorted(juego.letras_utilizadas)) or "ninguna"
        self.usadas_var.set(f"Letras utilizadas: {usadas}")

        # Bucle y condición: desactiva botones usados y toda la entrada al terminar.
        for letra, boton in self.botones_letra.items():
            usado = letra in juego.letras_utilizadas
            desactivado = usado or juego.estado != "jugando"
            boton.configure(state=("disabled" if desactivado else "normal"),
                            disabledforeground=(VERDE if letra in juego.palabra else ROJO) if usado else GRIS)

        self.dibujar_ahorcado(juego.errores)
        if juego.estado == "ganada":
            self.etiqueta_fin.configure(text="¡VICTORIA! Palabra descubierta", fg=VERDE)
        elif juego.estado == "perdida":
            self.etiqueta_fin.configure(text="FIN DE PARTIDA · Sin intentos", fg=ROJO)
        else:
            self.etiqueta_fin.configure(text="", fg=TINTA)

    def dibujar_ahorcado(self, errores: int) -> None:
        lienzo = self.lienzo
        lienzo.delete("all")
        lienzo.create_line(30, 277, 240, 277, width=5, fill=GRIS)
        lienzo.create_line(74, 277, 74, 22, width=5, fill=GRIS)
        lienzo.create_line(74, 22, 190, 22, width=5, fill=GRIS)
        lienzo.create_line(190, 22, 190, 61, width=4, fill=GRIS)
        partes = (
            lambda: lienzo.create_oval(165, 61, 215, 112, width=4, outline=ROJO),
            lambda: lienzo.create_line(190, 112, 190, 184, width=4, fill=ROJO),
            lambda: lienzo.create_line(190, 132, 148, 164, width=4, fill=ROJO),
            lambda: lienzo.create_line(190, 132, 232, 164, width=4, fill=ROJO),
            lambda: lienzo.create_line(190, 184, 151, 249, width=4, fill=ROJO),
            lambda: lienzo.create_line(190, 184, 229, 249, width=4, fill=ROJO),
        )
        # Bucle: dibuja tantas partes como errores haya cometido el jugador.
        for parte in partes[:errores]:
            parte()

    def al_pulsar_tecla(self, evento) -> None:
        """Admite también el teclado físico, únicamente mientras se juega."""
        if self.partida and self.partida.estado == "jugando":
            if isinstance(evento.char, str) and len(evento.char) == 1:
                self.intentar(evento.char)
