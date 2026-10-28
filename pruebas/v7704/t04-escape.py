"""t04-escape · spec 6t.8 punto 2: cerrar «¿Pagaste todo?» con la tecla ESC es lo mismo que «No, me falta pagar».
  a) «tarjeta» → como t01 a.   b) «pagos» → como t01 b.
Con la v7.70.3 falla: Escape es atrás (v7.51 R7-08) y vuelve a «Ya pagué» con lo escrito, sin guardar.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7704 import un_cierre, solo_este  # noqa: E402


async def caso(nueva):
    R = {}
    await un_cierre(R, 'a_tarjeta', nueva, 'tarjeta', 'escape')
    await un_cierre(R, 'b_pagos', nueva, 'pagos', 'escape')
    return R


if __name__ == '__main__':
    solo_este('t04-escape', caso)
