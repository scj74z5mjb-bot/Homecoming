"""a_tu_ahorro · v7.114 · spec 6bn.5 (C15, Revisión G1): «A tu ahorro» con lo básico y el ahorro con céntimos.

C15: ahorro = round(min(max(0, 3 × lo básico − ahorro de hoy), round(A × 1/2))). Con céntimos, 3 × lo básico − ahorro puede caer justo en ,5 y en JS
(binario) 159,318.5 se guarda como 159,318.49999999997: Math.round da 159,318 y la cuenta exacta da 159,319. 6bn.1 ya lo arregló en «A {name}»; 6bn.5 lo arregla aquí
(`cents()` en la resta, dentro de `aguiParts`).

Casos (se lee la hoja «Lo que te llega al mes» en pantalla, no la función):
  colones          · lo básico ₡95,624.45, ahorro ₡127,554.85, aguinaldo ₡400,000, tarjeta de ₡900,000 → «A tu ahorro ₡159,319», «A Tarjeta ₡168,477», «Para vos ₡72,204»
  dolares          · lo básico $1,527.80, ahorro $2,069.90, aguinaldo $6,000, tarjeta de $9,000 → «A tu ahorro $2,514», «A Tarjeta $2,440», «Para vos $1,046»
  control_colones  · ahorro ₡127,554.84 (sin empate): lo mismo que antes del arreglo, ₡159,319 / ₡168,477 / ₡72,204 (tiene que pasar con la v7.113 y la v7.114)
  en               · el caso de colones con el idioma en inglés («To your savings», «To Card», «For you»)
Lo esperado sale de una cuenta APARTE con fractions.Fraction desde C15 (no del JS de la app); además se comparan con los números de la Revisión (G1).
Falla con la app de 48424533 (sin el arreglo) y pasa con la v7.114. Usa assert; imprime un JSON por caso; SOLO=caso corre uno. App: primer argumento o APP=.
"""
import asyncio, math, os, sys
from fractions import Fraction as F

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, '..', 'v766'))
from _v766 import estado, deuda, poner, reloj_de, fecha  # noqa: E402,F401
from _v764 import async_playwright, CHROME, hacer_nueva, correr_casos  # noqa: E402,F401
import aguinaldo as AG  # noqa: E402  (LEE_HOJA y abrir_hoja)

RELOJ = reloj_de(fecha('2026-12-05'))


def rnd(x):
    """El medio sube, con fracciones exactas."""
    return math.floor(F(x) + F(1, 2))


def c15(agu, ess, fund, saldo):
    """C15: (a tu ahorro, a la deuda, para vos). Todo en Fraction desde los textos escritos."""
    A = rnd(F(agu))
    ah = rnd(min(max(F(0), 3 * F(ess) - F(fund)), F(rnd(F(A) * F(1, 2)))))
    resto = A - ah
    de = min(rnd(F(saldo)), rnd(F(resto) * F(7, 10)))
    return ah, de, resto - de


# (nombre, moneda, lo básico, ahorro, aguinaldo, saldo, idioma, lo que dice la Revisión (G1) como control cruzado)
CASOS_G1 = [
    ('colones', '₡', '95624.45', '127554.85', '400000', '900000', 'es', (159319, 168477, 72204)),
    ('dolares', '$', '1527.80', '2069.90', '6000', '9000', 'es', (2514, 2440, 1046)),
    ('control_colones', '₡', '95624.45', '127554.84', '400000', '900000', 'es', (159319, 168477, 72204)),
    ('en', '₡', '95624.45', '127554.85', '400000', '900000', 'en', (159319, 168477, 72204)),
]
ROT = {'es': ('A tu ahorro', 'A Tarjeta', 'Para vos'), 'en': ('To your savings', 'To Tarjeta', 'For you')}


def hacer(nm, cur, ess, fund, agu, saldo, L, rev):
    async def caso(nueva):
        R = {}
        esp = c15(agu, ess, fund, saldo)
        R['info_esperado_fraction'] = list(esp)
        R['ok_la_cuenta_propia_coincide_con_la_revision'] = esp == rev
        ctx, pg, errs = await nueva(390, 844, reloj=RELOJ)
        est = estado([deuda('t', 'Tarjeta', 'card', float(saldo), 30000 if cur == '₡' else 60, 10, apr=36)], essentials=float(ess), budget=200000 if cur == '₡' else 400,
                     fund={'balance': float(fund), 'monthly': 0}, aguinaldo=float(agu), aguiYear=2026, salary=900000 if cur == '₡' else 1800,
                     lang=L, theme='light', cur=cur, name='Ana', hours=173, tips=AG_TIPS, toured=True, method='snowball', payday=30)
        await poner(pg, est, espera=300)
        await AG.abrir_hoja(pg, L)
        lee = await pg.evaluate(AG.LEE_HOJA)
        vistas = [(x['l'], x['v']) for x in lee['sug']] if lee else None
        R['info_visto'] = vistas
        r = ROT[L]
        esperadas = [(r[0], cur + f'{esp[0]:,}'), (r[1], cur + f'{esp[1]:,}'), (r[2], cur + f'{esp[2]:,}')]
        R['info_esperado_en_pantalla'] = esperadas
        R['ok_la_hoja_dice_lo_de_C15'] = vistas == esperadas
        R['ok_suman_el_aguinaldo'] = bool(vistas) and sum(int(''.join(c for c in v if c.isdigit())) for _, v in vistas) == int(float(agu))
        R['errores'] = errs; await ctx.close()
        return R
    return caso


AG_TIPS = {'today': True, 'debts': True, 'money': True, 'savings': True, 'progress': True}
CASOS = [(c[0], hacer(*c)) for c in CASOS_G1]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'a_tu_ahorro v7.114'))
