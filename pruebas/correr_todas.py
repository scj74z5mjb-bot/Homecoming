#!/usr/bin/env python3
"""Corre la lista completa de pruebas de pruebas/LEEME.md (sección «Lista de pruebas»; antes del 24 nov, P209 H3, estaba en CLAUDE.md) en N tandas a la vez y reporta «X de Y».

Uso (desde pruebas/):
  python3 correr_todas.py                 # 3 tandas, todas las pruebas de la lista
  N=1 python3 correr_todas.py             # en serie (para medir cuánto se gana)
  SOLO=mathcheck.py,v725test.py python3 correr_todas.py
  ANGOSTA=1 ...                           # además corre con FONTCONFIG_FILE=letra-angosta.conf las 7 de medidas (CLAUDE.md) y las que la lista marca «letra angosta»
  SALIDA=carpeta                          # donde quedan el JSON y la salida de cada prueba (por defecto /tmp/pruebas-<hora>)
  TOPE=seg                                # tiempo máximo por prueba (por defecto 3600)
  REANUDAR=1                              # con la misma SALIDA, no repite las que ya terminaron (el contenedor se reinicia)

Ojo (CLAUDE.md): varias pruebas imprimen JSON y no usan assert; salir con 0 no alcanza. Este script guarda la salida
entera de cada una para leerla, y marca «ver» las que salen con 0 sin la palabra assert en su código.
Las pruebas se corren desde la carpeta de este archivo, así que miden la app de ../app/index.html de esta copia.
"""
import os, re, sys, json, time, subprocess
from concurrent.futures import ThreadPoolExecutor

AQUI = os.path.dirname(os.path.abspath(__file__))
CLAUDE = os.path.join(AQUI, 'LEEME.md')  # P209 H3: la lista pasó de CLAUDE.md a pruebas/LEEME.md
MEDIDAS = ['achtest.py', 'etiquetadtest.py', 'rtest.py', 'botonestest.py', 'margenestest.py', 'v710.py', 'tuitest.py']


def lista():
    s = open(CLAUDE, encoding='utf-8').read()
    i = s.index('## Lista de pruebas'); a = s.index('```', i); b = s.index('```', a + 3)
    out = []
    for l in s[a:b].splitlines():
        m = re.match(r'^python3? (\S+\.py)', l.strip())
        if m and m.group(1) not in out:
            out.append(m.group(1))
    return out


def viejas():
    """Las VIEJAS enteras: renglones de la lista con «# VIEJA EN LA V8». Se corren, pero no cuentan en el «X de Y» (K219)."""
    s = open(CLAUDE, encoding='utf-8').read()
    i = s.index('## Lista de pruebas'); a = s.index('```', i); b = s.index('```', a + 3)
    out = []
    for l in s[a:b].splitlines():
        m = re.match(r'^python3? (\S+\.py)\s*#\s*VIEJA EN LA V8', l.strip())
        if m:
            out.append(m.group(1))
    return out


# Las que se corren otra vez con WebKit (PLAYWRIGHT_BROWSERS_PATH): en la lista toman el resultado de esa corrida, no el de aquí (K219).
WEBKIT = ['flechatest.py', 'paso3test.py', 'tuitest.py', 'v7111/k046_teclado.py', 'v758test.py', 'v759test.py',
          'v760b.py', 'v760c.py', 'v760d.py', 'v760fix.py', 'v760test.py']


def resumir(res):
    """«X de Y» de la lista y de la letra angosta por separado. Las VIEJAS enteras se sacan por nombre (también en un
    resultado de antes que no trae «vieja»); las de WEBKIT se sacan de la lista porque cuentan por su corrida de WebKit."""
    V = set(viejas()); out = {}
    for grupo, ang in (('python', False), ('angosta', True)):
        rs = [r for r in res if r['prueba'].endswith(' (letra angosta)') == ang]
        nom = lambda r: r['prueba'].replace(' (letra angosta)', '')
        vie = [r for r in rs if nom(r) in V]
        wk = [r for r in rs if nom(r) not in V and not ang and nom(r) in WEBKIT]
        cuentan = [r for r in rs if r not in vie and r not in wk]
        g = {k: sum(1 for r in cuentan if r['estado'] == k) for k in ('pasa', 'ver', 'falla')}
        g.update(cuentan=len(cuentan), viejas=len(vie), webkit=len(wk))
        out[grupo] = g
    return out


def medidas():
    """Las 7 de medidas del CLAUDE.md, más cada línea de la lista que dice «correr también con la letra angosta»."""
    s = open(CLAUDE, encoding='utf-8').read()
    i = s.index('## Lista de pruebas'); a = s.index('```', i); b = s.index('```', a + 3)
    out = list(MEDIDAS)
    for l in s[a:b].splitlines():
        m = re.match(r'^python3? (\S+\.py)', l.strip())
        if m and re.search(r'letra[ -]angosta', l) and m.group(1) not in out:
            out.append(m.group(1))
    return out


