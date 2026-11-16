"""cruce_ref.py · Vuelta B1 (12 nov) · ref_6bs.py de Fable (269858b8) contra mi ref_n3.spec (texto de 6bs.0 en 195bcb70) en los 8,496 estados del barrido:
N, «termina en» (meses desde hoy), los meses que avisa el archivo y el monto de cada uno. Dos lecturas independientes del mismo texto.
python3 cruce_ref.py <barrido.jsonl> <carpeta de ref_6bs.py>"""
import calendar, json, sys
sys.path.insert(0, sys.argv[2])
import ref_6bs as M
import ref_n3 as R
n = dif = 0; ej = []
for l in open(sys.argv[1]):
    x = json.loads(l)
    if 'B' not in x:
        continue
    y, m, d = map(int, x['hoy'].split('-'))
    past = min(x['due'], calendar.monthrange(y, m)[1]) < d
    S = R.spec(x['c'], x['B'], x['p0'], x['p1'], x['all0'], x['bA'], past)
    F = M.Compra(x['c'], x['B'], x['p0'], x['p1'], fila_pagada=x['all0'])
    fa = {k: v for k, v, _ap in F.archivo(past)}
    mio = (S['N'], S['fin'], S['avisos'], S['montos'])
    suyo = (F.N, F.fin, sorted(fa), fa)
    n += 1
    if mio != suyo:
        dif += 1
        if len(ej) < 5:
            ej.append((x['id'], mio, suyo))
print(json.dumps({'estados': n, 'distintos': dif, 'ejemplos': ej}, ensure_ascii=False, default=str))
