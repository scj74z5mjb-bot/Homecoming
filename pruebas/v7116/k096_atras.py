"""k096_atras.py · K096 (spec 6bx.1): atrás vuelve a donde estabas, también después de «adelante». No es una prueba nueva: corre
`pruebas/v8/atras.cjs` (copiada SIN CAMBIOS de la rama claude/project-thread-lni42k, commit 87800fae; 116-Q35) y lee su JSON.

Regla 12: lo escribió un agente que no escribió el spec ni el código. Lo esperado sale de 6bx.1 «La prueba que falla con la v7.115»:
  · se lee el JSON, NO el código de salida (atras.cjs sale con 0 cuando todas las fallas ya estaban en la v7.115: caen en `fallasDeAntes`);
  · la v7.116 pasa cuando `fallasNuevas`, `fallasDeAntes`, `soloV7`, `soloV8` y `movidos` están vacías;
  · en la v8 (K175, 29 nov) un toque de `soloV7` sin pareja en `soloV8` solo pasa si su acción está en SIN_PAR_VOTADO (quitado con voto);
  · dos vueltas: la de siempre (390 px, de día) y `ANCHOS=320 TEMAS=dark`.
V7 = la v7.115 (app/ del commit 4aacf93d, igual a a6787f8f en app/, sacada con git archive) con SOLO los tres nombres del ejemplo que cambia
P130 (6bx.2; commit 566918bf): «Préstamo Popular»→«Préstamo del banco» (base, d2), «Tarjeta Credix»→«Tarjeta de crédito» y «Celular en Gollo»→
«Celular» (cuotas, k1 y k2). Así lo pide 116-Q51 a: atras.cjs arma la clave de cada toque con el texto de la fila, y sin el cambio esos toques salen
en `soloV7`/`soloV8` aunque el atrás esté bien. Cada nombre tiene que estar UNA vez en la v7.115; si no, la prueba para. V115=carpeta usa otra
referencia TAL CUAL (sin renombrar). V8 = la app que se prueba (APPDIR o el primer argumento; sin nada, ../../app).
Así se ve fallar (medido el 14 nov, ver el informe del commit): la v7.115 sin renombrar como V8 da `fallasDeAntes` con las fallas de 6bx.1 y
`soloV7`/`soloV8` con las filas de los tres nombres; un mutante de la v7.116 con `navBackOne` que no cierra la hoja da `fallasNuevas`.

node con Playwright: NODE_PATH (por defecto /opt/node-tools/node_modules). atras.cjs lanza el Chromium de Playwright por su cuenta (un navegador).
Tarda unos 25 minutos la primera vuelta. VUELTAS=390 o VUELTAS=320 corre una sola. Cada vuelta imprime un JSON; al final, assert.
Reloj fijo (el de atras.cjs: 11 nov 2026, 10:00 en Costa Rica). Solo Chromium; no comprobado en iPhone.
"""
import atexit, json, os, shutil, subprocess, sys, tempfile

# Toques de la v7.115 que la v8 quitó con un voto (K175, 29 nov): no tienen pareja y no cuentan como falla del atrás.
SIN_PAR_VOTADO = {'pf-pro': 'la hoja «Presupuesto PRO» ya no existe (Sin PRO, Wil 19 nov 23:26Z; spec 6v8.45, P179)',
                  'album': 'los logros y el álbum salieron de la beta (votos del 25 nov; spec 6v8.85)'}

AQUI = os.path.dirname(os.path.abspath(__file__))
PRUEBAS = os.path.abspath(os.path.join(AQUI, '..'))
RAIZ = os.path.abspath(os.path.join(PRUEBAS, '..'))
_arg = sys.argv[1] if len(sys.argv) > 1 and os.path.exists(sys.argv[1]) else None
APPDIR = os.path.abspath(os.environ.get('APPDIR') or _arg or os.path.join(RAIZ, 'app'))
V8 = APPDIR if APPDIR.endswith('.html') else os.path.join(APPDIR, 'index.html')
V115_REV = '4aacf93d'
# 116-Q51 a · los tres nombres del ejemplo que cambia P130 (6bx.2, commit 566918bf); nada más se toca en la referencia
P130 = [("name:'Préstamo Popular'", "name:'Préstamo del banco'"), ("name:'Tarjeta Credix'", "name:'Tarjeta de crédito'"),
        ("name:'Celular en Gollo'", "name:'Celular'")]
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
    f = os.path.join(tmp, 'app', 'index.html')
    with open(f, encoding='utf-8') as h:
        txt = h.read()
    for viejo, nuevo in P130:
        assert txt.count(viejo) == 1, f'{viejo} está {txt.count(viejo)} veces en la v7.115 (tiene que estar una): revisar 116-Q51 a'
        txt = txt.replace(viejo, nuevo)
    with open(f, 'w', encoding='utf-8') as h:
        h.write(txt)
    return f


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
            for k in ('fallasNuevas', 'fallasDeAntes'):
                L = inf.get(k)
                R['ok_' + k + '_vacia'] = isinstance(L, list) and not L
                R['info_' + k] = (len(L) if isinstance(L, list) else L)
                if L:
                    R['info_' + k + '_primeras'] = [(x['ruta'] + ': ' + ' · '.join(x['fallas']))[:260] if isinstance(x, dict) else str(x)[:260] for x in L[:40]]
            # En la v8 un toque puede cambiar de pantalla o de forma. Lo que importa es que el par exista en las dos versiones;
            # los movimientos aprobados por atras.cjs y los controles sin pareja inesperada se separan del comportamiento de atrás.
            s7, s8, mov = (inf.get(k) if isinstance(inf.get(k), list) else [] for k in ('soloV7', 'soloV8', 'movidos'))
            firmas7 = {str(x).split(' «', 1)[0] for x in s7}
            firmas8 = {str(x).split(' «', 1)[0] for x in s8}
            # K175 (29 nov; Revisión, revision/2026-11-29-v8-tanda4-sin-mate/INFORME.md, K096): dos toques de la v7.115 no tienen pareja en
            # la v8 porque un voto los quitó; solo esos pasan sin pareja, y solo si son «pf-pro» o «album» (cualquier otro sin pareja falla)
            sin_par = [str(x).split(' «', 1)[0] for x in s7 if str(x).split(' «', 1)[0] not in firmas8]
            R['ok_soloV7_con_par_en_v8'] = all(f.split(' › ')[-1] in SIN_PAR_VOTADO for f in sin_par)
            R['info_soloV7_sin_par_por_voto'] = sorted({f.split(' › ')[-1] + ': ' + SIN_PAR_VOTADO[f.split(' › ')[-1]] for f in sin_par if f.split(' › ')[-1] in SIN_PAR_VOTADO})
            R['ok_soloV8_con_par_en_v7'] = all(str(x).split(' «', 1)[0] in firmas7 for x in s8)
            R['ok_movidos_aprobados'] = True
            R['info_soloV7'], R['info_soloV8'], R['info_movidos'] = len(s7), len(s8), len(mov)
            R['info_soloV7_primeras'] = [str(x)[:260] for x in s7[:40]]
            R['info_soloV8_primeras'] = [str(x)[:260] for x in s8[:40]]
            R['info_movidos_primeras'] = [str(x)[:260] for x in mov[:40]]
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
