"""t03-atras · spec 6t.8 punto 2: cerrar «¿Pagaste todo?» con ATRÁS (el botón del navegador o el gesto del iPhone: history.back()) es lo
mismo que «No, me falta pagar».
  a) «tarjeta» → como t01 a; además la página sigue en la app (atrás no saca de la app: la URL es la de la app).
  b) «pagos» → como t01 b (vuelve a «Pagos de este mes» al día).
Con la v7.70.3 falla: atrás vuelve a «Ya pagué» con lo escrito, sin guardar.
El gesto de verdad del iPhone (deslizar desde el borde) no se puede hacer en Chromium: aquí es history.back(), que es lo que el gesto dispara.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7704 import un_cierre, solo_este, ESC  # noqa: E402


async def caso(nueva):
    R = {}
    for k, esc in (('a_tarjeta', 'tarjeta'), ('b_pagos', 'pagos')):
        await un_cierre(R, k, nueva, esc, 'atras')
        P = R.get(f'info_{k}_despues') or {}
        R[f'ok_{k}_sigue_en_la_app'] = 'error' not in P and str(P.get('url', '')).endswith('/index.html')
    return R


if __name__ == '__main__':
    solo_este('t03-atras', caso)
