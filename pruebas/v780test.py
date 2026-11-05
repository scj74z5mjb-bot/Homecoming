"""v780test.py · prueba independiente de la v7.80: spec 6u (el presupuesto del PRO por cajitas).
Un archivo por caso en pruebas/v780/; el ayudante es v780/_v780.py (el modelo de 6u.2, los lectores de pantalla y el comparador), el azar es
v780/_azar780.py; qué mide cada caso y qué dice y qué no dice el spec, en v780/LEEME.md. La escribió alguien que no construye (regla 12), solo
desde el texto de 6u (y lo que 6u nombra de antes), sin ver el código.

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium
  python v780test.py [carpeta-de-la-app]      (o APP=carpeta; sin nada: ../app)
  SOLO=c05-dias-de-pago  (o SOLO=c05)         uno o varios (coma); también python v780/c05-dias-de-pago.py [carpeta]
  También con la otra letra:  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v780test.py ...   (nunca FONTCONFIG_FILE vacío)
  V780_N=50 python v780test.py                menos estados al azar en c02 (la cobertura solo se exige con 500)
"""
import asyncio, importlib, os, sys
os.environ.setdefault('V780_INIT', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pegar_init.js'))  # v7.100 (spec 6az.8): «Pegar lo del banco» escondido en la beta; los casos de la v7.80 se escribieron con el botón

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'v780'))
from _v780 import correr_casos  # noqa: E402

NOMBRES = ['c01-contrato', 'c02-modelo-500', 'c03-fijos', 'c04-invariantes', 'c05-dias-de-pago', 'c06-dos-numeros', 'c07-llegan', 'c08-pantalla', 'c09-guardar', 'c10-quincena', 'c11-hojas', 'c12-textos', 'c13-sin-tarjeta']
CASOS = [(n, importlib.import_module(n).caso) for n in NOMBRES]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'v780test'))
