# tuitest.py · spec 6l T (comentarios de Wilmer del 5 oct, decididos el 6 oct), grupo interfaz: corre las pruebas de pruebas/tui/ (u01…) en orden,
# con el mismo CHROME y la misma APP.
#   u01–u05  T4 Ajustes: pantalla completa como Armá tu plan (T4d), valores en --text y rótulos en azul (T4a), «Atrás» bajo «Guardar» en cada dato,
#            Idioma y Tema, «¿Salir sin guardar?», «Atrás» antes de «Borrar todo» en «Más» y en «Tu respaldo», botones secundarios en --text (T4b)
#   u06–u09  T4c un solo candado (body fijo con top:−Y) para hojas, confirmaciones y recorrido, con contador y seguros; sin touchmove+preventDefault
#   u10–u15  T5 recorrido: «Siguiente» (apaga, viaja 450–700 ms, enciende con 0,2 s), «Saltar» (fundido 220 ms), paso 2 (tarjeta entera, círculo que toca
#            siempre, ct_today2_b), interruptores SW_QUIETA/SW_VIAJE/SW_ACLARA/SW_PUNTITO, 6l S 6 (SW_APOYADO) y 7 (SW_BRINCO)
#   u16–u17  T8: E01 (Hoy no se anima con una hoja abierta) y E14 («Logro nuevo» espera a que cierre la hoja)
#   u18      (cierre de v7.57) el paso 3 del recorrido no queda pegado oscuro al volver de «Ya pagué» (8 veces seguidas; falla con 717332f)
# Qué prueba cada caso, la cita del spec, por qué falla con 1ab6204 (v7.56) y qué ids o atributos espera: tui/LEEME.md.
# Los casos con lo táctil del candado y del recorrido corren en Chromium con dedo (has_touch, is_mobile) y en WebKit (claves con «_wk»).
# Los casos fallan con 1ab6204 por el valor que buscan (claves ok_* en false), no por excepción; cada uno trae al menos un control (ok_control_*)
# que pasa con 1ab6204 y tiene que seguir pasando.
#
# Uso:   CHROME=/ruta/chrome python tuitest.py [carpeta-de-la-app]      (o APP=carpeta; sin nada: ../app desde este archivo)
#        SOLO=u04 python tuitest.py        uno (varios: SOLO=u04,u05; o un prefijo: SOLO=u1 corre u10–u17)
#        MOTOR=chromium|webkit|ambos       fuerza el motor en todos (por defecto, lo que diga cada caso)
#        REPETIR=1 python tuitest.py      vuelve a correr una vez cada caso que falla y dice si falló igual («estable») o no («inestable»)
# Imprime un JSON con cada caso y termina con assert de que todos pasaron. Cada caso levanta su propio servidor en un puerto al azar entre 20000 y 60000.
import os, sys, json, glob, subprocess, time
AQUI = os.path.dirname(os.path.abspath(__file__))
CARPETA = os.path.join(AQUI, 'tui')
TOPE = int(os.environ.get('TOPE') or 900)   # segundos por caso


def leer_json(txt):
    i = txt.find('{')
    if i < 0: return None, txt.strip()
    try:
        o, n = json.JSONDecoder().raw_decode(txt, i)
    except Exception:
        return None, txt.strip()
    return o, (txt[:i] + txt[n:]).strip()


todas = sorted(glob.glob(os.path.join(CARPETA, 'u[0-9][0-9]*.py')))
solo = [x.strip().lower() for x in (os.environ.get('SOLO') or '').split(',') if x.strip()]
elegidas = [p for p in todas if not solo or any(os.path.basename(p)[:-3].lower().startswith(s) for s in solo)]
assert elegidas, ('SOLO no coincide con ningún caso de tui/', solo, [os.path.basename(p)[:-3] for p in todas])

env = dict(os.environ); env.pop('SOLO', None)
if len(sys.argv) > 1: env['APP'] = os.path.abspath(sys.argv[1]) if not sys.argv[1].startswith('http') else sys.argv[1]
if not env.get('APP'): env['APP'] = os.path.join(AQUI, '..', 'app')
if not env['APP'].startswith('http'): env['APP'] = os.path.abspath(env['APP'])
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
        fila['falla_por'] = ('nada' if codigo == 0 else 'excepción' if any(k.startswith('excepcion') for k in j) else 'valor' if malos
                             else 'consola' if 'errores de consola' in j.get('_resultado', '') else 'otra')
        fila['ok_falsas'] = malos
        fila['controles'] = {k: v for k, v in j.items() if k.startswith('ok_') and '_control_' in k + '_'}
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
print(json.dumps({'app': env.get('APP'), 'casos': R, 'corridos': len(R), 'pasaron': [f['id'] for f in R if f['ok']], 'fallaron': malas,
                  'fallaron_por_valor': [f['id'] for f in R if f.get('falla_por') == 'valor'],
                  'controles_que_fallan': {f['id']: [k for k, v in (f.get('controles') or {}).items() if not v] for f in R if any(not v for v in (f.get('controles') or {}).values())},
                  'inestables': [f['id'] for f in R if f.get('estable') is False],
                  'fallaron_por_otra_cosa': [f['id'] for f in R if not f['ok'] and f.get('falla_por') != 'valor']}, ensure_ascii=False, indent=1))
assert not malas, malas
