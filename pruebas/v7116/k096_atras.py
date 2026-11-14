"""k096_atras.py · K096 (spec 6bx.1): atrás vuelve a donde estabas, también después de «adelante». No es una prueba nueva: corre
`pruebas/v8/atras.cjs` (copiada SIN CAMBIOS de la rama claude/project-thread-lni42k, commit 87800fae; 116-Q35) y lee su JSON.

Regla 12: lo escribió un agente que no escribió el spec ni el código. Lo esperado sale de 6bx.1 «La prueba que falla con la v7.115»:
  · se lee el JSON, NO el código de salida (atras.cjs sale con 0 cuando todas las fallas ya estaban en la v7.115: caen en `fallasDeAntes`);
  · la v7.116 pasa cuando `fallasNuevas`, `fallasDeAntes`, `soloV7`, `soloV8` y `movidos` están vacías;
  · dos vueltas: la de siempre (390 px, de día) y `ANCHOS=320 TEMAS=dark`.
V7 = la v7.115 congelada (app/ del commit a6787f8f, sacada con git archive; V115=carpeta para usar otra). V8 = la app que se prueba (APPDIR o el
primer argumento; sin nada, ../../app). Con la v7.115 en los dos lados salen 30 fallas en `fallasDeAntes` (medido el 14 nov): así se ve fallar.

node con Playwright: NODE_PATH (por defecto /opt/node-tools/node_modules). atras.cjs lanza el Chromium de Playwright por su cuenta (un navegador).
Tarda unos 25 minutos la primera vuelta. VUELTAS=390 o VUELTAS=320 corre una sola. Cada vuelta imprime un JSON; al final, assert.
Reloj fijo (el de atras.cjs: 11 nov 2026, 10:00 en Costa Rica). Solo Chromium; no comprobado en iPhone.
"""
import atexit, json, os, shutil, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
PRUEBAS = os.path.abspath(os.path.join(AQUI, '..'))
RAIZ = os.path.abspath(os.path.join(PRUEBAS, '..'))
_arg = sys.argv[1] if len(sys.argv) > 1 and os.path.exists(sys.argv[1]) else None
APPDIR = os.path.abspath(os.environ.get('APPDIR') or _arg or os.path.join(RAIZ, 'app'))
V8 = APPDIR if APPDIR.endswith('.html') else os.path.join(APPDIR, 'index.html')
V115_REV = 'a6787f8f'
ATRAS = os.path.join(PRUEBAS, 'v8', 'atras.cjs')
VUELTAS = {'390': {'ANCHOS': '390', 'TEMAS': 'light'}, '320': {'ANCHOS': '320', 'TEMAS': 'dark'}}
PEDIDAS = [x for x in os.environ.get('VUELTAS', '390,320').split(',') if x]


def v115():
    p = os.environ.get('V115')
    if p:
        p = os.path.abspath(p)
        return p if p.endswith('.html') else os.path.join(p, 'index.html')
    tmp = tempfile.mkdtemp(prefix='k096-v115-')
    atexit.register(shutil.rmtree, tmp, True)
    a = subprocess.run(['git', '-C', RAIZ, 'archive', V115_REV, 'app/'], capture_output=True, check=True).stdout
    subprocess.run(['tar', '-x', '-C', tmp], input=a, check=True)
    return os.path.join(tmp, 'app', 'index.html')


def main():
    assert os.path.exists(ATRAS), 'falta pruebas/v8/atras.cjs'
    V7 = v115()
    env0 = dict(os.environ)
    env0.setdefault('NODE_PATH', '/opt/node-tools/node_modules')
    env0.pop('SOLO', None) if os.environ.get('K096_SOLO') is None else env0.update(SOLO=os.environ['K096_SOLO'])
    fallan = []
    for v in PEDIDAS:
        sal = tempfile.mktemp(prefix='k096-', suffix='.json')
        env = dict(env0, V7=V7, V8=V8, SALIDA=sal, ESTADOS='base,pro,cuotas', **VUELTAS[v])
        r = subprocess.run(['node', ATRAS], cwd=PRUEBAS, env=env, capture_output=True, text=True)
        R = {'caso': 'atras_' + v, 'app': V8, 'v7': V7, 'info_codigo_de_salida': r.returncode,
             'info_resumen': (r.stdout.strip().splitlines() or [''])[0][:300]}
        try:
            inf = json.load(open(sal, encoding='utf-8'))
            os.unlink(sal)
        except Exception as ex:
            R['excepcion'] = 'atras.cjs no dejó su JSON: ' + str(ex)[:200] + ' · ' + r.stderr.strip()[-400:]
            inf = None
        if inf is not None:
            R['info_rutas'] = inf.get('rutas')
            R['ok_hay_rutas'] = (inf.get('rutas') or 0) > 0
            for k in ('fallasNuevas', 'fallasDeAntes', 'soloV7', 'soloV8', 'movidos'):
                L = inf.get(k)
                R['ok_' + k + '_vacia'] = isinstance(L, list) and not L
                R['info_' + k] = (len(L) if isinstance(L, list) else L)
                if L:
                    R['info_' + k + '_primeras'] = [(x['ruta'] + ': ' + ' · '.join(x['fallas']))[:260] if isinstance(x, dict) else str(x)[:260] for x in L[:40]]
        malos = [k for k, x in R.items() if k.startswith('ok_') and not x] + (['excepcion'] if 'excepcion' in R else [])
        R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos)
        print(json.dumps(R, ensure_ascii=False, indent=1))
        sys.stdout.flush()
        if malos:
            fallan.append(R['caso'])
    print(json.dumps({'resumen': 'k096_atras', 'fallan': fallan}, ensure_ascii=False))
    assert not fallan, 'k096_atras falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    main()
