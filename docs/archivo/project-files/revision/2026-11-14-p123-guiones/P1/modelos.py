# P1 · los dos modelos (m6bh3 del árbol y m6bh3v de App) sobre los casos de casos.py, sin navegador.
import sys, os, json, importlib.util
from decimal import Decimal as D
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from casos import CASOS
P = os.path.dirname(AQUI)
def cargar(nombre, ruta):
    s = importlib.util.spec_from_file_location(nombre, ruta); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
MODELOS = {'m6bh3': cargar('m6bh3', P + '/tree/pruebas/rev761/ronda5/modelo.py'), 'm6bh3v': cargar('m6bh3v', P + '/app-p123/modelo-m6bh3v.py')}
YM = '2026-10'
def gone_de(c):
    ids = {d['id'] for d in c['debts']}; por = {}
    for p in c['payments']:
        if not p['extra'] and p['date'].startswith(YM) and p['debt'] not in ids: por[p['debt']] = por.get(p['debt'], D(0)) + D(str(p['total']))
    return sum((v.quantize(D(1)) for v in por.values()), D(0))
def correr(M, c):
    ds = [dict(d) for d in c['debts']]; ps = c['payments']; g = gone_de(c); pago = c['budget']; met = c['method']
    a1 = M.anotado(ds, ps, YM); o1 = M.saldos_inicio(ds, ps, YM); B = M.base_f1(ds, ps, YM)
    try: filas = M.partes_mes(B, pago, met, g, int1=a1, orden1=o1, filas=True)
    except TypeError: filas = M.partes_mes(B, pago, met, g, int1=a1, orden1=o1)      # m6bh3 no tiene «filas»: sus filas son las de siempre
    f5 = M.partes_mes(B, pago, met, g, int1=a1, orden1=o1)
    fin = M.fin_mes1_b(ds, ps, YM, pago, met, g)
    N = M.terminas_b(ds, ps, YM, pago, met, g)
    nm = M.nombres_b(ds, ps, YM, pago, met, g)
    mn = sum(int(M.minimo_visible(d, d['balance'], a)) for d, a in zip(B, a1))
    return dict(g=int(g), sum_minimos=mn, borde=bool(mn <= pago < mn + g), filas=[int(x) for x in filas] if filas else None, partes_f5a=[int(x) for x in f5] if f5 else None,
                fin_mes1=[str(x) for x in fin] if fin else None, N=N, meses_calendario=(None if N is None else max(0, N - 1)), lo_de_mas_va_a=[ds[i]['name'] for i in nm])
if __name__ == '__main__':
    sel = sys.argv[1:] or list(CASOS)
    out = {k: {n: correr(M, CASOS[k]) for n, M in MODELOS.items()} for k in sel}
    print(json.dumps(out, ensure_ascii=False, indent=1))
