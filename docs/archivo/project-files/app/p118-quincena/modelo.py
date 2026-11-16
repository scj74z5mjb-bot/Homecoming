"""P118 · modelo independiente de la cajita «Esta quincena», escrito desde el spec (6q.3 N6, 6ad.2 nota E, 6an.4, 6an.5) y desde
las reglas propuestas en PROPUESTA.md. No copia código de la app. Sin deudas ni gastos del año (los ejemplos no los tienen).
Uso: python3 modelo.py [repro.json]  → imprime las tablas en Markdown; con repro.json compara la regla de hoy con lo que mostró la app."""
import json, sys

INC, ESS, FUND = 1_000_000, 700_000, 100_000   # salario, lo básico, ahorro al mes; día de pago 30


def quincena(a1, G1, G2=0):
    """N6: a1 del 1 al 15; lo básico mitad y mitad (la primera hacia abajo); el ahorro entero en la segunda. Nota E: cada mitad resta su G."""
    a2 = INC - a1
    e1 = ESS // 2; e2 = ESS - e1
    q1 = a1 - e1
    q2 = a2 - e2 - FUND
    return q1 - G1, q2 - G2


def reglas(a1, dia, G1=0, G2=0):
    q1p, q2p = quincena(a1, G1, G2)
    mes = q1p + q2p                                   # «Lo que te queda» (Hoy, Tu plata): free − G
    h = 1 if dia <= 15 else 2
    hoy = q1p + min(0, q2p) if h == 1 else q2p + min(0, q1p)             # 6an.5 y 6an.4: solo se arrastra lo que falta
    A = hoy if h == 1 else q2p + q1p                                      # A: desde el 16 también pasa lo que sobró de la primera
    free = mes + G1 + G2
    f1 = round(free * a1 / INC); f2 = free - f1                          # B: lo libre del mes se parte como el salario
    b1, b2 = f1 - G1, f2 - G2
    B = b1 + min(0, b2) if h == 1 else b2 + min(0, b1)
    C = hoy                                                               # C: el mismo número; cambia la línea chica
    C_linea = ('la otra quincena lo cubre' if (hoy < 0 and mes >= 0) else ('te falta' if hoy < 0 else 'te queda'))
    return dict(q1p=q1p, q2p=q2p, mes=mes, hoy=hoy, A=A, B=B, C=C, C_linea=C_linea)


def m(v):
    return ('−' if v < 0 else '') + '₡{:,}'.format(abs(v))


def linea(v):
    return f"{m(v)} {'te falta' if v < 0 else 'te queda'}"


SPLITS = [('60/40', 600_000), ('40/60', 400_000), ('50/50', 500_000)]


def tabla(G1=0, splits=SPLITS):
    print('| Quincena | Día | Lo que te queda (arriba) | Cajita hoy | A | B | C |')
    print('|---|---|---|---|---|---|---|')
    for nom, a1 in splits:
        for dia in (10, 20):
            r = reglas(a1, dia, G1=G1)
            print(f"| {nom} | {dia} | {m(r['mes'])} | {linea(r['hoy'])} | {linea(r['A'])} | {linea(r['B'])} | {m(r['C'])} {r['C_linea']} |")


if __name__ == '__main__':
    print('### Sin gastos anotados\n'); tabla()
    print('\n### Con ₡150,000 en «Otros» el 8\n'); tabla(G1=150_000, splits=SPLITS + [('30/70', 300_000)])
    print('\n### 30/70 sin gastos\n'); tabla(splits=[('30/70', 300_000)])
    if len(sys.argv) > 1:
        d = json.load(open(sys.argv[1]))
        mal = []
        for c in d['casos']:
            a1 = {'60/40': 600_000, '40/60': 400_000, '50/50': 500_000, '30/70': 300_000}[c['caso']]
            r = reglas(a1, int(c['dia'][-2:]), G1=c['otros'])
            want_caj, want_hoy = linea(r['hoy']), m(r['mes'])
            if want_caj not in c['cajita'] or want_hoy not in c['hoy']:
                mal.append((c['caso'], c['dia'], c['otros'], want_caj, c['cajita'], want_hoy, c['hoy']))
        print(f"\nComparación con la app real: {len(d['casos'])} casos, {len(mal)} distintos.", mal or '')
        assert not mal
