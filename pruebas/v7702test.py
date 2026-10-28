"""v7702test.py · prueba independiente de la v7.70.2 (spec «6t, v7.70.2», 28 oct: los números de «Tu mes» se mueven con lo que ya apartaste o pagaste).
Un archivo por punto en pruebas/v7702/; el ayudante es v7702/_v7702.py; las lecturas de lo que 6t deja abierto, en v7702/LEEME.md.
La escribió alguien que no construye (regla 12, 6t.3), solo desde el texto de 6t, sin ver el prototipo ni la prueba de quien construye.
Al día con el spec después de Revisión 1 (b04137f): P del mes de calendario (F2), menos de 0,5 (F3), ₡0 en la hoja del gasto (F6), la pareja
con round(a) primero, m3 y m4 de Revisión, la quincena del PRO. No prueba F1 (la gracia espera a Wilmer) ni 6t.4 (propuesta).
Con la v7.70.1 (275803e) fallan los 9 casos; lo que pasa en cada uno (lo que 6t deja como hoy) está en v7702/LEEME.md.

  t01-ahorro   6t.1       «Ahorro de emergencia» con fm = 0, A = 0, a medias (dos filas), el día de pago, justo, de más; con el PRO, una barra
  t02-deudas   6t.1       «Tus deudas» sin pagar, una pagada de varias, un pago parcial, las dos con un «extra», todas pagadas, P ≥ D, una en ₡0,
                          la última deuda pagada (sin deudas con saldo, como hoy); con el PRO, una barra
  t03-anio     6t.2       «Ya lo pagué» en un gasto de cada año: deja de restar en «Gastos del año» (cajita y «Tu mes»), lo que te queda, arriba,
                          Hoy y la cajita de su hoja (₡0, F6); todos pagados, sin la fila; la lista sin «al mes»; «Todavía no lo pagué» lo devuelve en el acto; en inglés
  t04-reloj    6t.2       reloj fijo: el último día del mes de cobro (sigue en ₡0) y el 1 del mes siguiente (vuelve), diciembre y marzo; el ciclo pasado
  t05-suma     6t.1, 6t.3 la suma exacta con céntimos (₡8,000.50), los bordes del margen de 0,5, pagos y montos al mes con céntimos, todo junto
  t06-anchos   6t.3       320/390/440 × ES/EN × día/noche: filas, suma, en pantalla, montos en columna, «−» a 2 px, colores de hoy, la lista del año
  t07-mes      6t.1 (F2)  P del mes de calendario: día de pago 15 y 30, pagos antes y después, 31 dic / 15 ene, deuda quitada, «extra»
  t08-bordes   6t.1, 6t.2 menos de 0,5 (colones y dólares, ahorro y deudas), ₡95,001 ÷ 12 (m3), pagado el último día del mes de cobro (m4), la hoja (F6)
  t09-quincena 6t.2       la quincena del PRO (Primera y Segunda) se mueve con «Ya lo pagué» y vuelve con «Todavía no lo pagué»

Uso (desde pruebas/):
  CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v7702test.py [carpeta-de-la-app]      (o APP=carpeta)
  SOLO=t03-anio  (o SOLO=t03)        uno o varios (coma); también python v7702/t03-anio.py
  También con la otra letra:  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v7702test.py ...   (nunca FONTCONFIG_FILE vacío)
"""
import asyncio, importlib, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'v7702'))
from _v7702 import correr_casos  # noqa: E402

NOMBRES = ['t01-ahorro', 't02-deudas', 't03-anio', 't04-reloj', 't05-suma', 't06-anchos', 't07-mes', 't08-bordes', 't09-quincena']
CASOS = [(n, importlib.import_module(n).caso) for n in NOMBRES if os.path.exists(os.path.join(AQUI, 'v7702', n + '.py'))]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'v7702test'))
