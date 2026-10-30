"""v764test.py · pruebas de la v7.64 («Pantallas»), escritas desde el spec «6m, v7.64 · Las pantallas» (aprobado por Wilmer el 17 oct, 23:37:13Z),
8f y «Pruebas de la v7.64». Un archivo por regla en pruebas/v764/ (q01 a q28); el ayudante es v764/_v764.py.
Regla 12: quien escribió esto no leyó cómo se construye la v7.64. De la app solo se usa lo que ya existía en la v7.63 para LLEGAR a cada
pantalla (pestañas, Ajustes, data-action de las hojas que no cambian, claves del diccionario, #view, #sheet, #tour); lo nuevo se busca por su
texto (el del spec) o por su forma, y se mide en lo dibujado. Lo que tiene números va contra modelos escritos desde el spec (_v764.py).

Casos (con la v7.63, d36e0d2, la del contenedor; salidas en el scratchpad de la coordinación, v764t-salidas/):
  q01  Hoy: el orden de 6m.1 a; U3 debajo del pago; «Anotar un pago extra» como fila      falla: sin cajitas ni consejo; la fila va en tarjeta
  q02  las cuatro cajitas: rótulos, botón entero, «›», 2 × 2 o columna, números = modelo    falla: no hay cajitas
  q03  lo que abre cada cajita                                                           falla: no hay cajitas
  q04  «Hasta tu día de pago» no cambia de rótulo cuando no alcanza                       falla: no hay cajita
  q05  con ₡0 la cajita dice ₡0 y la hoja la frase                                       falla: no hay cajita del ahorro
  q06  la tasa supuesta: solo con el 20 %, gris, sin tarjeta, debajo de las cajitas        falla: va en la tarjeta de horas, también con «No la sé»
  q07  el consejo arriba de «¿Cómo funciona…?» en Hoy, y no en Tu plata                   falla: el consejo está en Tu plata
  q08  «sin bajar» a 320 × 568 con áreas seguras, con y sin la tarjeta del nombre         falla con la tarjeta del nombre (sin ella ya pasa)
  q09  Deudas: el orden de 6m.4 a; «Tu plan» y «Cuánto va…» en dos tarjetas                falla: orden y una sola tarjeta (las filas sin borde ya pasan)
  q10  el carrusel, «{pct}% pagado» = modelo, «Ver todas en lista» y vuelta, cuotas fuera   falla: no hay carrusel
  q11  deslizar en la lista: «Ya pagué» albaricoque solo con pago pendiente, lo mismo que Hoy  falla: no hay lista
  q12  «Debés en total» con el reloj en franja y contraste ≥ 4,5:1                        falla por la franja (el contraste ya pasa)
  q13  franja en la tarjeta del pago y en «Lo que te queda»                               falla: arte chico a la derecha
  q14  la dona «Cambia el centro»                                                        falla: el centro no cambia, fila de total
  q15  Ajustes: «Moneda ₡ ›» encima de «Más», su hoja, set_more_sub nuevo                  falla: no hay fila «Moneda»
  q16  Tu plata sin aguinaldo ni consejo; la cajita de los días = modelo                   falla: aguinaldo y consejo a la vista
  q17  ahorro: «Agregué» y «Usé» bajo la barra, «Siguiente paso» y «Entradas y salidas»     falla: no hay cajitas (la barra y los botones ya pasan)
  q18  el aguinaldo en «Lo que te llega al mes», misma sugerencia; el paso de noviembre     falla: la hoja no trae el aguinaldo
  q19  «Pagos de este mes»: elegir, flechita aparte, un solo «Ya pagué», «Faltan»           falla: un «Ya pagué» por fila
  q20  Progreso: barra en la fila del camino, «Deshacer» al final, recorrido               falla: barra en la hoja, «Deshacer» arriba (el recorrido ya pasa)
  q21  la tira de 26 stickers que se desliza, el cuarto asoma 10 px                       falla: tres stickers fijos
  q22  el recorrido de Hoy: 4 tarjetas, ilumina las cajitas, ct_today3_b nuevo             falla: ilumina las tarjetas viejas, texto viejo
  q23  los textos nuevos y los que no cambian, paridad                                   falla: faltan los nuevos
  q24  siempre: esc(), «(?<», :root, caché, letra 14 y toques 44                          falla: sin carrusel ni lista, caché v7.63
  q25  pruebas/v763/p16.py tiene que pasar                                               falla: no hay cajitas
  q26  las filas de la lista de Deudas no tapan las pestañas al bajar                    falla: la fila (z-index 1) queda encima
  q27  después de deslizar, el primer toque fuera de una fila funciona                  falla: ese toque no hace nada
  q28  6m.1 m: en Hoy «Más abajo» no sale nunca; desde la v7.66.2 (6r.2) tampoco en Deudas   falla: con todo pagado sale en Hoy (320×600, 640; 440 EN); con la v7.66.1, en Deudas
Ninguno pasa entero con la v7.63. Para ver que cada uno puede pasar y fallar, se corrió contra maquetas sobre la v7.63 hechas fuera del repo
(pasan) y contra mutaciones (q12 sin velo, q15–q24 con su pieza mal); ver el informe de la coordinación.

Uso (desde pruebas/):
  CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v764test.py [carpeta-de-la-app]      (o APP=carpeta)
  SOLO=q10 | SOLO=q02,q15      uno o varios;   python v764/q10.py [carpeta]   corre uno solo
  También con la otra letra:  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v764test.py ...   (nunca FONTCONFIG_FILE vacío)
  V764_INIT=archivo.js agrega un script de inicio (solo para probar las pruebas con maquetas o mutaciones; nunca para dar por buena la app).
Reloj fijo: viernes 2 de octubre de 2026, 10:00 en Costa Rica (q16 y q18 cambian la fecha). Estados: EST() y EST_PAGOS() de v764/_v764.py.
Cada caso imprime un JSON. Claves «ok_*»: deben ser verdaderas; «ok_control_*»: la parte que demuestra que el caso mide algo; «info_*»: solo
se leen; «errores*»: vacíos. Termina con assert. Los supuestos de cada caso están en el docstring de su archivo.
No comprobado en iPhone: el deslizar contra el gesto de atrás, la franja con la letra de Apple, el carrusel con el dedo (lo mira Wilmer).
"""
import asyncio, importlib, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'v764'))
from _v764 import correr_casos  # noqa: E402

# v7.82 · q21 (la tira de stickers que se desliza) se retira: la tira ya no existe, Wilmer la cambió por la fila «Tus logros» (P054, tarjeta 30 oct
# 04:22:28Z; spec 6w.8). Lo nuevo (sin tira, la fila dice lo del álbum y lo abre) lo mide v782test c22. El archivo v764/q21.py queda para leer.
NOMBRES = ['q%02d' % i for i in range(1, 29) if i != 21]
CASOS = [(n, importlib.import_module(n).caso) for n in NOMBRES]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'v764test'))
