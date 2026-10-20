"""v766test.py · pruebas de la v7.66 «Tu mes», escritas desde el spec «6o, v7.66 · Tu mes» y el borrador de convenciones (versión 5, 275765a).
Un archivo por punto en pruebas/v766/; el ayudante es v766/_v766.py (que usa los de la v7.65 y la v7.64). Las escribió quien construye (regla 12:
se dice en _v766.py); los números salen de modelos en Python escritos aparte (K1, K2, K5), nunca de la pantalla.

  t66-dia     6o.1 a–c  K1: «Por día» y su hoja contra el modelo, fijos del borrador + N al azar (semilla 766)   falla con la v7.65: no hay cajita
  t66-c5      6o.1 b    C5: sin cajita y la de los días sola y ancha; control con dos cajitas                    falla: el control sin «Por día»
  t66-semana  6o.1 d, 6o.7  C7: sin «por semana»; los dos consejos; los textos de 6o.7; las claves borradas        falla: mn_week y «por semana»
  t66-ing     6o.2 a, b, d  K2: tres cajitas, «Cada mes» = Tu mes = Ajustes, C13, C32, «Cambiar», 66-Q4          falla: no hay cajitas
  t66-sug     6o.2 c    K2: C15 y C33, la sugerencia en filas                                                     falla: una frase, sin filas
  t66-guardar 6o.2 b    K2: guardar en la hoja = guardar en Ajustes                                               falla: no hay «Cambiar»
  t66-u6a     6o.3, U6 1, 2, 11, 13 y K5: las cuentas de las horas y la revelación = Hoy                         falla: sin pregunta de horas; ÷ 173
  t66-u6b     6o.3, U6 3–7, 9, 10b, 15–17: la pregunta de horas                                                  falla: después del ingreso, la revelación
  t66-u6c     6o.3 a, f, U6 8 y C29: los textos de las horas                                                      falla: no están
  t66-u6aj    6o.3 c–e, U6 12, C30, C31: Ajustes y sin salario                                                    falla: fila por mes; «0 h»
  t66-u6dis   6o.3, U6 10: la pregunta de horas a 320/360/390, ES y EN, día y noche                               falla: no hay pregunta
  t66-diacol  6o.1 c (N4 del 20 oct): en la hoja «Por día» los tres montos en la misma columna, 320/360/390/440, ES y EN, día y noche   falla con e7b0af2: el dibujo acorta la primera fila

Mutantes (K6 del borrador): python v766/mutantes.py [NOMBRE,...] corre cada mutante sobre una copia de app/ y espera que su prueba falle.

Uso (desde pruebas/):
  CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v766test.py [carpeta-de-la-app]      (o APP=carpeta)
  SOLO=t66-dia | SOLO=t66-dia,t66-c5     uno o varios;   N=40 python v766test.py   t66-dia con 40 escenarios al azar (por defecto 400)
  También con la otra letra:  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v766test.py ...   (nunca FONTCONFIG_FILE vacío)
Reloj fijo: viernes 2 de octubre de 2026, 10:00 en Costa Rica, salvo donde un caso dice otro.
"""
import asyncio, importlib, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'v766'))
from _v766 import correr_casos  # noqa: E402

NOMBRES = ['t66-dia', 't66-c5', 't66-semana', 't66-ing', 't66-sug', 't66-guardar', 't66-u6a', 't66-u6b', 't66-u6c', 't66-u6aj', 't66-u6dis', 't66-diacol']
CASOS = [(n, importlib.import_module(n).caso) for n in NOMBRES if os.path.exists(os.path.join(AQUI, 'v766', n + '.py'))]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'v766test'))
