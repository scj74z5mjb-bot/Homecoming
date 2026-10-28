"""v7704test.py · prueba independiente de la v7.70.4: spec 6t.8 (cerrar «¿Pagaste todo?» sin elegir guarda «No, me falta pagar», DECIDIDO A).
Un archivo por punto en pruebas/v7704/; el ayudante es v7704/_v7704.py (reusa v7702/_v7702.py y el `pagar` de v7702/t11-pagaste-todo.py);
las lecturas y cómo se probó, en v7704/LEEME.md. La escribió alguien que no construye (regla 12), solo desde el texto de 6t.8 y 6t.4.

  t01-afuera       tocar afuera (#shade): un pago igual al de «No» (sin all), saldo, aviso, sin hojas (o «Pagos de este mes» al día), «Tu mes», Deshacer
  t02-arrastrar    arrastrar la hoja hacia abajo (dedo por CDP): lo mismo; control: un arrastre corto no cierra
  t03-atras        atrás del navegador (history.back): lo mismo, y sigue en la app
  t04-escape       la tecla Escape: lo mismo
  t05-dos-cierres  dos cosas seguidas guardan UN pago: afuera y Escape, afuera y atrás, dos toques afuera, Escape y «No», «No» y Escape
  t06-si-no        controles: «Sí, era todo» y «No, me falta pagar» como en la v7.70.3; cerrar «Ya pagué» (sin pregunta) no guarda nada
  t07-quitada      la deuda llega quitada del otro teléfono con la pregunta abierta: «No», «Sí», afuera, atrás, Escape y arrastrar no guardan nada

Con la v7.70.3 fallan t01, t02, t03, t04 y t05 (cerrar no guarda: 6t.8 punto 1); pasan t06 y t07 (lo que no cambia).

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome MOTORES=chromium MOTOR=chromium
  python v7704test.py [carpeta-de-la-app]      (o APP=carpeta; sin nada: ../app)
  SOLO=t05-dos-cierres  (o SOLO=t05)            uno o varios (coma); también python v7704/t05-dos-cierres.py [carpeta]
  También con la otra letra:  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v7704test.py ...   (nunca FONTCONFIG_FILE vacío)
"""
import asyncio, importlib, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'v7704'))
from _v7704 import correr_casos  # noqa: E402

NOMBRES = ['t01-afuera', 't02-arrastrar', 't03-atras', 't04-escape', 't05-dos-cierres', 't06-si-no', 't07-quitada']
CASOS = [(n, importlib.import_module(n).caso) for n in NOMBRES]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'v7704test'))
