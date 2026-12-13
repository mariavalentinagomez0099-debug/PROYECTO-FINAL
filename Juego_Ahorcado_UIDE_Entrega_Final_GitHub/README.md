# Juego del Ahorcado — Proyecto Integrador UIDE

**Integrante:** Gómez Moreno María Valentina  
**Fecha:** 12 de diciembre de 2026  
**Asignatura:** Lógica de Programación  
**Docente:** Ing. Mónica Patricia Salazar Tapia  
**Institución:** Universidad Internacional del Ecuador (UIDE)

## Introducción

El Juego del Ahorcado es una aplicación educativa de escritorio desarrollada en Python.
Permite practicar el reconocimiento de palabras mediante una interfaz visual sencilla.
Integra el análisis del problema, los diagramas de diseño, la programación estructurada,
las pruebas y la reflexión sobre la utilidad social de la tecnología.

## Problema y objetivo

**Problema:** crear una actividad digital de palabras que resulte accesible y comprensible,
sin depender de una conexión a internet ni de servicios externos.

**Objetivo:** desarrollar un juego de un solo participante que permita adivinar palabras
letra por letra, aplicando condicionales, bucles, funciones, módulos, manejo de datos
locales y validación de entradas.

## Funcionalidades principales

1. Consultar instrucciones y abrir el menú.
2. Seleccionar categoría y dificultad.
3. Elegir una palabra aleatoria del archivo de datos.
4. Mostrar la palabra oculta y procesar letras desde el teclado físico o en pantalla.
5. Revelar aciertos y dibujar progresivamente el ahorcado con cada error.
6. No descontar oportunidades por entradas inválidas o letras repetidas.
7. Detectar una victoria al revelar toda la palabra o una derrota al llegar a seis errores.
8. Jugar nuevamente, cambiar la configuración o regresar al menú.

## Arquitectura y archivos

- `main.py`: punto de entrada de la aplicación.
- `src/interfaz.py`: elementos visuales y navegación (capa de presentación).
- `src/juego.py`: reglas, estado, condicionales y comprobación de resultado (capa lógica).
- `src/palabras.py`: lectura del banco local de palabras (acceso a datos).
- `datos/palabras.json`: palabras agrupadas por categoría y dificultad.
- `diagramas/01` a `04`: diagramas de flujo del proceso de juego.
- `diagramas/05_casos_de_uso.png`: modelo funcional UML de la primera etapa.
- `diagramas/06_arquitectura.png`: organización de módulos de la primera etapa.
- `pruebas/test_juego.py`: pruebas automatizadas.
- `capturas/`: evidencia visual del programa.

## Requisitos de ejecución

Python 3.10 o posterior con Tkinter disponible. No se requieren paquetes
externos para ejecutar la interfaz.

1. Descargar o clonar el repositorio.
2. Abrir una terminal en la carpeta que contiene `main.py`.
3. Ejecutar `python main.py` (en algunos equipos: `python3 main.py`).
4. Para comprobar la lógica: `python -m unittest discover -s pruebas -v`.

## Relación con las cuatro unidades

| Unidad | Aplicación |
|---|---|
| 1. Análisis y diseño | Problema, requisitos, casos de uso y arquitectura. |
| 2. Configuración | Entorno Python, organización del repositorio y flujos. |
| 3. Desarrollo | Condicionales, bucles, funciones, módulos y validaciones. |
| 4. Integración | Pruebas, revisión del código, documentación y presentación. |

## Alcances y límites

Juego local, para un jugador, sin inicio de sesión, servicios externos ni almacenamiento
de datos personales. No mide por sí mismo mejoras del aprendizaje: esa afirmación requeriría
una evaluación con usuarios reales.

## Estado del proyecto

Versión funcional preparada para la entrega final. Los resultados de las pruebas automáticas
se reportan por separado en el documento final. Si se realizan evaluaciones con compañeros,
sus hallazgos deben registrarse únicamente después de efectuar las pruebas.
