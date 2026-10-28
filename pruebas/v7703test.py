"""v7703test.py · prueba independiente de la v7.70.3, spec 6t.6 («Ya lo pagué» otra vez: la app pregunta, DECIDIDO C).
Un archivo por punto en pruebas/v7703/; el ayudante es v7703/_v7703.py (reusa v7702/_v7702.py); las lecturas y cómo se probó, en v7703/LEEME.md.
La escribió alguien que no construye (regla 12), solo desde el texto de 6t.6, sin ver el código ni la prueba de quien construye.
Con la v7.70.1 y la v7.70.2 fallan t01, t02, t03, t05 y t06 (no hay pregunta); t04 (donde no debe salir) pasa con la v7.70.2.

  t01-sale     la pregunta sale en el ejemplo (1 dic 2026, 15 dic 2026, 20 ago 2027, 30 set 2027): línea exacta, botones, recibo, colores,
               nada guardado antes de contestar; {año} = yrCubre y {fecha} = fmtLong(y.paid) con otros dos estados
  t02-si       «Sí, es otro»: paid = hoy sin next, el aviso, vuelve a la hoja del gasto con «Pagado ✓», «Apartá al mes» ₡0, la cuenta (6t.2)
  t03-no       «No, es el mismo»: nada guardado, sin aviso, la hoja del gasto como estaba, la cuenta igual
  t04-no-sale  no sale en la gracia («¿De cuál…?»), con «Pagado ✓», la primera vez, en uno de una sola vez, ni con yrCubre ≤ yrNextYear − 2
  t05-ingles   el inglés de 6t.6 y las claves yv_again_* en los dos idiomas
  t06-anchos   320 × ES/EN × noche/día y 390 de noche: dentro, sin cortar, botones que calzan, recibo y colores del tema

Uso (desde pruebas/):
  CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v7703test.py [carpeta-de-la-app]      (o APP=carpeta; sin nada: ../app)
  SOLO=t02-si  (o SOLO=t02)          uno o varios (coma); también python v7703/t02-si.py
  También con la otra letra:  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v7703test.py ...   (nunca FONTCONFIG_FILE vacío)
"""
import asyncio, importlib, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'v7703'))
from _v7703 import correr_casos  # noqa: E402

NOMBRES = ['t01-sale', 't02-si', 't03-no', 't04-no-sale', 't05-ingles', 't06-anchos']
CASOS = [(n, importlib.import_module(n).caso) for n in NOMBRES]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'v7703test'))
