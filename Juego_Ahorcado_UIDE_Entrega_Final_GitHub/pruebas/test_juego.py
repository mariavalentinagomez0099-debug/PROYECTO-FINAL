"""Pruebas automáticas: ejecutar python -m unittest discover -s pruebas -v."""
import json
import tempfile
import unittest
from pathlib import Path
from random import Random

from src.juego import MAX_ERRORES, PartidaAhorcado, normalizar_letra
from src.palabras import BancoPalabras


class PruebasReglas(unittest.TestCase):
    def setUp(self):
        self.juego = PartidaAhorcado("GATO", "Animales", "Fácil")

    def test_estado_inicial(self):
        self.assertEqual(self.juego.estado, "jugando")
        self.assertEqual(self.juego.palabra_oculta, "_ _ _ _")
        self.assertEqual(self.juego.intentos_restantes, 6)

    def test_acierto_y_revelacion(self):
        self.assertTrue(self.juego.intentar("a").acertada)
        self.assertEqual(self.juego.palabra_oculta, "_ A _ _")
        self.assertEqual(self.juego.errores, 0)

    def test_varias_ocurrencias(self):
        juego = PartidaAhorcado("CASA", "Naturaleza", "Fácil")
        juego.intentar("A")
        self.assertEqual(juego.palabra_oculta, "_ A _ A")

    def test_error_resta_una_oportunidad(self):
        self.assertEqual(self.juego.intentar("Z").tipo, "error")
        self.assertEqual(self.juego.intentos_restantes, 5)
        self.assertEqual(self.juego.letras_incorrectas, {"Z"})

    def test_repetida_no_resta(self):
        self.juego.intentar("Z")
        self.assertEqual(self.juego.intentar("z").tipo, "repetida")
        self.assertEqual(self.juego.errores, 1)

    def test_entradas_invalidas_no_restan(self):
        for entrada in ("", "ab", "9", "?", "a9", " "):
            self.assertEqual(self.juego.intentar(entrada).tipo, "invalida")
        self.assertEqual(self.juego.errores, 0)

    def test_tildes_y_enie(self):
        self.assertEqual(normalizar_letra("Á"), "A")
        self.assertEqual(normalizar_letra("  é  "), "E")
        self.assertEqual(normalizar_letra("ñ"), "Ñ")
        self.assertEqual(normalizar_letra("Ñ"), "Ñ")

    def test_rechaza_palabras_invalidas(self):
        for palabra in ("", "NIÑO 2", "CASA BLANCA", "ÁRBOL"):
            with self.assertRaises(ValueError):
                PartidaAhorcado(palabra, "A", "Fácil")

    def test_gana(self):
        for letra in "GATO":
            self.juego.intentar(letra)
        self.assertEqual(self.juego.estado, "ganada")
        self.assertEqual(self.juego.palabra_oculta, "G A T O")

    def test_derrota_tras_seis_errores(self):
        for letra in "BCDFHI":
            self.juego.intentar(letra)
        self.assertEqual(self.juego.estado, "perdida")
        self.assertEqual(self.juego.errores, MAX_ERRORES)
        self.assertEqual(self.juego.intentos_restantes, 0)

    def test_no_permite_jugar_tras_victoria(self):
        for letra in "GATO":
            self.juego.intentar(letra)
        self.assertEqual(self.juego.intentar("Z").tipo, "finalizada")
        self.assertNotIn("Z", self.juego.letras_utilizadas)

    def test_no_permite_jugar_tras_derrota(self):
        for letra in "BCDFHI":
            self.juego.intentar(letra)
        self.assertEqual(self.juego.intentar("G").tipo, "finalizada")
        self.assertNotIn("G", self.juego.letras_utilizadas)

    def test_palabra_con_enie(self):
        juego = PartidaAhorcado("NIÑO", "A", "Media")
        juego.intentar("ñ")
        self.assertEqual(juego.palabra_oculta, "_ _ Ñ _")


class PruebasBanco(unittest.TestCase):
    def setUp(self):
        self.banco = BancoPalabras()

    def test_categorias(self):
        self.assertIn("Animales", self.banco.categorias())
        self.assertIn("Tecnología", self.banco.categorias())

    def test_dificultades(self):
        self.assertEqual(self.banco.dificultades(), ["Fácil", "Media", "Difícil"])

    def test_elegir_por_categoria_y_dificultad(self):
        for categoria in self.banco.categorias():
            for dificultad in self.banco.dificultades():
                seleccionada = self.banco.elegir(categoria, dificultad)
                self.assertTrue(any(
                    registro["palabra"] == seleccionada and
                    registro["categoria"] == categoria and
                    registro["dificultad"] == dificultad
                    for registro in self.banco.registros
                ))

    def test_no_repite_hasta_agotar(self):
        rng = Random(25)
        elegidas = [self.banco.elegir("Animales", "Fácil", rng) for _ in range(3)]
        self.assertEqual(len(set(elegidas)), 3)
        self.assertIn(self.banco.elegir("Animales", "Fácil", rng), elegidas)

    def test_categoria_inexistente(self):
        with self.assertRaises(ValueError):
            self.banco.elegir("No existe", "Fácil")

    def test_dificultad_inexistente(self):
        with self.assertRaises(ValueError):
            self.banco.elegir("Animales", "Imposible")

    def test_json_malformado(self):
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "datos.json"
            ruta.write_text("{está mal}", encoding="utf-8")
            with self.assertRaises(ValueError):
                BancoPalabras(ruta)

    def test_registro_invalido(self):
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "datos.json"
            ruta.write_text(json.dumps([{"palabra": "CASA", "categoria": "A"}]),
                            encoding="utf-8")
            with self.assertRaises(ValueError):
                BancoPalabras(ruta)


if __name__ == "__main__":
    unittest.main()
