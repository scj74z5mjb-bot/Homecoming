"""v765test.py · pruebas de la v7.65 («Textos»), escritas desde el spec «6n, v7.65 · Textos». Un archivo por punto en pruebas/v765/;
el ayudante es v765/_v765.py (que usa el de la v7.64).

Lo que se construye en la v7.65, con las respuestas de Wilmer del 20 oct (65-P1 a 65-P5, todas A), sin lo marcado [aparte] y sin cambiar
ninguna cuenta (R1 a R7 van a la revisión de la matemática aparte):
  t65-p31   6n.2   «36%» sin espacio: ninguna frase con espacio antes del %, las 13 claves, tip23 con comas         falla con la v7.64: 13 con espacio
  t65-p30   6n.3   «Lo de más, a tus deudas» / «Extra, toward your debts» en «Cuánto pago al mes»                   falla: «Lo de más, al mes»
  t65-nombre 6n.15 la tarjeta del nombre sale de Hoy; la bienvenida y Ajustes lo siguen preguntando                   falla: Hoy muestra #nameCard
  t65-p26a  6n.4 d (el nombre) «Ahorro de emergencia» en «Tu mes», un renglón a 375 y 390                             falla: «Apartá tu ahorro de emergencia»
  t65-p27i  6n.5 i «Cualquier monto cuenta.» en la hoja «Agregué»; «Para eso está.» en «Usé»                          falla: sin bajada en «Agregué»
  t65-p29   6n.7 a–c «Qué podés mover ›» y su hoja con tres puertas                                                   falla: no hay fila
  t65-p32   6n.8   «Esta deuda ya está en cero.»: a 360 px o más y en la hoja, un renglón; a 320 px en la lista, 2 renglones como mucho con «en cero.» / «at zero.» juntos (6n.8 c, v7.114; falla sin el espacio que no parte)
  t65-p25   6n.9 a, e  las 58 claves del anexo A (sin wz2_h, que espera 65-P4) y ess_sheet_b                            falla: textos largos
  t65-p25d  6n.9 d «Hoy todavía debés…» y «Tu deuda» fuera de la hoja de la deuda                                       falla: están
  t65-p25g  6n.9 g las 7 frases cortas del paso 4                                                                     falla: textos largos
  t65-p2wz  6n.9 f (65-P4 A) el paso 2 con la cajita «Tus pagos · {mins} · al mes, ya está contado» y la pregunta corta     falla: frase y pregunta con el monto
  t65-nuevos 6n.12 (65-P3 A) apr_note_sh en la hoja de la deuda; apr_note, rem_hint y wi_extra_how nuevos             falla: textos de la v7.64
  t65-p33   6n.10 (65-P1 A) la hoja «Ya pagué» yp-3                                                                     falla: no hay cajitas
  t65-wi    6n.11 (65-P2 A, 65-P3 A) ¿Y si…? con cajitas (tabla T5)                                                    falla: frases largas
  t65-rojo  «Rojo de noche y peso (20 oct)» (A: rojo vivo) el botón rojo de noche a 4,5:1 o más, de día igual           falla: 2,42:1
Lo que la v7.65 dejó sin construir y entra en la v7.65.1 (nota de arriba de 6n; 65-Q19 a 65-Q22):
  t65-p26   6n.4 a, b, d  el estado de cada fila de «Tu mes»: «Por pagar», «Pagadas {n} de {m}», «Por apartar»            falla con 015aad1: «Al mes, en total»
  t65-p27   6n.5 a–h  «faltan {amount} · {mes}» debajo del monto de «Siguiente paso», en una línea o en dos            falla: sin línea
  t65-p28   6n.6 a–f  «Faltan {n} h para {name}.» en el tarrito y lo que falta en la tira de stickers                falla: «Tu tarrito hacia…», «{have} de {need}»
  t65-wiplain 65-Q18 ¿Y si…? decide la caja de color por las cajitas, no por el HTML (un nombre «wi-caj»)          falla: sin caja con ese nombre

Uso (desde pruebas/):
  CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v765test.py [carpeta-de-la-app]      (o APP=carpeta)
  SOLO=t65-p31 | SOLO=t65-p31,t65-p30      uno o varios;   python v765/t65-p31.py [carpeta]   corre uno solo
  También con la otra letra:  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v765test.py ...   (nunca FONTCONFIG_FILE vacío)
Reloj fijo: viernes 2 de octubre de 2026, 10:00 en Costa Rica (el de v764/_v764.py).
"""
import asyncio, importlib, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'v765'))
from _v765 import correr_casos  # noqa: E402

NOMBRES = ['t65-p31', 't65-p30', 't65-nombre', 't65-p26a', 't65-p27i', 't65-p29', 't65-p32', 't65-p25', 't65-p25d', 't65-p25g', 't65-p2wz', 't65-nuevos', 't65-p33', 't65-wi', 't65-rojo', 't65-p26', 't65-p27', 't65-p28', 't65-wiplain']
CASOS = [(n, importlib.import_module(n).caso) for n in NOMBRES if os.path.exists(os.path.join(AQUI, 'v765', n + '.py'))]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'v765test'))
