# listatest.py · spec 6l S, «Cómo se construye»: corre las pruebas de pruebas/lista6l/ (una por caso, l01…) en orden, con el mismo CHROME y la misma APP.
# v7.56 (sin texto nuevo): arreglo 2 (día 31), 5 («Nada más que hacer»), 11 sin T7 («Da casi igual…»), 4 (la frase del primer sticker),
# 1 (filas de la deuda de la bienvenida), D9 (horas con solo compras a cuotas), D7 (la siguiente compra) y D2 («Más abajo» se va sola).
# v7.66.2 (spec 6r.2): «Más abajo» se quitó; l21, l22, l23 y l29 piden ahora que no salga nunca (cada una se vio fallar con la v7.66.1).
# Qué prueba cada caso, con la cita del spec y por qué falla con v7.55: lista6l/LEEME.md.
# Los casos «CONTROL» pasan con v7.55 y tienen que seguir pasando (lo que no debe cambiar); los demás fallan con v7.55 por el valor que buscan.
# l24–l29 son las propuestas del crítico (c01–c05, c08); c06 y c07 van dentro de l23 y l21.
#
# Uso:   CHROME=/ruta/chrome python listatest.py [carpeta-de-la-app]      (o APP=carpeta; sin nada: ../app desde este archivo)
#        SOLO=l04 python listatest.py        uno (varios: SOLO=l04,l05; o un prefijo: SOLO=l1 corre l10–l19)
#        REPETIR=1 python listatest.py      vuelve a correr una vez cada caso que falla y dice si falló igual («estable») o no («inestable»):
#                                            con esperas fijas, una máquina cargada puede dar un rojo que parece de valor.
# Imprime un JSON con cada caso (código de salida, segundos, el JSON que imprimió y si falló por valor, por excepción, por la consola o
# «inconcluso»: el tiempo de «Más abajo» no se pudo medir ni en 3 intentos) y termina con assert de que todos pasaron.
# Cada caso levanta su propio servidor en un puerto al azar entre 20000 y 60000.
import os, sys, json, glob, re, subprocess, time
AQUI = os.path.dirname(os.path.abspath(__file__))
CARPETA = next((c for c in (os.path.join(AQUI, 'lista6l'), AQUI) if glob.glob(os.path.join(c, 'l[0-9][0-9]*.py'))), os.path.join(AQUI, 'lista6l'))
TOPE = int(os.environ.get('TOPE') or 600)   # segundos por caso


def leer_json(txt):
    i = txt.find('{')
    if i < 0: return None, txt.strip()
    try:
        o, n = json.JSONDecoder().raw_decode(txt, i)
    except Exception:
        return None, txt.strip()
    return o, (txt[:i] + txt[n:]).strip()


todas = sorted(glob.glob(os.path.join(CARPETA, 'l[0-9][0-9]*.py')))
solo = [x.strip().lower() for x in (os.environ.get('SOLO') or '').split(',') if x.strip()]
elegidas = [p for p in todas if not solo or any(os.path.basename(p)[:-3].lower().startswith(s) for s in solo)]
assert elegidas, ('SOLO no coincide con ningún caso de lista6l/', solo, [os.path.basename(p)[:-3] for p in todas])

env = dict(os.environ); env.pop('SOLO', None)
if len(sys.argv) > 1: env['APP'] = os.path.abspath(sys.argv[1]) if not sys.argv[1].startswith('http') else sys.argv[1]
if env.get('APP') and not env['APP'].startswith('http'): env['APP'] = os.path.abspath(env['APP'])
REPETIR = int(os.environ.get('REPETIR') or 0)


def uno(p):
    cid = os.path.basename(p)[:-3]
    t0 = time.time()
    try:
        r = subprocess.run([sys.executable, p], cwd=CARPETA, env=env, capture_output=True, text=True, timeout=TOPE)
        codigo, out, err = r.returncode, r.stdout, r.stderr
    except subprocess.TimeoutExpired as e:
        codigo, out, err = None, (e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or '')), 'se pasó de %d s' % TOPE
    j, resto = leer_json(out)
    fila = {'id': cid, 'ok': codigo == 0, 'codigo': codigo, 'segundos': round(time.time() - t0, 1)}
    if j is not None:
        malos = [k for k, v in j.items() if k.startswith('ok_') and not v]
        fila['falla_por'] = ('nada' if codigo == 0 else 'excepción' if 'excepcion' in j else 'inconcluso' if j.get('inconcluso') else 'valor' if malos
                             else 'consola' if 'errores de consola' in j.get('_resultado', '') else 'otra')
        fila['ok_falsas'] = malos
        fila['json'] = j
    else:
        fila['falla_por'] = 'sin JSON'; fila['salida'] = resto[-2000:]
    if codigo != 0: fila['error'] = err.strip()[-1500:]
    return fila


R = []
for p in elegidas:
    fila = uno(p)
    for _ in range(REPETIR if not fila['ok'] else 0):
        otra = uno(p)
        fila.setdefault('repeticiones', []).append({'ok': otra['ok'], 'falla_por': otra['falla_por'], 'ok_falsas': otra.get('ok_falsas')})
    if fila.get('repeticiones'):
        fila['estable'] = all(not x['ok'] and x['ok_falsas'] == fila.get('ok_falsas') for x in fila['repeticiones'])
    R.append(fila)
    print('%s %s %.0f s %s%s' % ('pasa ' if fila['ok'] else 'FALLA', fila['id'], fila['segundos'],
                                 ('(' + fila['falla_por'] + ': ' + ', '.join(fila.get('ok_falsas') or []) + ')') if not fila['ok'] else '',
                                 (' [estable]' if fila['estable'] else ' [INESTABLE]') if 'estable' in fila else ''), file=sys.stderr, flush=True)

malas = [f['id'] for f in R if not f['ok']]
print(json.dumps({'app': env.get('APP') or '../app', 'casos': R, 'corridos': len(R), 'pasaron': [f['id'] for f in R if f['ok']], 'fallaron': malas,
                  'fallaron_por_valor': [f['id'] for f in R if f.get('falla_por') == 'valor'],
                  'inconclusos': [f['id'] for f in R if f.get('falla_por') == 'inconcluso'],
                  'inestables': [f['id'] for f in R if f.get('estable') is False],
                  'fallaron_por_otra_cosa': [f['id'] for f in R if not f['ok'] and f.get('falla_por') != 'valor']}, ensure_ascii=False, indent=1))
assert not malas, malas
