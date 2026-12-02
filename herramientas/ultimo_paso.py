"""El último paso antes de publicar la beta (spec 6v8.10, novena vuelta; K339, P194). Mide lo que se publica, no la carpeta.

Uso: python3 herramientas/ultimo_paso.py   (sirve desde cualquier carpeta: busca el repo por su propia ruta)
  1. git status sin nada: ni cambios sin commit ni archivos nuevos. Si algo quedó afuera, lo nombra.
  2. Un clon de HEAD en una carpeta nueva (se borra al terminar), así nunca mide un clon viejo.
  3. En el clon, sin APPDIR, APP ni HOY del ambiente: DIA_DE_SUBIDA=1 python3 pruebas/v8/subida_fecha.py (la fecha de hoy en HEAD).
  4. En el clon, el caché: el mismo nombre en app/sw.js, en CACHE_HOY de pruebas/cache_hoy.py y en APP_V de app/index.html
     ('homecoming-v' + APP_V), y distinto del caché de lo publicado (app/sw.js de origin/beta-prueba, que trae con git fetch;
     PUBLICADA=otra rama, sin fetch, solo para probar). Si no puede leer lo publicado, falla.
Sale con 0 solo si todo pasa, y dice «X de Y». Si no sale 0, no se publica.
"""
import os, re, shutil, subprocess, sys, tempfile

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))


def git(*a, cwd=RAIZ):
    return subprocess.run(['git', *a], cwd=cwd, capture_output=True, text=True)


def main():
    pasan, fallas = 0, []
    def ok(c, m):
        nonlocal pasan
        if c: pasan += 1
        else: fallas.append(m)

    st = git('status', '--porcelain', '--untracked-files=all')
    ok(st.returncode == 0 and not st.stdout.strip(),
       'git status: hay cosas sin commit (un commit que no se hizo, o un git add que falló):\n    ' + '\n    '.join(st.stdout.strip().splitlines()[:20] or [st.stderr.strip()]))

    pub = os.environ.get('PUBLICADA')
    if pub:
        r = git('show', f'{pub}:app/sw.js')
    else:
        f = git('fetch', '-q', 'origin', 'beta-prueba')
        r = git('show', 'FETCH_HEAD:app/sw.js') if f.returncode == 0 else f
        pub = 'origin/beta-prueba'
    m = re.search(r"const CACHE='([^']+)'", r.stdout) if r.returncode == 0 else None
    publicado = m.group(1) if m else None
    ok(publicado is not None, f'no pude leer el caché de lo publicado ({pub}): {(r.stderr or "").strip()[:200]}')

    d = tempfile.mkdtemp(prefix='ultimo-paso-')
    try:
        c = git('clone', '-q', '--shared', RAIZ, os.path.join(d, 'r'), cwd=d)
        clon = os.path.join(d, 'r')
        ok(c.returncode == 0, f'git clone de HEAD: {c.stderr.strip()[:200]}')
        if c.returncode == 0:
            env = {k: v for k, v in os.environ.items() if k not in ('APPDIR', 'APP', 'HOY', 'DIA_DE_SUBIDA')}
            env['DIA_DE_SUBIDA'] = '1'
            s = subprocess.run([sys.executable, os.path.join('v8', 'subida_fecha.py')], cwd=os.path.join(clon, 'pruebas'), capture_output=True, text=True, env=env)
            sal = (s.stdout + s.stderr).strip().splitlines()
            ok(s.returncode == 0, 'subida_fecha en el clon de HEAD no pasa (¿la fecha sin commit, o pasó la medianoche? ver la receta de medianoche):\n    '
               + '\n    '.join(sal[-6:]))
            leer = lambda p: open(os.path.join(clon, p), encoding='utf-8').read() if os.path.isfile(os.path.join(clon, p)) else ''
            sw = re.findall(r"const CACHE='([^']+)'", leer('app/sw.js'))
            hoy = re.findall(r"^CACHE_HOY = '([^']+)'", leer('pruebas/cache_hoy.py'), re.M)
            av = re.findall(r"const APP_V='([^']+)'", leer('app/index.html'))
            iguales = len(sw) == 1 and len(hoy) == 1 and len(av) == 1 and sw[0] == hoy[0] == 'homecoming-v' + av[0]
            ok(iguales, f'el caché en HEAD no es el mismo en los tres lugares: app/sw.js {sw}, CACHE_HOY {hoy}, APP_V {av}')
            ok(bool(sw) and publicado is not None and sw[0] != publicado,
               f'el caché en HEAD ({sw[0] if sw else "?"}) es el mismo de lo publicado ({publicado}): falta subir el caché (K156) o su commit')
    finally:
        shutil.rmtree(d, ignore_errors=True)

    for x in fallas: print('FALLA', x)
    y = pasan + len(fallas)
    print(f'ultimo_paso: {pasan} de {y}' + ('' if not fallas else ' · NO SE PUBLICA'))
    sys.exit(1 if fallas else 0)


main()
