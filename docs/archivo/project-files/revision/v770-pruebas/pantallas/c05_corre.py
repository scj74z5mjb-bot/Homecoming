# Ronda corta del revisor sobre el arreglo de pantallas del PRO (proto/v770, 0a2f2ed → b8f651e). Solo lee la app.
# (3) t70-c05 de App contra 0a2f2ed (tiene que fallar) y b8f651e (tiene que pasar), con las dos letras.
# (4) los 6 mutantes C1 del revisor (texto de hacer_mutantes70.py, no la copia de App) sobre b8f651e, cada uno con la prueba de App que lo
#     tiene que agarrar (SOLO=…, N=40); también la línea base sin mutante, que tiene que pasar.
# Uso: VIEJA=…/0a2f2ed/app NUEVA=…/b8f651e/app PRUEBAS=…/b8f651e/pruebas CHROME=… python3 -I c05_corre.py SALIDA.json
import os, sys, json, shutil, subprocess, tempfile, time
AQ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQ)
from hacer_mutantes70 import M
VIEJA, NUEVA, PRU, OUT = os.environ['VIEJA'], os.environ['NUEVA'], os.environ['PRUEBAS'], sys.argv[1]
ANGOSTA = os.path.join(PRU, 'letra-angosta.conf')
CASO = {'M17': ('t70-r07', 'ejemplo_20_15h'), 'M18b': ('t70-r07', 'hasta_614600'), 'M52': ('t70-r09', 'sin_filas_llena'),
        'M28c': ('t70-r10', 'yr_impar'), 'M41': ('t70-r10b', '_hoja'), 'M42': ('t70-r10b', '_hoja')}
res = {}

def correr(app, solo, letra=None, n='40', t=1800):
    env = dict(os.environ, APP=app, SOLO=solo, N=n)
    env.pop('FONTCONFIG_FILE', None)
    if letra: env['FONTCONFIG_FILE'] = letra
    t0 = time.time(); p = subprocess.run([sys.executable, 'v770test.py'], env=env, cwd=PRU, capture_output=True, text=True, timeout=t)
    out = p.stdout; casos = []
    dec = json.JSONDecoder(); i = 0
    while True:
        j = out.find('{', i)
        if j < 0: break
        try: o, k = dec.raw_decode(out, j); casos.append(o); i = k
        except Exception: i = j + 1
    return {'rc': p.returncode, 's': round(time.time() - t0, 1), 'casos': casos, 'err': p.stderr[-600:]}

def oks(c):  # las claves ok_* que dan False
    return sorted(k for k, v in c.items() if k.startswith('ok') and v is False)

def guardar(): json.dump(res, open(OUT, 'w'), ensure_ascii=False, indent=1)

# (3) t70-c05
for etq, app in (('0a2f2ed', VIEJA), ('b8f651e', NUEVA)):
    for letra in (None, ANGOSTA):
        r = correr(app, 't70-c05', letra)
        c = [x for x in r['casos'] if x.get('caso') == 't70-c05']
        res[f'c05_{etq}_{"angosta" if letra else "contenedor"}'] = {'rc': r['rc'], 's': r['s'], 'falsas': oks(c[0]) if c else None,
                                                                   'resumen': [x for x in r['casos'] if 'resumen' in x], 'err': r['err'] if r['rc'] else ''}
        guardar()
# (4) línea base y mutantes
base = correr(NUEVA, 't70-r07,t70-r09,t70-r10,t70-r10b')
res['base_b8f651e'] = {'rc': base['rc'], 's': base['s'], 'falsas': {x['caso']: oks(x) for x in base['casos'] if 'caso' in x},
                       'resumen': [x for x in base['casos'] if 'resumen' in x]}
guardar()
tmp = tempfile.mkdtemp()
for mid, prueba, mia, desc, subs in M:
    if mid not in CASO: continue
    d = os.path.join(tmp, mid); shutil.copytree(NUEVA, d)
    h = os.path.join(d, 'index.html'); s = open(h, encoding='utf-8').read()
    for a, b in subs:
        assert s.count(a) == 1, (mid, a); s = s.replace(a, b)
    open(h, 'w', encoding='utf-8').write(s)
    t, clave = CASO[mid]; r = correr(d, t)
    c = [x for x in r['casos'] if x.get('caso') == t]; f = oks(c[0]) if c else None
    res[mid] = {'desc': desc, 'prueba': t, 'rc': r['rc'], 's': r['s'], 'falsas': f, 'agarra_su_caso': bool(f) and any(clave in k for k in f)}
    guardar(); shutil.rmtree(d)
shutil.rmtree(tmp)
print(json.dumps(res, ensure_ascii=False)[:4000])
