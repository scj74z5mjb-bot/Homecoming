"""v7662test.py · pruebas de la v7.66.2 (spec «6r, v7.66.2», 26 oct). Un archivo por punto en pruebas/v7662/; el ayudante es v7662/_v7662.py.
Las escribió quien construye (regla 12, se dice en _v7662.py); cada una se vio fallar con la v7.66.1 (19f379c; k13, con 9f98a74).

  k1-colchon       6r.1  los stickers 10, 11 y 12 de la app son los del colchón (md5 de los PNG y píxeles del mapa WEBP y de app/stk)   falla: cojines
  k2-sin-masabajo  6r.2  la píldora «Más abajo» no sale en ninguna pantalla (4 pestañas, Ajustes, bienvenida, Armá tu plan; 320 y 390; ES y EN)   falla: sale
  k3-dona          6r.3  la dona de «Debés en total» con trazo de 36 (antes 24), el borde de afuera igual, el centro sin chocar a 320/390/440   falla: 24
  k4-sigpaso       6r.4 a  la hoja «Siguiente paso» en cajitas (Tenés hoy · Te faltan / Ahorro al mes · Llegás), sin la frase   falla: solo la frase
  k5-extra         6r.4 b  «Anotar un pago extra» con las cajitas de «Ya pagué» (Bajó la deuda · Horas a casa), sin la frase pay_preview   falla: la frase
  k6-deuda         6r.4 c  la hoja de una deuda: «Sus datos» en cajitas 2 × 2 (en columna debajo de 360, 6m.2), «Cambiar» de 44 px; préstamo con la póliza ancha   falla: filas
  k7-pago          6r.4 d  «Cuánto pago al mes»: «Tus pagos · al mes» arriba, la pregunta sola, «Al mes, en total» debajo del campo   falla: frases
  k8-cuotas        6r.4 e  la hoja «Tus cuotas»: una cajita «Al mes · ₡…» (del ancho de las filas) en vez de «Tus cuotas · ₡… al mes»   falla: la línea
  k9-anual         6r.4 f  el gasto del año: «Si empezás hoy de cero…» a 12 px de las cajitas (la frase de 6p.8 igual)   falla: 0 px
  k10-anuales      6r.4 j  Tu plata › «Gastos del año»: una cajita papel «Apartá al mes · ₡… · y ninguno te agarra desprevenido»   falla: la frase
  k11-paso3        6r.4 k  Armá tu plan, paso 3: «Te quedan · ₡… · al mes para todo lo demás» en una cajita blanca, sin la caja de color   falla: la frase
  k12-paso5        6r.4 l  Armá tu plan, paso 5: «Ahorro al mes · ₡…» en una caja como «Empezás por», en vez de «Y apartás … al mes…»   falla: la frase
  k13-arte         6r.7  el arte de las tarjetas: carreta (hourglass), repisa (wallet) y ventana A de noche (sunrise) en el mapa WEBP, 1200 × 896, contra los PNG
                         aprobados; «Lo que te queda» y «Debés en total» de borde a borde sin tiras a 320/360/390/440, día y noche; velo lleno donde empieza el texto   falla: arte de antes y tiras
  k14-arte-chico   6r.8  (v7.66.3) la bienvenida paso 4 y las hojas «Por día», «Qué podés mover» y lo básico con el reloj de arena y la billetera de la v7.66.1
                         (md5 contra 6156226, hourglass_mini y wallet_mini), día y noche; las tarjetas grandes siguen con la carreta y la repisa (md5 contra 298cb8a)   falla: la carreta y la repisa en chico

Uso (desde pruebas/):
  CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v7662test.py [carpeta-de-la-app]      (o APP=carpeta)
  SOLO=k1-colchon                     uno o varios (coma)
  También con la otra letra:  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v7662test.py ...   (nunca FONTCONFIG_FILE vacío)
"""
import asyncio, importlib, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'v7662'))
from _v7662 import correr_casos  # noqa: E402

NOMBRES = ['k1-colchon', 'k2-sin-masabajo', 'k3-dona', 'k4-sigpaso', 'k5-extra', 'k6-deuda', 'k7-pago', 'k8-cuotas', 'k9-anual', 'k10-anuales', 'k11-paso3', 'k12-paso5', 'k13-arte', 'k14-arte-chico']
CASOS = [(n, importlib.import_module(n).caso) for n in NOMBRES if os.path.exists(os.path.join(AQUI, 'v7662', n + '.py'))]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'v7662test'))
