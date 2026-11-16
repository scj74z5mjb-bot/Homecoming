"""Lista completa: el resultado final de cada una de las 106 corridas de F.json, con las repeticiones que la reemplazan."""
import json, os, sys
K = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def lee(f):
    d = {}
    p = os.path.join(K, f + '.jsonl')
    if os.path.exists(p):
        for l in open(p):
            r = json.loads(l); d.setdefault(r['id'], r)
    return d
F, P, P2, G, R, Z3 = (lee(x) for x in ('F', 'P', 'P2', 'G', 'R3', 'Z3'))
reemplazo = {'F_tuitest': ('R3', 'R_tuitest', 'MOTOR=chromium (no hay WebKit)'), 'F_paso3test': ('R3', 'R_paso3test', 'MOTOR=chromium (no hay WebKit)'),
             'F_v758test': ('R3', 'R_v758test', 'MOTOR=chromium (no hay WebKit)'), 'F_flechatest': ('R3', 'R_flechatest_cr', 'copia solo Chromium (no hay WebKit)'),
             'F_v7821_k003': ('Z3', 'Z3_C_k003_base', 'con BASE_DIR = v7.82 congelada'), 'F_v7821_k002': ('Z3', 'Z3_C_k002_base', 'con BASE_DIR = v7.82 congelada'),
             'F_v7106test': ('G', 'G_v7106test', 'con origin/proto/v7105 en mi copia'), 'F_v7109test': ('G', 'G_v7109test', 'con origin/proto/v7108 en mi copia'),
             'F_v7113_igual7112': ('P', 'F_v7113_igual7112', 'adelantada')}
fuentes = {'P': P, 'P2': P2, 'G': G, 'R3': R, 'Z3': Z3}
jobs = [j['id'] for j in json.load(open(os.path.join(K, 'F.json')))]
filas = []
for i in jobs:
    src, rid, nota = reemplazo.get(i, (None, None, ''))
    if src is None and F.get(i, {}).get('rc') == -15:
        src, rid, nota = 'P2', 'P2_' + i[2:], 'repetida (la de F se frenó: corría en P)'
    r = fuentes[src].get(rid) if src else F.get(i)
    filas.append({'id': i, 'de': rid or i, 'rc': None if r is None else r['rc'], 'seg': None if r is None else r['seg'], 'nota': nota})
pasan = [f for f in filas if f['rc'] == 0]; rojas = [f for f in filas if f['rc'] not in (0, None)]; faltan = [f for f in filas if f['rc'] is None]
json.dump(filas, open(os.path.join(K, 'lista_final.json'), 'w'), ensure_ascii=False, indent=1)
print(f'{len(pasan)} de {len(filas)} pasan; rojas {len(rojas)}: {[f["id"] for f in rojas]}; sin resultado {len(faltan)}: {[f["id"] for f in faltan]}')
for f in filas:
    if f['nota']: print(' ', f['id'], '←', f['de'], f['rc'], f['nota'])
