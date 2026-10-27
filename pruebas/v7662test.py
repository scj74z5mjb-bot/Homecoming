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
  k13-arte         6r.7 y 6r.9  el arte de las tarjetas: repisa (wallet) y ventana A de noche (sunrise) en el mapa WEBP, 1200 × 896, contra los PNG aprobados;
                         (6r.9) hourglass = el reloj de arena de la v7.66.1 (md5 contra 6156226), sin la carreta en el mapa, CSS de .fr-reloj de 6156226, Deudas con el
                         reloj del tema; «Lo que te queda» de borde a borde sin tiras a 320/360/390/440, día y noche; velo lleno donde empieza el texto   falla: arte de antes y tiras; con b6c6342, la carreta
  k14-arte-chico   6r.8  (v7.66.3) la bienvenida paso 4 y las hojas «Por día», «Qué podés mover» y lo básico con el reloj de arena y la billetera de la v7.66.1
                         (md5 contra 6156226, hourglass y wallet_mini; 6r.9: sin hourglass_mini), día y noche; Deudas con el reloj de arena y Tu plata con la repisa   falla: la carreta y la repisa en chico; con b6c6342, la carreta
  k15-repisa-y-carreta  6r.9  (v7.66.3) en la bienvenida (pasos 0–6), las 4 pestañas, las hojas de botonestest y las de Tu plata, Armá tu plan (0–5), el álbum y un sticker,
                         día y noche: la repisa solo dentro de #moneyCard y la carreta en ningún lado (md5 de cada imagen visible: img, fondo y <image>)   falla con 298cb8a y b6c6342
  k16-franja-igual  6r.11 (v7.66.5) el texto de la tarjeta grande empieza a la misma altura en Hoy, Deudas y Tu plata (±1 px) a 440/390/360/320, día y noche   falla con d176837
  k17-lista-27oct   6r.12 (v7.66.6) cada etiqueta de la dona (punto y número) a 15 px o más del aro a 440 y 8 o más en angostas, dentro del margen de 16 px, raya bajo «Pagos anotados», los números de los títulos con «HC cifras» (solo 0–9), rayas entre filas de «Pagos de este mes» (ninguna junto a la elegida)   falla con 02cf5d9 (a, b, c, d), con 20745ba (a, d) y con e096089 (c)
  k18-camino-cajitas 6r.13 (v7.66.7) «Cuánto del camino llevás»: dos cajitas en vez de filas sueltas, en fila desde 360 y en columna a 320   falla con bcd0e06
  k19-atras-consejos 6r.15 (v7.66.7) atrás cierra los consejos de Tu plata y no vuelven solos 0,7 s después (6l A, F2)   falla con 76b2d4e
  k20-ajustes-fondo  6r.16 (v7.66.8) en Ajustes la hoja de un dato deja las filas atrás, oscurecidas; de noche el fondo oscurece   falla con 7b966da
  k21-arte-chico-nuevo 6r.17 (v7.66.8) taza, libreta, sobre, recibos, tarjetas y tenis nuevos, sin sombra, en cada lugar y tema   falla con 7b966da
  k22-calendario-noche 6r.18 (v7.66.8) la ventana de «Pagos de este mes» de noche es la nueva; el día igual   falla con 7b966da

Uso (desde pruebas/):
  CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v7662test.py [carpeta-de-la-app]      (o APP=carpeta)
  SOLO=k1-colchon                     uno o varios (coma)
  También con la otra letra:  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v7662test.py ...   (nunca FONTCONFIG_FILE vacío)
"""
import asyncio, importlib, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'v7662'))
from _v7662 import correr_casos  # noqa: E402

NOMBRES = ['k1-colchon', 'k2-sin-masabajo', 'k3-dona', 'k4-sigpaso', 'k5-extra', 'k6-deuda', 'k7-pago', 'k8-cuotas', 'k9-anual', 'k10-anuales', 'k11-paso3', 'k12-paso5', 'k13-arte', 'k14-arte-chico', 'k15-repisa-y-carreta', 'k16-franja-igual', 'k17-lista-27oct', 'k18-camino-cajitas', 'k19-atras-consejos', 'k20-ajustes-fondo', 'k21-arte-chico-nuevo', 'k22-calendario-noche']
CASOS = [(n, importlib.import_module(n).caso) for n in NOMBRES if os.path.exists(os.path.join(AQUI, 'v7662', n + '.py'))]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'v7662test'))
