"""_v7662.py · lo que comparten las pruebas de la v7.66.2 (spec «6r, v7.66.2»). No es una prueba.

Se apoya en v766/_v766.py (y por ahí en v765 y v764): Playwright, reloj fijo, un JSON por caso, claves «ok_*» que deben ser verdaderas,
«ok_control_*» que demuestran que el caso mide algo, «info_*» que solo se leen, «errores*» vacíos, assert al final.

Ojo (regla 12): estas pruebas las escribió el mismo que construye la v7.66.2. Para que puedan fallar de verdad, cada una se vio fallar con la
v7.66.1 (19f379c) antes del arreglo, y lo esperado sale del spec 6r, no del código de la app.
"""
import json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
sys.path.insert(0, os.path.join(AQUI, '..', 'v766'))
from _v766 import *  # noqa: E402,F401,F403
from _v766 import correr_casos, solo_este, APP  # noqa: E402,F401
from _comun import FUENTE  # noqa: E402


def carpeta_app():
    """La carpeta de la app que se prueba (la misma que usa _comun: argumento, APP= o ../app)."""
    return FUENTE if os.path.isdir(FUENTE) else os.path.join(RAIZ, 'app')


def mapa_webp(ruta):
    """El mapa WEBP de index.html, sin imprimir la línea."""
    with open(ruta, encoding='utf-8') as f:
        for linea in f:
            if linea.startswith('const WEBP='):
                return json.loads(linea.rstrip('\n')[len('const WEBP='):-1])
    return None
