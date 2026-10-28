"""v7703test.py · prueba independiente de la v7.70.3: spec 6t.6 («Ya lo pagué» otra vez: la app pregunta, DECIDIDO C) y spec 6t.7 (una deuda
que termina este mes con menos de su parte cuenta como pagada, DECIDIDO A, con «Revisión 3»).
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

6t.7 (reloj 2 oct 2026, los estados de Revisión 3; con la v7.70.2 fallan t07, t08, t09, t10, t12, t13 y t17 por la regla, y pasan t11, t14 y t15):
  t07-x29          X29: una fila «Pagadas este mes ✓ −₡99,967», ₡362,533 (+₡33) en «Tu mes», arriba, Hoy y «Por día»
  t08-prestamo     X29 con el Préstamo sin pagar: «Pagado ✓ −₡59,967» y «Por pagar −₡40,000» (= «Pagos de este mes»)
  t09-quincena     PRO por quincena: Visa el 10 (₡1,000 de ₡1,033), Préstamo el 20 sin pagar: deudas ₡59,967 / ₡40,000 en la hoja; y X29 con PRO
  t10-deshacer     «Ya pagué» de verdad que deja Visa en ₡0 → 6t.7; «Deshacer» → lo guardado y la pantalla exactos como antes
  t11-mes-siguiente  2 nov: sin Visa, «Por pagar −₡100,000», ₡362,500 (control: ya pasa)
  t12-quitar       quitar Visa el mismo mes con la hoja: antes «Pagadas este mes ✓»; después −₡99,967 / −₡33 y «Faltan ₡33» (6t.7 punto 5)
  t13-si-y-cero    «Sí, era todo» y después ₡0 (escrito a mano, como de otro teléfono) y «No» y después ₡0 (con la hoja): «Por pagar −₡29,100»
  t14-parte-completa  terminó con su parte o más: como la v7.70.2 (✓ −₡100,000; la quincena pesa la parte) (control: ya pasa)
  t15-terminas     «Terminás» 15, 15 y 13 meses y «Lo de más va a» sin cambio (control: ya pasa)
  t17-idiomas      X29 y Préstamo sin pagar a 390 y 320, ES y EN (y 320 EN de noche): filas, números, dentro, columna, sin español en EN
  t16-centimos     APARTE (6t.7 punto 6, pregunta a Wilmer): solo con SOLO=t16; CENTIMOS=menos1 (sin nada) o CENTIMOS=como_hoy

Uso (desde pruebas/):
  CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v7703test.py [carpeta-de-la-app]      (o APP=carpeta; sin nada: ../app)
  SOLO=t02-si  (o SOLO=t02)          uno o varios (coma); también python v7703/t02-si.py
  SOLO=t16 [CENTIMOS=como_hoy]      el caso de los céntimos, que no corre en la pasada de siempre
  También con la otra letra:  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v7703test.py ...   (nunca FONTCONFIG_FILE vacío)
"""
import asyncio, importlib, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'v7703'))
from _v7703 import correr_casos  # noqa: E402

NOMBRES = ['t01-sale', 't02-si', 't03-no', 't04-no-sale', 't05-ingles', 't06-anchos',
           't07-x29', 't08-prestamo', 't09-quincena', 't10-deshacer', 't11-mes-siguiente', 't12-quitar', 't13-si-y-cero', 't14-parte-completa',
           't15-terminas', 't17-idiomas']
# 6t.7 punto 6 es una pregunta abierta a Wilmer: t16 solo corre si SOLO lo nombra (y se informa aparte)
_SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
if 't16' in _SOLO or 't16-centimos' in _SOLO:
    NOMBRES.append('t16-centimos')
CASOS = [(n, importlib.import_module(n).caso) for n in NOMBRES]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'v7703test'))
