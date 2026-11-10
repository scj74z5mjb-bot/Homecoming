"""_k.py · lo que comparten las tres pruebas K de la v7.113 (K001, K025, K040). No es una prueba.

Carpeta de la app: APPDIR=carpeta (o APP_DIR, o el primer argumento); sin nada, ../../app. Reloj fijo: el que pida cada caso.
Lo esperado sale del spec y de cuentas escritas aquí; de la app solo se usa lo que hace falta para LLEGAR (estado en localStorage,
pestañas, filas, shQuin) y LEER (el DOM).
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
if os.environ.get('APPDIR') and not os.environ.get('APP_DIR'):
    os.environ['APP_DIR'] = os.environ['APPDIR']
sys.path.insert(0, os.path.join(AQUI, '..', 'v7100'))
from _v7100 import *  # noqa: E402,F401,F403
from _v7100 import abrir, ir, esperar, ok, resultado, correr, async_playwright, CHROME, FUENTE, LETRA  # noqa: E402,F401
from _v780 import est_base, gasto  # noqa: E402,F401

import re


def cifra(s):
    """«−₡175,000» → -175000; None si no hay monto entero."""
    if not s:
        return None
    m = re.search(r'(\d[\d,]*)(\.\d+)?', s)
    if not m or (m.group(2) and float(m.group(2)) != 0):
        return None
    v = int(m.group(1).replace(',', ''))
    return -v if s.strip().startswith(('−', '-')) else v


def plata(n, cur='₡'):
    return ('−' if n < 0 else '') + cur + f'{abs(n):,}'
