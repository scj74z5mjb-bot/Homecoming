#!/usr/bin/env python3
# Puente entre k123-otro.cjs y dos modelos escritos aparte, desde el spec: la referencia de Revisión (ref_q54.py) y el modelo de la
# fecha de fin (mesesref.py, que usa fechaquieta_ref.py). Lee un JSON por la entrada y escribe un JSON por la salida.
# Casi todo lo calcula la referencia; este puente llama a los modelos y pasa los montos a número. Lo único propio está en «mes1»:
# suma lo pagado este mes por deuda (con Fraction, de los pagos regulares que da R.pagos_regulares_del_mes) y decide «pagada»: la
# referencia dice que la fila queda pagada (R.fila_pagada) y la deuda tiene al menos un pago regular este mes. Esa regla la escribí yo.
#   {"pedidos": [{"tipo": "pago",   "hoy": "2026-11-20", "moneda": "₡", "deuda": {...}},
#                {"tipo": "filas",  "hoy": "...", "deudas": [...], "pagos": [...], "ids_al_abrir": [...]},
#                {"tipo": "acepta", "hoy": "...", "pago": {...}, "start_at": "..."|null, "pagos": [...]},
#                {"tipo": "mes1",   "hoy": "...", "deudas": [...], "pagos": [...], "presupuesto": 91000, "camino": "bola"|"avalancha"},
#                {"tipo": "meses",  "hoy": "...", "deudas": [...], "pagos": [...], "presupuesto": 91000, "metodo": "snowball"|"avalanche"}]}
# Dónde están los modelos (carpetas), por variable de entorno; la prueba las pasa:
#   K123_REF    la carpeta de ref_q54.py   (en el repo, pruebas/k6/q54/)
#   K123_MESES  la carpeta de mesesref.py  (en el repo, pruebas/)
# Correr con python3 -I -B: -I no mira la carpeta de trabajo ni las variables PYTHON*, -B no deja __pycache__.
import json, os, sys
from fractions import Fraction
AQUI = os.path.dirname(os.path.abspath(__file__))
REF = os.path.abspath(os.environ.get('K123_REF') or os.path.join(AQUI, '..'))
MESES = os.path.abspath(os.environ.get('K123_MESES') or os.path.join(AQUI, '..', '..', '..'))
sys.dont_write_bytecode = True
sys.path.insert(0, REF)
import ref_q54 as R  # noqa: E402


def deuda_ref(d):
    o = {'id': d['id'], 'type': d['type'], 'balance': d['balance'], 'apr': d.get('apr', 0) or 0,
         'min': d['min'], 'ins': d.get('ins', 0) or 0, 'due': d['due']}
    if d.get('onb'):
        o['faltan_de_anotar'] = True
    return o


def num(x):
    return float(x)


def main():
    q = json.load(sys.stdin)
    out = []
    meses = None
    for p in q['pedidos']:
        try:
            if p['tipo'] == 'pago':
                r = R.calcular_pago_antes(deuda_ref(p['deuda']), p['hoy'], p.get('moneda', '₡'))
                g = r['pago']
                out.append({'ok': True, 'pago': {'debt': g['deuda'], 'date': g['fecha'], 'total': num(g['total']),
                            'interest': num(g['interest']), 'ins': num(g['ins']), 'antes': g['antes']},
                            'S0': float(r['S0']), 'saldo_queda': num(r['saldo_queda']), 'saldo_inicio_mes': num(r['saldo_inicio_mes'])})
            elif p['tipo'] == 'filas':
                f = R.filas_de_la_hoja([deuda_ref(d) for d in p['deudas']], p['hoy'], p.get('pagos', []), p.get('ids_al_abrir', []))
                out.append({'ok': True, 'filas': f})
            elif p['tipo'] == 'acepta':
                ok, motivo = R.acepta_pago_antes(p['pago'], p['hoy'], p.get('start_at'), p.get('pagos', []))
                out.append({'ok': True, 'acepta': ok, 'motivo': motivo})
            elif p['tipo'] == 'mes1':
                # punto 4: el saldo de inicio del mes (B + el capital de los pagos regulares de este mes) y lo que pide cada fila del mes
                hoy = p['hoy']; an, me = int(hoy[:4]), int(hoy[5:7])
                ds = [deuda_ref(d) for d in p['deudas']]
                pagos = p.get('pagos', [])
                regs = {d['id']: R.pagos_regulares_del_mes(d['id'], pagos, an, me) for d in ds}
                todos = [x for d in ds for x in regs[d['id']]]
                filas = R.parte_mes1(ds, todos, p['presupuesto'], p.get('camino', 'bola'))
                res = []
                for d, f in zip(ds, filas):
                    rg = regs[d['id']]
                    pagado = sum((Fraction(str(x['total'])) for x in rg), Fraction(0))
                    inicio = R.saldo_inicio_mes(d['balance'], rg)
                    o = {'id': d['id'], 'inicio': num(inicio), 'inicio_mes1': num(f['inicio']), 'c': num(f['c']),
                         'recibe_extra': f['recibe_extra'], 'pagado': num(pagado), 'parte_mostrada': None, 'faltan': None, 'pagada': None}
                    if f['parte_mostrada'] is not None:
                        fa = R.faltan_fila(f['parte_mostrada'], pagado, f['c'])
                        o.update({'parte_mostrada': num(f['parte_mostrada']), 'faltan': num(fa), 'pagada': R.fila_pagada(fa) and len(rg) > 0})
                    res.append(o)
                out.append({'ok': True, 'filas': res})
            elif p['tipo'] == 'meses':
                if meses is None:
                    sys.path.insert(0, MESES)
                    import mesesref as meses  # noqa: E402
                n = meses.meses(p['deudas'], p['presupuesto'], p.get('metodo', 'snowball'), p['hoy'], p.get('pagos', []))
                out.append({'ok': True, 'meses': int(n)})
            else:
                out.append({'ok': False, 'error': 'tipo desconocido'})
        except Exception as e:  # la prueba lo muestra como falla de la referencia
            out.append({'ok': False, 'error': repr(e)})
    json.dump({'r': out}, sys.stdout, ensure_ascii=False)


main()
