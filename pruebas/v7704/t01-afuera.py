"""t01-afuera · spec 6t.8 punto 2: cerrar «¿Pagaste todo?» TOCANDO AFUERA (#shade) es lo mismo que «No, me falta pagar».

390 × 844, español, reloj 28 oct 2026 10:00. Dos escenarios (v7704/_v7704.py ESC):
  a) «tarjeta»: Tarjeta T (₡1,000,000, mín. ₡20,000, 0 %, pago al mes ₡100,000), «Ya pagué» desde la tarjeta de Hoy, ₡50,000 → la pregunta;
     un toque afuera → se guarda UN pago {t, 2026-10-28, ₡50,000, sin all}, igual registro por registro al que guarda «No» en la misma app;
     el saldo baja ₡50,000 una vez; sale el aviso de las horas, igual al de «No»; la pregunta no queda, ni el formulario de «Ya pagué», ni
     ninguna hoja ni el fondo (abierta desde una tarjeta); «Tu mes» con «Pagado ✓ −₡50,000» y «Por pagar −₡50,000» (la deuda queda
     pendiente), ₡362,500; Hoy y arriba iguales que con «No»; «Deshacer el último pago» lo quita y vuelve todo.
  b) «pagos»: Tarjeta B por ₡20,000 desde «Pagos de este mes»: lo mismo, y se vuelve a «Pagos de este mes» ya al día («Faltan ₡25,000»),
     con el mismo título y la misma fila que con «No».
Con la v7.70.3 falla: el toque vuelve a «Ya pagué» con lo escrito y no guarda nada (6t.8 punto 1).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7704 import un_cierre, solo_este  # noqa: E402


async def caso(nueva):
    R = {}
    await un_cierre(R, 'a_tarjeta', nueva, 'tarjeta', 'afuera')
    await un_cierre(R, 'b_pagos', nueva, 'pagos', 'afuera')
    return R


if __name__ == '__main__':
    solo_este('t01-afuera', caso)
