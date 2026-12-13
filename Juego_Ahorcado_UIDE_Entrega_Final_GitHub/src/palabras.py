"""Selección de palabras desde un archivo JSON local (capa de datos)."""
import json
from pathlib import Path
import random

from .juego import ALFABETO

RUTA_DATOS = Path(__file__).resolve().parent.parent / "datos" / "palabras.json"
DIFICULTADES = ("Fácil", "Media", "Difícil")


class BancoPalabras:
    """Filtra por categoría y nivel; evita repetir palabras consecutivas."""

    def __init__(self, ruta: Path = RUTA_DATOS):
        try:
            datos = json.loads(Path(ruta).read_text(encoding="utf-8"))
        except (OSError, UnicodeError, json.JSONDecodeError) as error:
            raise ValueError(f"No fue posible leer el banco de palabras: {error}") from error
        if not isinstance(datos, list) or not datos:
            raise ValueError("El banco de palabras está vacío o tiene un formato incorrecto.")
        self.registros: list[dict[str, str]] = []
        for posicion, registro in enumerate(datos, start=1):
            if not isinstance(registro, dict) or any(
                not isinstance(registro.get(campo), str) or not registro[campo].strip()
                for campo in ("palabra", "categoria", "dificultad")
            ):
                raise ValueError(f"Registro {posicion}: faltan datos de palabra, categoría o dificultad.")
            palabra = registro["palabra"].strip().upper()
            if any(letra not in ALFABETO for letra in palabra):
                raise ValueError(f"Registro {posicion}: la palabra {palabra!r} no es válida.")
            if registro["dificultad"] not in DIFICULTADES:
                raise ValueError(f"Registro {posicion}: dificultad desconocida.")
            self.registros.append({
                "palabra": palabra,
                "categoria": registro["categoria"].strip(),
                "dificultad": registro["dificultad"],
            })
        self.ya_elegidas: dict[tuple[str, str], set[str]] = {}

    def categorias(self) -> list[str]:
        return sorted({registro["categoria"] for registro in self.registros})

    def dificultades(self) -> list[str]:
        return list(DIFICULTADES)

    def elegir(self, categoria: str, dificultad: str, rng=None) -> str:
        """Elige aleatoriamente y reinicia el historial si agotó el grupo.

        Utiliza bucles/comprensiones para filtrar y condicionales para manejar
        categorías inexistentes o grupos sin palabras disponibles.
        """
        candidatas = list(dict.fromkeys(
            registro["palabra"] for registro in self.registros
            if registro["categoria"] == categoria and registro["dificultad"] == dificultad
        ))
        if not candidatas:
            raise ValueError("No hay palabras para la categoría y dificultad elegidas.")
        clave = (categoria, dificultad)
        historial = self.ya_elegidas.setdefault(clave, set())
        disponibles = [palabra for palabra in candidatas if palabra not in historial]
        if not disponibles:
            historial.clear()           # Se agotaron: comienza un nuevo ciclo.
            disponibles = candidatas
        elegida = (rng if rng is not None else random).choice(disponibles)
        historial.add(elegida)
        return elegida
