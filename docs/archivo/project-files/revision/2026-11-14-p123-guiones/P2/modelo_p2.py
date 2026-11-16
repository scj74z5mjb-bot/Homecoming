# Corre el modelo del revisor (ronda5/modelo.py) y una copia con el «lado equivocado» (el piso de 8d.1 sin el interés anotado, como bud1 de la app)
# sobre estados.json. Uso: python3 -I modelo_p2.py <ruta de modelo.py> estados.json
import sys, json, importlib.util, copy
from decimal import Decimal as D
def cargar(ruta, nombre, equivocado=False):
    src = open(ruta, encoding='utf8').read()
    m = type(sys)(nombre); m.__file__ = ruta; exec(compile(src, ruta, 'exec'), m.__dict__)
    if equivocado:
        # «lado equivocado» = lo que hace la app hoy en f5Base: el pago del mes 1 es bud1 (el piso de 8d.1 con dueMin sin el interés anotado) y se reparte
        # con el interés anotado (monthSplit(B, bud1, int1)); si sale corto, la parte de cada deuda cuenta 0 y todo lo pagado este mes es «de más» (F5 A).
        def base_f5a(ds, pagos, ym, pago, metodo, gone=D(0)):
            B = m.base_f1(ds, pagos, ym); a1 = m.anotado(ds, pagos, ym); pg = D(str(pago)).quantize(D(1), rounding='ROUND_HALF_UP'); gone = D(str(gone))
            if gone > 0: pg = max(min(pg, sum((m.minimo_visible(d, d['balance']) for d in B), D(0))), pg - gone)
            pt = m.partes_mes(B, pg, metodo, D(0), int1=a1, orden1=m.saldos_inicio(ds, pagos, ym))
            if pt is None: pt = [D(0)] * len(B)
            out = []
            for i, (b, d) in enumerate(zip(B, ds)):
                pag = sum((D(str(p['total'])) for p in pagos if p['debt'] == d['id'] and not p.get('extra') and p['date'].startswith(ym)), D(0)).quantize(D(1), rounding='ROUND_HALF_UP')
                sobra = pag - pt[i]
                out.append(dict(b, balance=max(D(str(d['balance'])), b['balance'] - sobra)) if sobra > 0 else b)
            return out
        m.base_f5a = base_f5a
    return m
YM = '2026-10'
def gone(st):
    ids = {d['id'] for d in st['debts']}; por = {}
    for p in st['payments']:
        if not p['extra'] and p['date'].startswith(YM) and p['debt'] not in ids: por[p['debt']] = por.get(p['debt'], D(0)) + D(str(p['total']))
    return sum((v.quantize(D(1), rounding='ROUND_HALF_UP') for v in por.values()), D(0))
def correr(M, st):
    ds = [dict(d) for d in st['debts']]; ps = st['payments']; g = gone(st); b = st['budget']; me = st['method']
    B = M.base_f1(ds, ps, YM); a1 = M.anotado(ds, ps, YM)
    pt = M.partes_mes(B, b, me, g, int1=a1, orden1=M.saldos_inicio(ds, ps, YM))
    E = M.base_f5a(ds, ps, YM, b, me, g)
    nm = M.nombres_b(ds, ps, YM, b, me, g)
    return dict(g=str(g), partes=None if pt is None else [str(x) for x in pt], base_f5a=[str(e['balance']) for e in E], more0=M.more0_b(ds, ps, YM, b, me, g),
                nombres=[ds[i]['name'] for i in nm], terminas=M.terminas_b(ds, ps, YM, b, me, g), interes=str(M.interes_b(ds, ps, YM, b, me, g)))
if __name__ == '__main__':
  ruta = sys.argv[1]; E = json.load(open(sys.argv[2]))
  Mb = cargar(ruta, 'mb'); Me = cargar(ruta, 'me', equivocado=True)
  for e in E:
    print(e['nombre']); print('  modelo     ', json.dumps(correr(Mb, e['st']), ensure_ascii=False)); print('  equivocado ', json.dumps(correr(Me, e['st']), ensure_ascii=False))
