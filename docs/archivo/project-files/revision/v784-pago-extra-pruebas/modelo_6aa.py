"""Modelo de referencia de 6aa (v7.84): el pago extra que se pasa de la deuda.

Escrito solo desde el texto del spec (6aa.1 a 6aa.3 y 6y.2), antes de leer el código de extraRest,
extraParts, extraWarn ni extraConfirm. Python puro, dinero con Decimal.

Lo que el spec deja como entrada (no lo modelo aquí):
- el orden `wiOrder()` (17c y 8d.2: ya existía y se revisó en las rondas 5 a 7) y
- qué deudas son `liveName` (8e.7).
La prueba los lee de la app y se los pasa al modelo.

Supuestos que el spec no dice (marcados con SUPUESTO):
- S1: «hasta ahí, todo como hoy»: si no se pasa (monto ≤ saldo + ₡0,50), una sola parte como la v7.83.1.
  Aquí solo digo que es una parte a la elegida; el monto exacto lo compara la prueba con la v7.83.1.
- S2: «las demás» de la parte 3 son las mismas que ofrece el campo (las que tienen saldo, liveName),
  sin la elegida ni la del campo.
- S3: si después de pagar todo queda algo (0 < resto ≤ ₡0,50, porque más de eso no se anota), el spec no dice
  a dónde va. El modelo lo devuelve aparte (`sobra`) para ver qué hace la app.
"""
from decimal import Decimal, ROUND_HALF_UP

TOL = Decimal('0.50')       # 6aa.1 punto 1: «la misma tolerancia de hoy»
CERO = Decimal('1')         # 6y.2: DEUDA_EN_CERO (₡1 o $1)


def d(x):
    return x if isinstance(x, Decimal) else Decimal(str(x))


def c2(x):
    return d(x).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)


def reparto(saldos, vivas, orden, elegida, monto, campo=None):
    """saldos: {id: saldo}; vivas: {id: liveName}; orden: ids en el orden de wiOrder(); campo: la del campo (None = la sugerida).
    Devuelve un dict con tipo ('una', 'no' o 'reparte'), aviso, sugerida, opciones, partes [(id, monto)], sobra y saldos nuevos con cero."""
    S = {k: c2(v) for k, v in saldos.items()}
    A = c2(monto)
    b = S[elegida]
    if not (A > b + TOL):
        return {'tipo': 'una', 'partes': [(elegida, A)]}                      # S1
    opciones = [i for i in orden if i != elegida and vivas.get(i)]          # 6aa.1 punto 3
    total = b + sum(S[i] for i in opciones)
    if not opciones or A > total + TOL:                                       # 6aa.1 punto 5
        vivas_n = 1 + len(opciones)
        return {'tipo': 'no', 'aviso': 'extra_over_one' if vivas_n == 1 else 'extra_over_all', 'opciones': opciones,
                'total': total}
    sug = opciones[0]
    f = campo if campo is not None else sug
    partes = [(elegida, b)]                                                   # 6aa.2 parte 1
    resto = A - b
    x = min(resto, S[f])
    if x > 0:
        partes.append((f, x)); resto -= x                                     # parte 2
    for i in opciones:                                                        # «si todavía sobra», S2
        if resto <= 0:
            break
        if i == f:
            continue
        x = min(resto, S[i])
        if x > 0:
            partes.append((i, x)); resto -= x
    nuevos, ceros = dict(S), {}
    for i, x in partes:
        nb = c2(S[i] - x)
        if Decimal('0') < nb < CERO:                                         # 6y.2
            ceros[i] = nb; nb = Decimal('0')
        nuevos[i] = nb
    return {'tipo': 'reparte', 'sugerida': sug, 'opciones': opciones, 'partes': partes, 'sobra': resto,  # S3
            'nuevos': nuevos, 'ceros': ceros, 'n': len(partes), 'suma': sum(x for _, x in partes)}


if __name__ == '__main__':
    # Los casos de 6aa.4, con tres deudas y un orden inventado (A, B, C):
    S = {'a': 50000, 'b': 30000, 'c': 20000}; V = {k: True for k in S}; O = ['a', 'b', 'c']
    for nombre, (el, m, campo) in {'justo': ('a', 50000, None), 'más 1,400': ('a', 51400, None), 'más que la sugerida': ('a', 85000, None),
                                    'otra en el campo': ('a', 51400, 'c'), 'más que todo': ('a', 100001, None), 'tolerancia': ('a', 100000.50, None)}.items():
        print(nombre, reparto(S, V, O, el, m, campo))
    print('una sola', reparto({'a': 50000}, {'a': True}, ['a'], 'a', 51400))
