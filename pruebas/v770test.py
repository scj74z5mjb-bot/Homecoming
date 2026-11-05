"""v770test.py · pruebas de la v7.70 «PRO», escritas desde el spec «6q. v7.70 · PRO». Un archivo por regla en pruebas/v770/; el ayudante es
v770/_v770.py (que usa los de la v7.66, v7.65 y v7.64) y el modelo v770/pro_ref.py (escrito desde el spec, no desde la app). Las escribió quien
construye (regla 12: se dice en _v770.py); los números salen del modelo o de los casos fijos del spec, nunca de la pantalla.

Al día con el spec «6u, v7.80» (el PRO con grupos propios: B0 a B9, 6u.3, 6u.4, 6u.6, 80-Q1 y 80-Q5): el modelo pro_ref.py cuenta Sg, O, X, G, «Lo que te queda» = free − G,
«Por día» y la quincena (B9) como dice 6u, con la línea del spec en cada función; las pruebas leen bgState() y la pantalla y comparan con el modelo. Las reglas que 6u.3 saca
(R7 «Por semana», R8 «Esta semana» y «Sin grupo», R9 las barras de «Tu mes») se retiraron: sus casos se quedan en la carpeta y no se corren; las reemplaza pruebas/v780test.py.
Al día con el spec «6ad, v7.87» («anotar gratis», 1 nov): pro_ref.bg() y pro_ref.quincena() siguen 6ad.2 (con salario y lo básico hay tarjeta con el PRO o sin él;
sin grupos M = ess y G = máx(0, Sg − M) + O; la cajita de hoy de la quincena resta G, no Gh) y 6ad.1 (la quincena es gratis); r05, r10, r10b, r14, c01, c04 y q1
cambian a propósito y cada cambio cita su punto de 6ad. Fallan con la v7.86.
Cada caso adaptado tiene que fallar con la v7.70.4 (python v770test.py <carpeta de la v7.70.4/app>). Lo que el spec no dice y se dejó en info_ va en la lista de la entrega.

  t70-r01   R1, R14 (archivos), R16 con B3 (6u): qué gasto cuenta (k de 6u: casa, comida, pasajes, familia, gustos, otros), la migración de los k viejos (com, pas, rec, gus), g sin uso, 300 al azar (7701)
                                                                                                          falla con la v7.70.4: no hay bgState
  t70-r02   R2, N1 con B3: el monto y el comercio de un aviso, proLastK (sin uno igual el grupo que viene marcado es «Otros»), 400 avisos al azar (7702)   falla con la v7.70.4
  t70-r05   adaptada (no se retira: B4, el período, se queda; R3 a R5 las reemplazan B5 a B7): lo gastado del período, Sg, O, X = M − Sg, G = máx(0, Sg − M) + O, casos fijos + N al azar (semilla 7705)
                                                                                                          falla con la v7.70.4: no hay bgState
  t70-r07   RETIRADA por spec 6u.3 (la cajita «Por semana», N2 y N3, sale; vuelve «Por día», 6o.1): la reemplaza pruebas/v780test.py c03 y c13 («Por día» con free − G, B7)
            (el archivo t70-r07.py se queda como estaba, ya no se corre)
  t70-r08   RETIRADA por spec 6u.3 (las cajitas «Esta semana» y «Sin grupo» salen): la reemplaza pruebas/v780test.py c11 (la hoja de un grupo y la lista de gastos, 6u.4 pantallas 2 y 2b)
            (el archivo t70-r08.py se queda como estaba, ya no se corre)
  t70-r09   RETIRADA por spec 6u.3 (las barras de «Tu mes» y sus líneas salen): la reemplaza pruebas/v780test.py c02 y c03 (la tarjeta de lo básico con sus barras de B6 y «Tu mes» sin barras, con la fila de G)
            (el archivo t70-r09.py se queda como estaba, ya no se corre)
  t70-r10   R10, N6: la quincena del plan, S1–S5 por la hoja de pago, M29, fijos + azar (7710)           falla con la v7.66: no hay proQuin
  t70-r10b  R10b, N7, N9, N10 con B9: la quincena de hoy y su frase («Pasá…», «no alcanza…»), Gh = máx(0, Sgh − eh) + Oh, fijos + azar (7711)   falla con la v7.70.4
  t70-r12   R12: cambiar el día de pago cambia el período; los gastos no cambian de fecha               falla con la v7.66: no hay proSpent
  t70-r14   R14, R6, R17, H8: ejemplos, «Borrar todo», dataSig, prender y apagar no cambia nada más      falla con la v7.66: no hay proList
  t70-p6    6q.9 a (P6 A): «Ya pagué» de una compra a cuotas con un pago mayor que el saldo: «—» y sin la frase   falla con la v7.66
  t70-p8    6q.9 b (P8 A, B1): el margen de medio céntimo en el sticker, la tira y «Siguiente paso»   falla con la v7.66 (30,321.12 / 10,107.04)
            (cambia cuándo se gana un sticker: va a una ronda corta de Revisión aparte)
  t70-c01   6u.3, 6u.4 1 y B6/B7: Tu plata con el PRO prendido y apagado, contra el modelo: «Lo que te queda» = free − G, la tarjeta de lo básico (X, barra grande, cajitas), la fila de G, «Tu mes» sin barras,
            el estado X < 0 («te pasaste de»), ES/EN, 320/390     falla con la v7.70.4
  t70-c02   6u.3 y 6u.4 2 y 2b, R2, R2b, R11: pegar, la hoja del gasto con los grupos en 2 × 3 (tocar el marcado lo deja en «Otros»), quitar, a mano, P5, en dólares, esc()      falla con la v7.70.4
  t70-c03   6u.4 5 y 6, 6q.4 3, 8–11, 70-Q11: la hoja del PRO, al activarlo se abre «Cuánto va a cada grupo», las puertas (80-Q5), el ingreso con la quincena, la quincena  falla con la v7.70.4
  t70-c04   6q.8 y 6q.6: la tanda de cajitas para todos (1 A, 4 A, 5 A, 7 A, 13 A, 22 A, 23 A, 24 A)   falla con la v7.66
  t70-c05   6u.4 1 a 5 y 6q.4 8 y 10: la forma de las cajitas del PRO con los datos de ejemplo (el ingreso 2 × 2, la tarjeta de lo básico 2 × 3 o columna a 320, las hojas de 6u.4, nada fuera
            ni cortado), 320/375/390/440, día y noche, ES/EN; correrla con las dos letras                    falla con la v7.70.4
            (hallazgo con la v7.80: «ok_*_b_rotulos» en inglés a 375 y 390, «Essentials a month» sale partido en medio de la palabra)
  t70-c06   6m.2 y 70-Q24: en cada cajita el número a 12 px o menos del texto del rótulo (la tarjeta de lo básico y las hojas de 6u.4 también; ya no está la hoja «Por semana»),
            y los números de cada pareja a la misma altura (¿Y si…? también), 320/375/390/440, día y noche, ES/EN, dos letras   falla con la v7.70.4
            (hallazgo con la v7.80: «ok_*_gap_tarjeta» en español, «Gustitos» al lado de «Lo básico al mes», número a 31 px del texto)
  t70-t01   6p.6 (nota del 26 oct): pp_ct_mn1_b termina como ct_mn1_b («Tu ahorro de emergencia está en Progreso.» / «…in Progress.», spec 6z.3; antes «está abajo.»),
            en el diccionario y en el consejo de Tu plata con el PRO, ES/EN                                     falla con 94034cb

Mutantes: python v770/mutantes.py [NOMBRE,...] corre cada mutante sobre una copia de app/ y espera que su prueba falle.

Uso (desde pruebas/):
  CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v770test.py [carpeta-de-la-app]      (o APP=carpeta)
  SOLO=t70-r05 | SOLO=t70-r05,t70-r07     uno o varios;   N=40 python v770test.py   escenarios al azar (por defecto 150)
  También con la otra letra:  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v770test.py ...   (nunca FONTCONFIG_FILE vacío)
"""
import asyncio, importlib, os, sys
os.environ.setdefault('V764_INIT', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pegar_init.js'))  # v7.100 (spec 6az.8): los casos de la v7.70 se escribieron con «Pegar lo del banco»

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'v770'))
from _v770 import correr_casos  # noqa: E402

NOMBRES = ['t70-r01', 't70-r02', 't70-r05', 't70-r10', 't70-r10b', 't70-r12', 't70-r14', 't70-p6', 't70-p8', 't70-c01', 't70-c02', 't70-c03', 't70-c04', 't70-c05', 't70-c06', 't70-t01', 't70-q1']
CASOS = [(n, importlib.import_module(n).caso) for n in NOMBRES if os.path.exists(os.path.join(AQUI, 'v770', n + '.py'))]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'v770test'))