def correr(item, salida, tope):
    nombre, env_extra = item
    env = dict(os.environ); env.update(env_extra)
    env.pop('SOLO', None); env.pop('CORRER_SOLO', None)  # SOLO es de este script; muchas pruebas leen su propio SOLO y fallaban con la lista entera
    for k in ('N', 'TOPE', 'SALIDA', 'REANUDAR', 'ANGOSTA'):  # también son de este script: con N=3 las pruebas al azar (bu_todo t16, sug7_compara, k104_azar, t66-dia, v770) corrían 3 escenarios en vez de los suyos (corrida del 29 nov)
        env.pop(k, None)
    env.setdefault('CHROME', '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome')
    log = os.path.join(salida, nombre.replace('/', '__') + ('.angosta' if env_extra else '') + '.txt')
    t0 = time.time()
    try:
        with open(log, 'w') as f:
            p = subprocess.run([sys.executable, nombre], cwd=AQUI, env=env, stdout=f, stderr=subprocess.STDOUT, timeout=tope)
        code = p.returncode
    except subprocess.TimeoutExpired:
        code = 'tope'
    seg = round(time.time() - t0, 1)
    txt = open(log, errors='replace').read()
    fuente = open(os.path.join(AQUI, nombre), errors='replace').read() if os.path.exists(os.path.join(AQUI, nombre)) else ''
    usa_assert = 'assert' in fuente or 'sys.exit(1)' in fuente or 'exit(1)' in fuente
    estado = 'pasa' if code == 0 and usa_assert else ('ver' if code == 0 else 'falla')
    if nombre == 'v8/subida_fecha.py' and env.get('DIA_DE_SUBIDA') != '1' and estado == 'pasa':
        estado = 'ver'  # spec 6v8.10, quinta vuelta, c: sin DIA_DE_SUBIDA=1 no mira que la fecha sea la de hoy; el día de la subida, la lista va con DIA_DE_SUBIDA=1
    if code == 0 and re.search(r'\bFAIL|\bFALLA\b|Traceback', txt):
        estado = 'ver'
    r = {'prueba': nombre + (' (letra angosta)' if env_extra else ''), 'codigo': code, 'segundos': seg, 'estado': estado, 'vieja': nombre in viejas(),
         'log': log, 'final': txt[-600:]}
    with open(log + '.json.tmp', 'w') as fh: json.dump(r, fh, ensure_ascii=False)
    os.replace(log + '.json.tmp', log + '.json')  # REANUDAR=1 la toma como hecha; con .tmp un corte nunca deja un .json a medias
    return r


def main():
    n = int(os.environ.get('N', '3')); tope = int(os.environ.get('TOPE', '3600'))
    salida = os.environ.get('SALIDA') or '/tmp/pruebas-' + time.strftime('%H%M%S')
    os.makedirs(salida, exist_ok=True)
    L = lista()
    solo = [x for x in (os.environ.get('CORRER_SOLO') or os.environ.get('SOLO', '')).split(',') if x]
    if solo:
        L = [x for x in L if x in solo]
    items = [(x, {}) for x in L]
    if os.environ.get('ANGOSTA'):
        ang = medidas()
        items += [(x, {'FONTCONFIG_FILE': os.path.join(AQUI, 'letra-angosta.conf')}) for x in L if x in ang]
    # las largas primero, para que las tandas terminen parejo
    largas = ['tourtest.py', 'v766test.py', 'v7114/p006test.py', 'v759test.py', 'v6bz/sugerir.py', 'v760test.py', 'v760b.py']
    items.sort(key=lambda it: 0 if it[0] in largas else 1)
    t0 = time.time(); res = []
    if os.environ.get('REANUDAR'):  # después de un reinicio del contenedor: las que ya terminaron no se corren otra vez
        hechas = []
        for it in items:
            j = os.path.join(salida, it[0].replace('/', '__') + ('.angosta' if it[1] else '') + '.txt.json')
            if os.path.exists(j):
                try: res.append(json.load(open(j))); hechas.append(it)
                except ValueError: print(f'REANUDAR: {j} no se lee; se corre otra vez', flush=True)  # un .json ilegible no cuenta como hecha (Revisión 2, 1 dic)
        items = [it for it in items if it not in hechas]
        print(f'REANUDAR: {len(hechas)} ya hechas', flush=True)
    print(f'{len(items)} corridas en {n} tandas; salida en {salida}', flush=True)
    with ThreadPoolExecutor(max_workers=n) as ex:
        for r in ex.map(lambda it: correr(it, salida, tope), items):
            res.append(r); print(f"[{len(res)}/{len(items)}] {r['estado']:5} {r['segundos']:>7}s  {r['prueba']}", flush=True)
    total = round(time.time() - t0)
    resumen = resumir(res)
    inf = {'tandas': n, 'segundos_total': total, 'corridas': len(res), 'resumen': resumen, 'resultados': res}
    with open(os.path.join(salida, 'resultado.json.tmp'), 'w') as fh: json.dump(inf, fh, ensure_ascii=False, indent=1)
    os.replace(os.path.join(salida, 'resultado.json.tmp'), os.path.join(salida, 'resultado.json'))
    for g, nombre in (('python', 'Lista'), ('angosta', 'Letra angosta')):
        x = resumen[g]
        if x['cuentan'] + x['viejas'] + x['webkit'] == 0:
            continue
        print(f"{nombre}: {x['pasa']} de {x['cuentan']} pasan · {x['ver']} salen con 0 sin assert o con «FAIL» en la salida (leer) · {x['falla']} fallan · {x['viejas']} VIEJAS enteras aparte, no cuentan"
              + (f" · {x['webkit']} cuentan por su corrida de WebKit, no por esta" if x['webkit'] else ''))
    print(f"{total} s con {n} tandas")
    print('Ojo: un archivo que falla solo en claves o casos VIEJOS, o que pasa con claves que no son verdes, se lee con «Qué cuenta en el X de Y» de pruebas/LEEME.md')


if __name__ == '__main__':
    main()
