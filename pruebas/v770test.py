"""v770test.py · pruebas de la v7.70 «PRO», escritas desde el spec «6q. v7.70 · PRO». Un archivo por regla en pruebas/v770/; el ayudante es
v770/_v770.py (que usa los de la v7.66, v7.65 y v7.64) y el modelo v770/pro_ref.py (escrito desde el spec, no desde la app). Las escribió quien
construye (regla 12: se dice en _v770.py); los números salen del modelo o de los casos fijos del spec, nunca de la pantalla.

  t70-r01   R1, R14 (archivos), R16: qué gasto cuenta, g de k, cleanPro, proAdd, 300 al azar (7701)     falla con la v7.66: no hay proList
  t70-r02   R2, N1: el monto y el comercio de un aviso, proLastK, 400 avisos al azar (7702)         falla con la v7.66: no hay proParse
  t70-r05   R3, R4, R5: lo gastado (B, Q, G) del período, casos fijos + N al azar (semilla 7705)          falla con la v7.66: no hay proSpent
  t70-r07   RETIRADA por spec 6u.3 (la cajita «Por semana», N2 y N3, sale; vuelve «Por día», 6o.1): la reemplaza pruebas/v780test.py c03 y c13 («Por día» con free − G, B7)
            (el archivo t70-r07.py se queda como estaba, ya no se corre)
  t70-r08   RETIRADA por spec 6u.3 (las cajitas «Esta semana» y «Sin grupo» salen): la reemplaza pruebas/v780test.py c11 (la hoja de un grupo y la lista de gastos, 6u.4 pantallas 2 y 2b)
            (el archivo t70-r08.py se queda como estaba, ya no se corre)
  t70-r09   RETIRADA por spec 6u.3 (las barras de «Tu mes» y sus líneas salen): la reemplaza pruebas/v780test.py c02 y c03 (la tarjeta de lo básico con sus barras de B6 y «Tu mes» sin barras, con la fila de G)
            (el archivo t70-r09.py se queda como estaba, ya no se corre)
  t70-r10   R10, N6: la quincena del plan, S1–S5 por la hoja de pago, M29, fijos + azar (7710)           falla con la v7.66: no hay proQuin
  t70-r10b  R10b, N7, N9, N10: la quincena de hoy y su frase («Pasá…», «no alcanza…»), fijos + azar (7711)   falla con la v7.66: no hay proQuin
  t70-r12   R12: cambiar el día de pago cambia el período; los gastos no cambian de fecha               falla con la v7.66: no hay proSpent
  t70-r14   R14, R6, R17, H8: ejemplos, «Borrar todo», dataSig, prender y apagar no cambia nada más      falla con la v7.66: no hay proList
  t70-p6    6q.9 a (P6 A): «Ya pagué» de una compra a cuotas con un pago mayor que el saldo: «—» y sin la frase   falla con la v7.66
  t70-p8    6q.9 b (P8 A, B1): el margen de medio céntimo en el sticker, la tira y «Siguiente paso»   falla con la v7.66 (30,321.12 / 10,107.04)
            (cambia cuándo se gana un sticker: va a una ronda corta de Revisión aparte)
  t70-c01   6q.4 1, 2, 12, R13: Tu plata con el PRO prendido y apagado, contra el modelo, ES/EN, 320/390   falla con la v7.66
  t70-c02   6q.4 4–7, R2, R2b, R11: pegar, la hoja del gasto, quitar, a mano, P5, en dólares, esc()      falla con la v7.66
  t70-c03   6q.4 3, 8–11, 70-Q11: la hoja del PRO, el ingreso con la quincena, «Por semana», la quincena  falla con la v7.66
  t70-c04   6q.8 y 6q.6: la tanda de cajitas para todos (1 A, 4 A, 5 A, 7 A, 13 A, 22 A, 23 A, 24 A)   falla con la v7.66
  t70-c05   6q.4 8 y 10, N3: la forma de las cajitas del PRO con los datos de ejemplo (el ingreso 2 × 2, «Por semana» 2 × 2 parejo, nada fuera
            ni cortado), 320/375/390/440, día y noche, ES/EN; correrla con las dos letras                    falla con 0a2f2ed
  t70-c06   6m.2 y 70-Q24: en cada cajita el número a 12 px o menos del texto del rótulo (también «Spent» al lado de «You have left
            today»), y los números de cada pareja a la misma altura (¿Y si…? también), 320/375/390/440, día y noche, ES/EN, dos letras   falla con b8f651e
  t70-t01   6p.6 (nota del 26 oct): pp_ct_mn1_b termina como ct_mn1_b («Tu ahorro de emergencia está abajo.» / «…further down.»),
            en el diccionario y en el consejo de Tu plata con el PRO, ES/EN                                     falla con 94034cb

Mutantes: python v770/mutantes.py [NOMBRE,...] corre cada mutante sobre una copia de app/ y espera que su prueba falle.

Uso (desde pruebas/):
  CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v770test.py [carpeta-de-la-app]      (o APP=carpeta)
  SOLO=t70-r05 | SOLO=t70-r05,t70-r07     uno o varios;   N=40 python v770test.py   escenarios al azar (por defecto 150)
  También con la otra letra:  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v770test.py ...   (nunca FONTCONFIG_FILE vacío)
"""
import asyncio, importlib, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'v770'))
from _v770 import correr_casos  # noqa: E402

NOMBRES = ['t70-r01', 't70-r02', 't70-r05', 't70-r10', 't70-r10b', 't70-r12', 't70-r14', 't70-p6', 't70-p8', 't70-c01', 't70-c02', 't70-c03', 't70-c04', 't70-c05', 't70-c06', 't70-t01', 't70-q1']
CASOS = [(n, importlib.import_module(n).caso) for n in NOMBRES if os.path.exists(os.path.join(AQUI, 'v770', n + '.py'))]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'v770test'))
