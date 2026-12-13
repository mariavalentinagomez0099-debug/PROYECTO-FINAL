"""Reglas y estado del Juego del Ahorcado.

Este módulo no depende de Tkinter: se puede comprobar sin abrir ventanas.
"""
from __future__ import annotations

from dataclasses import dataclass
import unicodedata

MAX_ERRORES = 6
ALFABETO = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"


def normalizar_letra(texto: str) -> str:
    """Admite una letra y normaliza las vocales con tilde; conserva la Ñ.

    Ejemplos: ' á ' -> 'A'; 'ñ' -> 'Ñ'; 'hola' o '2' -> ''.
    """
    if not isinstance(texto, str):
        return ""
    texto = texto.strip().upper()
    # La Ñ tiene significado propio: no debe convertirse en N.
    normalizado = "".join(
        caracter if caracter == "Ñ" else "".join(
            letra for letra in unicodedata.normalize("NFD", caracter)
            if unicodedata.category(letra) != "Mn"
        )
        for caracter in texto
    )
    return normalizado if len(normalizado) == 1 and normalizado in ALFABETO else ""


@dataclass(frozen=True)
class ResultadoIntento:
    """Respuesta de la lógica para informar a la interfaz lo que ocurrió."""
    tipo: str                 # acierto, error, repetida, invalida, finalizada
    mensaje: str
    acertada: bool = False


class PartidaAhorcado:
    """Representa UNA partida: palabra, letras, errores y estado."""

    def __init__(self, palabra: str, categoria: str, dificultad: str):
        if not isinstance(palabra, str):
            raise ValueError("La palabra debe ser texto.")
        palabra = palabra.strip().upper()
        if not palabra or any(letra not in ALFABETO for letra in palabra):
            raise ValueError("La palabra debe contener solamente letras sin tildes.")
        self.palabra = palabra
        self.categoria = categoria
        self.dificultad = dificultad
        self.letras_utilizadas: set[str] = set()
        self.errores = 0
        self.estado = "jugando"  # jugando / ganada / perdida

    @property
    def palabra_oculta(self) -> str:
        """Ciclo: recorre cada letra para revelar aciertos y ocultar el resto."""
        return " ".join(
            letra if letra in self.letras_utilizadas else "_"
            for letra in self.palabra
        )

    @property
    def intentos_restantes(self) -> int:
        return MAX_ERRORES - self.errores

    @property
    def letras_incorrectas(self) -> set[str]:
        return {letra for letra in self.letras_utilizadas if letra not in self.palabra}

    def intentar(self, entrada: str) -> ResultadoIntento:
        """Aplica condicionales para validar letras y actualizar la partida.

        Una entrada repetida o no válida jamás consume un intento.
        Al llegar a seis errores se termina la partida.
        """
        # Condición 1: ninguna acción debe cambiar una partida ya terminada.
        if self.estado != "jugando":
            return ResultadoIntento("finalizada", "La partida terminó. Inicia otra.")

        letra = normalizar_letra(entrada)
        # Condición 2: solo una letra alfabética es válida.
        if not letra:
            return ResultadoIntento("invalida", "Escribe una sola letra (A–Z o Ñ).")
        # Condición 3: la repetición no se penaliza.
        if letra in self.letras_utilizadas:
            return ResultadoIntento("repetida", f"Ya intentaste con {letra}; no pierdes oportunidades.")

        self.letras_utilizadas.add(letra)

        # Condición 4: distinguir acierto de error.
        if letra in self.palabra:
            # all() comprueba TODAS las letras y detecta una victoria.
            if all(caracter in self.letras_utilizadas for caracter in self.palabra):
                self.estado = "ganada"
                return ResultadoIntento("acierto", f"¡Ganaste! La palabra era {self.palabra}.", True)
            return ResultadoIntento("acierto", f"¡Bien! La letra {letra} aparece en la palabra.", True)

        self.errores += 1
        # Condición 5: limitar la partida a seis equivocaciones.
        if self.errores >= MAX_ERRORES:
            self.estado = "perdida"
            return ResultadoIntento("error", f"Perdiste. La palabra era {self.palabra}.")
        return ResultadoIntento("error", f"La letra {letra} no aparece. ¡Sigue intentando!")
