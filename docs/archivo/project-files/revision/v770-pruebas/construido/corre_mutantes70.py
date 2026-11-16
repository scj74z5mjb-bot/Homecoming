# Corre cada mutante de hacer_mutantes70.py contra: (1) mi r70_cuenta.py (600 estados, semilla 7070), (2) mi r70_fijos.py, (3) la prueba de App
# que le toca (SOLO=…, N=40) y, si esa no lo agarra, todas las de App (v770test.py entero). Guarda el resultado de cada uno al terminarlo.
# Uso: MUT=carpeta-de-mutantes PRUEBAS=carpeta-pruebas-de-App CHROME=… python3 -I corre_mutantes70.py SALIDA.json [ID,...]
import os, sys, json, subprocess, time
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
from hacer_mutantes70 import M
MUT, PRU, OUT = os.environ['MUT'], os.environ['PRUEBAS'], sys.argv[1]
ids = set(sys.argv[2].split(',')) if len(sys.argv) > 2 else None
res = json.load(open(OUT)) if os.path.exists(OUT) else {}

def correr(cmd, env, cwd, t=900):
    t0 = time.time()
    p = subprocess.run(cmd, env=dict(os.environ, **env), cwd=cwd, capture_output=True, text=True, timeout=t)
    return p.returncode, p.stdout, p.stderr, round(time.time() - t0, 1)

for mid, prueba, mia, desc, subs in M:
    if ids and mid not in ids: continue
    if mid in res and not ids: continue
    d = os.path.join(MUT, mid); html = os.path.join(d, 'index.html'); r = {'desc': desc, 'prueba_app': prueba}
    if mia:
        rc, out, err, s = correr([sys.executable, '-I', os.path.join(AQ, 'r70_cuenta.py'), '600', '7070'], {'APP_HTML': html}, AQ)
        try:
            j = json.loads(out); r['mia_azar'] = {'estados_con_dif': j['n_con_diferencias'], 'consola': len(j['errores_consola']), 'c6': len(j['c6_movio']) + len(j['c6_modelo_dif']),
                                                  'ej': (j['con_diferencias'][0]['dif'][:2] if j['con_diferencias'] else None), 's': s}
        except Exception as e: r['mia_azar'] = {'error': (err or str(e))[-400:]}
        rc, out, err, s = correr([sys.executable, '-I', os.path.join(AQ, 'r70_fijos.py')], {'APP_HTML': html}, AQ)
        try:
            j = json.loads(out); r['mia_fijos'] = {'fallan': j['fallan'], 'casos': [x['caso'] for x in j['detalle']][:4], 's': s}
        except Exception as e: r['mia_fijos'] = {'error': (err or str(e))[-400:]}
    rc, out, err, s = correr([sys.executable, 'v770test.py'], {'APP': d, 'SOLO': prueba, 'N': '40'}, PRU)
    r['app_suya'] = {'falla': rc != 0 or '"fallan": []' not in out, 'rc': rc, 's': s, 'cola': out.strip().splitlines()[-1][:300] if out.strip() else err[-300:]}
    if not r['app_suya']['falla']:
        rc, out, err, s = correr([sys.executable, 'v770test.py'], {'APP': d, 'N': '40'}, PRU, 1800)
        r['app_todas'] = {'falla': rc != 0 or '"fallan": []' not in out, 'rc': rc, 's': s, 'cola': out.strip().splitlines()[-1][:300] if out.strip() else err[-300:]}
    res[mid] = r
    json.dump(res, open(OUT, 'w'), ensure_ascii=False, indent=1)
    print(mid, json.dumps({k: (v.get('estados_con_dif', v.get('fallan', v.get('falla'))) if isinstance(v, dict) else v) for k, v in r.items() if k != 'desc'}, ensure_ascii=False), flush=True)
