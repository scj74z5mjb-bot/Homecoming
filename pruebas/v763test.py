"""v763test.py · pruebas de la v7.63 («Piel»), escritas desde el plan de Diseño (plan-maquetas-a-app, Fase 1, P7 a P17) y el spec propuesto
6m (6m.2, 6m.3, 6m.6 a 6m.11, 6m.13 y 6m.15), con las palabras de Wilmer (LENGUAJE.md). Un archivo por punto en pruebas/v763/.
Regla 12: quien escribió esto no leyó cómo se construye la v7.63. De la app solo se usa lo que ya existía en la v7.62 para LLEGAR a cada
pantalla (data-action, claves del diccionario, #view, #sheet); lo que se mide se lee en lo dibujado (medidas, colores calculados, texto visto).

Casos:
  p07  barras de avance de 18 px (camino, ahorro, álbum)                p13  «¿Cómo funciona esta pantalla?» al final de las 4 pestañas
  p08  flechitas en ancho − 43; en «Pagos de este mes», pegadas          p14  en las hojas, arte chico a la derecha, nunca en franja
  p09  monedas de Ajustes de 44 px de ancho o más                        p15  densidad compacta (alto < 700 o ancho < 375), al abrir y al girar
  p10  «Ya pagué», «Ya lo pagué» y «Anotar el pago» en albaricoque       p16  la cajita como pieza (donde ya haya cajitas)
  p11  rótulos de cajitas en minúscula; los de tarjetas, en mayúscula    p17  «‹ Atrás» arriba en la pantalla del respaldo (HC_RESPALDO=true)
  p12  en las filas, el único ícono es el «?» de ct_help

Uso (desde pruebas/):
  CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v763test.py [carpeta-de-la-app]      (o APP=carpeta)
  SOLO=p10 | SOLO=p07,p15      uno o varios;   python v763/p10.py [carpeta]   corre uno solo
  También con la otra letra:  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v763test.py ...   (nunca FONTCONFIG_FILE vacío)
Reloj fijo: viernes 2 de octubre de 2026, 10:00 en Costa Rica. Estado: EST() de v763/_v763.py (tres deudas, ahorro, un gasto del año).
Cada caso imprime un JSON. Claves «ok_*»: deben ser verdaderas; «ok_control_*»: la parte que demuestra que el caso mide algo (la pantalla abre,
el botón está, hay barras); «info_*»: solo se leen; «errores*»: vacíos. Termina con assert.

Con la v7.62 (9d6ad5e), con las dos letras: fallan p07, p08, p09, p10, p11, p12, p13, p15, p16 y p17, cada uno por lo que busca; p14 pasa
(ya se cumple: el arte de las hojas es de 96 × 72 a la derecha). Lo que ya se cumple dentro de un caso que falla (la flechita de «Pagos de este
mes» ya va pegada; ninguna fila lleva ícono; los botones azules siguen azules; el contraste de hoy ya pasa) lo dice el informe.
Para ver que cada caso puede pasar y fallar, se corrió contra una copia de la app hecha fuera del repo con el CSS mínimo de cada punto (pasa
entera) y contra una mutación por caso (cada una tumba su caso): ver v763-pruebas-informe.md en el scratchpad de la coordinación.
Los supuestos de cada caso están en el docstring de su archivo.
"""
import asyncio, importlib, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, 'v763'))
from _v763 import correr_casos  # noqa: E402

NOMBRES = ['p07', 'p08', 'p09', 'p10', 'p11', 'p12', 'p13', 'p14', 'p15', 'p17']
# p16 (la cajita, 6m.2) entra con su primer uso en la v7.64: hasta entonces falla (no hay cajitas) y no se corre por defecto. SOLO=p16 la corre.
if 'p16' in os.environ.get('SOLO', ''):
    NOMBRES.append('p16')
CASOS = [(n, importlib.import_module(n).caso) for n in NOMBRES]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'v763test'))
