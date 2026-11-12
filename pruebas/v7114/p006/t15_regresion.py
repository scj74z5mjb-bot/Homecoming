"""t15 · 6bo.13 punto 15 · DESPUÉS: `mathcheck.py`, `invariantes.py`, `hoytest.py`, `v759test.py`, `onbtest.py`, `journey.py` y las pruebas de 6ak (`v793/ak.py`), 6bh (`v7109test.py`)
y 6bl (`v7113/*.py`), sin errores de consola.

Cada una corre en un proceso aparte, desde `pruebas/`, con CHROME y la app de `../app`; con T15_APP=carpeta, desde un espejo del repo donde `app` es esa carpeta (ver `espejo`). Pasa si sale con código 0, sin «Traceback»/«AssertionError» y sin errores de consola en lo
que imprime (`pageerror`, `console:`). Las pruebas de la lista imprimen JSON y casi no usan assert (CLAUDE.md): aquí además se buscan los valores `false` en las claves `ok_*` y se cuentan.
Son CONTROLES: no dependen de P006 y tienen que pasar con la v7.114 de hoy (sin la tarjeta) y con la que la trae; después del cambio de `monthPayments(…, mes)`, `mesDe` y la base nueva
(6bo.4 regla 4 y 6bo.7) son las que dicen si algo de lo de hoy se movió. SOLO=nombre1,nombre2 corre algunas (por el nombre del archivo sin .py).
Mutante: el cambio de la base del mes (6bo.7 regla 3) sin el caso «sin adelantos da lo mismo que la regla del 14 oct»: `mathcheck.py` o `invariantes.py` fallan.
"""
import asyncio, os, re, subprocess, sys, time
AQUI = os.path.dirname(os.path.abspath(__file__))
PRUEBAS = os.path.abspath(os.path.join(AQUI, '..', '..'))
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
LISTA = ['mathcheck.py', 'invariantes.py', 'hoytest.py', 'v759test.py', 'onbtest.py', 'journey.py', 'v793/ak.py', 'v7109test.py',
         'v7113/camino.py', 'v7113/igual7112.py', 'v7113/k001_quincena.py', 'v7113/k025_por_dia.py', 'v7113/k040_pagadas.py', 'v7113/meses.py', 'v7113/pctdown.py',
         'v7113/quincena16.py', 'v7113/super.py']
TOPE = int(os.environ.get('T15_TOPE', '1500'))


_ESPEJO = None


def espejo():
    """T15_APP=carpeta: una carpeta temporal con enlaces a todo lo del repo, menos `app`, que apunta a T15_APP. Las pruebas viejas se corren desde ahí
    (ninguna usa realpath), así las que tienen `../app/index.html` fijo (mathcheck, invariantes, hoytest, onbtest, journey) también leen la app pedida."""
    global _ESPEJO
    if _ESPEJO is None:
        import tempfile
        raiz = os.path.abspath(os.path.join(PRUEBAS, '..'))
        t = tempfile.mkdtemp(prefix='t15_espejo_')
        for n in os.listdir(raiz):
            os.symlink(os.path.abspath(os.environ['T15_APP']) if n == 'app' else os.path.join(raiz, n), os.path.join(t, n))
        _ESPEJO = os.path.join(t, 'pruebas')
    return _ESPEJO


def correr(rel):
    env = dict(os.environ)
    donde = espejo() if env.get('T15_APP') else PRUEBAS
    for k in (('APP', 'APP_HTML', 'APPDIR', 'V7109_HTML', 'IGUAL7112_HTML') if env.get('T15_APP') else ()):
        env.pop(k, None)   # cada prueba vieja busca la app a su manera (argumento, APP carpeta, APP archivo, APP_HTML o ../app fijo): con el espejo todas leen ../app
    cmd = [sys.executable, os.path.join(donde, rel)]
    env.setdefault('MOTORES', 'chromium')   # v759test pide WebKit por defecto y el contenedor no lo tiene
    t0 = time.time()
    try:
        p = subprocess.run(cmd, cwd=donde, env=env, capture_output=True, text=True, timeout=TOPE)
        out, rc = (p.stdout or '') + '\n' + (p.stderr or ''), p.returncode
    except subprocess.TimeoutExpired as e:
        out, rc = ((e.stdout or b'').decode() if isinstance(e.stdout, bytes) else (e.stdout or '')) + '\nTIMEOUT', 124
    malos = len(re.findall(r'"ok_[A-Za-z0-9_]*":\s*false', out))
    consola = len(re.findall(r'pageerror|"console: ', out))
    traza = 'Traceback' in out or 'AssertionError' in out
    return {'prueba': rel, 'codigo': rc, 'ok_false': malos, 'consola': consola, 'traza': traza, 'seg': round(time.time() - t0), 'cola': out.strip().splitlines()[-3:]}


async def regresion(_nueva=None):
    R = {}
    for rel in LISTA:
        nombre = os.path.splitext(os.path.basename(rel))[0]
        if SOLO and nombre not in SOLO:
            continue
        r = correr(rel)
        R[f'info_{nombre}'] = r
        R[f'ok_ctrl_{nombre}'] = r['codigo'] == 0 and not r['traza'] and r['ok_false'] == 0 and r['consola'] == 0
    return R


if __name__ == '__main__':
    import json
    R = asyncio.run(regresion())
    malos = [k for k, v in R.items() if k.startswith('ok_') and not v]
    print(json.dumps({'caso': 'regresion', **R, '_resultado': 'PASA' if not malos else 'FALLA: ' + ', '.join(malos)}, ensure_ascii=False, indent=1))
    print(json.dumps({'resumen': 't15_regresion', 'fallan': ['regresion'] if malos else [], 'detalle': malos}, ensure_ascii=False))
    sys.exit(1 if malos else 0)
