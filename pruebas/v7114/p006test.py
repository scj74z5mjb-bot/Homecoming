"""p006test · corre todas las pruebas de «¿Ya pagaste?» (spec 6bo, P006) y resume. Escritas desde el spec, antes del código (regla 12).

    CHROME=/ruta/al/chrome python v7114/p006test.py [carpeta-de-la-app]      (desde pruebas/)
    ARCHIVOS=t01,t03b python v7114/p006test.py        solo esos archivos (prefijo del nombre)
    SOLO=caso1,caso2                                   dentro de cada archivo (lo lee cada prueba)
    SIN_P006=1                                         se corre contra la app SIN la tarjeta: tiene que FALLAR todo lo de P006 y PASAR los controles
    PARALELO=4                                         cuántos archivos a la vez (por defecto 3)

Controles = los casos `ctrl_…`, `ref_selftest.py` (la referencia contra los ejemplos del spec) y `t15_regresion.py` (lo de hoy). No dependen de P006.
Sale con código 0 si (modo completo) todo pasa, o (SIN_P006=1) si todo lo de P006 falla y todos los controles pasan.
El detalle de cada caso (claves `ok_*` en falso, `dif_*`) está en la salida de cada prueba: `ARCHIVOS=t05 python v7114/p006test.py -v`.
"""
import concurrent.futures as cf, glob, json, os, re, subprocess, sys, time

AQUI = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(AQUI, 'p006')
SIN = os.environ.get('SIN_P006') == '1'
VERBOSO = '-v' in sys.argv
ARGS = [a for a in sys.argv[1:] if not a.startswith('-')]
FILTRO = [x for x in os.environ.get('ARCHIVOS', '').split(',') if x]
PAR = int(os.environ.get('PARALELO', '3'))
TOPE = int(os.environ.get('TOPE_ARCHIVO', '2400'))
ARCHIVOS = ['ref_selftest.py'] + sorted(os.path.basename(x) for x in glob.glob(os.path.join(P, 't[0-9]*.py')))


def correr(nombre):
    cmd = [sys.executable, os.path.join(P, nombre)] + ARGS
    t0 = time.time()
    try:
        p = subprocess.run(cmd, cwd=P, env=dict(os.environ), capture_output=True, text=True, timeout=max(TOPE, 6000) if nombre == 't15_regresion.py' else TOPE)   # t15 corre 17 pruebas viejas una tras otra: cerca de una hora
        out, rc = (p.stdout or ''), p.returncode
        err = (p.stderr or '')
    except subprocess.TimeoutExpired as e:
        out, rc, err = (e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or '')), 124, 'TIMEOUT'
    casos = re.findall(r'"caso":\s*"([^"]+)"', out)
    res = re.findall(r'"_resultado":\s*"([^"]*)"', out)
    trozos = re.split(r'(?=\{\s*"caso":)', out)[1:]
    exc = ['"excepcion"' in z for z in trozos]
    filas = [(c, r + (' [EXCEPCIÓN]' if (i < len(exc) and exc[i]) else '')) for i, (c, r) in enumerate(zip(casos, res))]
    return nombre, filas, rc, out, err, round(time.time() - t0)


def es_control(archivo, caso):
    return caso.startswith('ctrl_') or archivo in ('ref_selftest.py', 't15_regresion.py')


def main():
    lista = [a for a in ARCHIVOS if not FILTRO or any(a.startswith(f) for f in FILTRO)]
    print(f'modo: {"SIN P006 (esperado: lo de P006 falla, los controles pasan)" if SIN else "completo (todo tiene que pasar)"} · {len(lista)} archivos')
    resultados = []
    with cf.ThreadPoolExecutor(PAR) as ex:
        for r in ex.map(correr, lista):
            resultados.append(r)
    mal = []
    tot = {'p006_falla': 0, 'p006_pasa': 0, 'ctrl_pasa': 0, 'ctrl_falla': 0}
    for nombre, filas, rc, out, err, seg in resultados:
        print(f'\n== {nombre} ({seg} s, código {rc})')
        if not filas:
            print('   sin resultados:', (err or out).strip().splitlines()[-3:])
            mal.append(f'{nombre}: no corrió')
            continue
        for caso, res in filas:
            ctrl = es_control(nombre, caso)
            pasa = res.startswith('PASA')
            etiqueta = 'CONTROL' if ctrl else 'P006   '
            if ctrl:
                tot['ctrl_pasa' if pasa else 'ctrl_falla'] += 1
            else:
                tot['p006_pasa' if pasa else 'p006_falla'] += 1
            esperado_ok = (pasa if (ctrl or not SIN) else not pasa)
            marca = 'ok ' if esperado_ok else 'MAL'
            print(f'   [{marca}] {etiqueta} {caso:<34} {"PASA" if pasa else res[:110]}')
            if not esperado_ok:
                mal.append(f'{nombre}:{caso}')
        if VERBOSO:
            print(out[-3000:])
    con_exc = [f'{n}:{c}' for n, f, *_ in resultados for c, rs in f if 'EXCEPCIÓN' in rs]
    if con_exc:
        print('\nCON EXCEPCIÓN (un error de la prueba o de la página, no solo «no hay tarjeta»; mirarlos): ' + ', '.join(con_exc))
    print('\nresumen:', json.dumps(tot, ensure_ascii=False))
    print('esperado en este modo:', 'p006_pasa = 0, ctrl_falla = 0' if SIN else 'p006_falla = 0, ctrl_falla = 0')
    if mal:
        print('FUERA DE LO ESPERADO:', ', '.join(mal))
    print('RESULTADO:', 'como se esperaba' if not mal else 'hay algo fuera de lo esperado')
    sys.exit(1 if mal else 0)


if __name__ == '__main__':
    main()
