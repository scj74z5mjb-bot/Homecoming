# Lee lo que dieron los mutantes (los archivos app_kNN.txt y mia_kNN.json de una carpeta): si la prueba de App falló y en qué, y si la mía falló y en qué.
# Uso: python3 evaluar_mutantes.py CARPETA   (la carpeta con lista.json, la que arma hacer_mutantes66.py)
import json, os, sys
M = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)); L = {x['mutante']: x['que'] for x in json.load(open(os.path.join(M, 'lista.json')))}; L['k00'] = 'sin mutante (control)'
out = []
for mid in sorted(L):
    r = {'mutante': mid, 'que': L[mid]}
    a = os.path.join(M, f'app_{mid}.txt')
    if os.path.exists(a) and os.path.getsize(a):
        lines = open(a).read().splitlines(); res = [l for l in lines if l.startswith('{"resumen"')]
        r['app_fallan'] = json.loads(res[-1])['fallan'] if res else 'sin resumen'
        txt = open(a).read(); r['app_que'] = [l.strip()[:160] for l in txt.splitlines() if '"_resultado": "FALLA' in l]
    p = os.path.join(M, f'mia_{mid}.json')
    if os.path.exists(p) and os.path.getsize(p):
        j = json.load(open(p))
        if 'A' in j: mal = j['A']['mal'] + j['B']['mal'] + j['C']['mal']; err = j.get('errores', [])
        else: mal = j['mal']; err = j.get('errores', [])
        r['mia_falla'] = bool(mal or err); r['mia_que'] = [str(m)[:200] for m in mal[:3]] + [str(e)[:120] for e in err[:2]]; r['mia_n_mal'] = len(mal)
    out.append(r)
print(json.dumps(out, ensure_ascii=False, indent=1))
