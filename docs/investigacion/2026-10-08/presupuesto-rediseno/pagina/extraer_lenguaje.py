#!/usr/bin/env python3
# Saca de la maqueta N (el lenguaje de diseño que Wilmer ya aprobó, LENGUAJE.md) solo las reglas de CSS que la página
# necesita encima de la v7.60: la franja del arte, las cajitas 2 x 2, las barras de 18 px, la fila del «?»
# y las flechitas de las tarjetas. («Ya pagué» en albaricoque lo pone la página, porque es una de las decisiones.) Se corre una vez; lo que sale (lenguaje.css) es lo que se guarda.
#
#   python extraer_lenguaje.py --v760 presu-v760.sinwebp.html --maqN maq-N/index.sinwebp.html
#
# Una regla entra si empieza (sin espacios) con uno de los PREFIJOS y no estaba en la v7.60. Nada se escribe a mano.
import argparse, difflib, os, re
AQUI = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument('--v760', required=True)
ap.add_argument('--maqN', required=True)
args = ap.parse_args()

def css(ruta):
    t = open(ruta, encoding='utf-8').read()
    i, j = t.index('<style>') + 7, t.index('</style>')
    return t[i:j].split('\n')

a, b = css(args.v760), css(args.maqN)
nuevas = [l[2:] for l in difflib.ndiff(a, b) if l.startswith('+ ') and not l[2:3].isspace()]   # las líneas con sangría están dentro de un @media: no entran
PREFIJOS = (
    '#view[data-tab="today"] .card,#view[data-tab="debts"] .card,#view[data-tab="savings"] .card{',   # tarjetas sin borde (E1)
    '.e3-hero{', '.e3-hero .', '.e3-hero.e3-mesa',                              # la franja
    '.e1-duo', '.mini ', 'button.mini', '#sheet .e1-duo', '#sheet .sh-duo',                          # las cajitas
    '.bar.thick', '.ach .steps-count .bar',                                                         # barras de 18 px
    '.lst{', '.lrow', '.lico', '.lt{', '.ltt{', '.lt small{',                                       # la fila «¿Cómo funciona…?» con el «?»
    '#jarHero .door{', 'h1+.jar-hero', '.e1-row', '.e1-endrow',                                      # flechitas y márgenes
)
sal = []
for l in nuevas:
    s = l.strip()
    if any(s.startswith(p) for p in PREFIJOS):
        sal.append(s)
cab = ('/* Lenguaje de diseño aprobado por Wilmer (LENGUAJE.md), sacado de la maqueta N con extraer_lenguaje.py.\n'
       '   No es la app: es lo que la v7.60 todavía no trae. Solo tokens que ya existen. */\n')
open(os.path.join(AQUI, 'lenguaje.css'), 'w', encoding='utf-8').write(cab + '\n'.join(sal) + '\n')
print(len(sal), 'reglas')
