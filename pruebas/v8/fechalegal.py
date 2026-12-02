"""P194 (Wil 23 nov 20:53:12Z, «La del día que sale la beta»; spec 6v8.10, lg_ver): la fecha de la política y los términos, escrita según el idioma.
herramientas/fecha_legal.py se corre en una copia de la app (nunca en app/):
  marcada    la app de la rama, sin fecha: la hoja «Privacidad y términos» dice «Versión del [fecha]» y «Version of [fecha]», como hasta hoy (control);
             si la rama ya trae LEGAL_DIA (el día de la subida), la fecha escrita según el idioma (Revisión 3, 1 dic, hallazgo 2)
  diciembre  fecha_legal.py 2026-12-04: la hoja «Versión del 4 de diciembre de 2026» / «Version of December 4, 2026»; privacidad.html y
             terminos.html «Versión del 4 de diciembre de 2026»; privacy.html y terms.html «Version of December 4, 2026»; sin «[fecha]» ni «[date]»
  setiembre  otra vez sobre la misma copia, 2026-09-15: «15 de setiembre de 2026» / «September 15, 2026» (se puede correr de nuevo)
  rearmado   (Revisión 3, 1 dic, hallazgo 1) la copia lleva también v8/ y herramientas/armar_v8.py: después de la herramienta,
             `armar_v8.py --comprobar` da 0 (la fecha quedó en v8/js/51-legal.js igual que en index.html). Después, como el día de la
             subida, la herramienta sin carpeta desde la raíz de la copia (2026-10-20); se vacía la capa de index.html y se arma de verdad
             (segunda vuelta, hallazgo 8); `--comprobar` da 0, LEGAL_DIA queda una vez en index.html y en la capa, y la hoja dice
             «20 de octubre de 2026» / «October 20, 2026»; y con un pie que no calza la herramienta no escribe ningún archivo (hallazgo 4)
  otra_copia (segunda vuelta, hallazgo 6) una copia de la app con otro nombre (app-prueba, al lado de app/ y v8/): la herramienta no escribe
             nada (ni la copia, ni app/, ni la capa) y lo dice; con un enlace app-enlace → app, escribe app/ y su capa, y `--comprobar` da 0
  hoy        (tercera vuelta, hallazgos 10 y 11) sin FECHA_LEGAL_OTRO_DIA: con ayer en Costa Rica y con 0001-01-01 no escribe nada y lo dice;
             con hoy en Costa Rica escribe, y al terminar nombra v8/subida_fecha.py y v8/terms-en.cjs
  enlace_v8  (tercera vuelta, hallazgo 12) z/app copia entera con z/v8 enlazado a otra v8/: no escribe nada, ni z/app ni la v8/ del enlace
  candado    (cuarta vuelta, a) con la fecha ya puesta y sin FECHA_LEGAL_TEXTO_NUEVO: otro día no escribe nada (ningún archivo cambia) y nombra la
             perilla; el mismo día sí corre; con la perilla, otro día escribe
  enlaces    (cuarta vuelta, c; las variantes del revisor) en copias enteras: la capa 51-legal.js enlazada a la de otra copia, index.html con un
             enlace duro, privacy.html enlazado: no escribe nada, ni en la copia ni en el archivo del otro lado
Mutantes: MUTANTE=1 escribe la fecha en español también en inglés (falla diciembre, setiembre y rearmado); MUTANTE=2 deja v8/js/51-legal.js
sin P194, como estaba hasta el 1 dic (falla diciembre, setiembre, rearmado, otra_copia, hoy, candado y enlaces); MUTANTE=3 corre la herramienta sin la regla de la
carpeta «app» (falla otra_copia); MUTANTE=4 sin la regla del día de hoy (falla hoy); MUTANTE=5 sin realpath sobre v8/ ni la regla de cada archivo (falla enlace_v8 y enlaces);
MUTANTE=6 sin el candado (falla candado); MUTANTE=7 sin la regla de cada archivo (falla enlaces).
Las demás corridas de la herramienta llevan FECHA_LEGAL_OTRO_DIA=1 y FECHA_LEGAL_TEXTO_NUEVO=1, porque usan fechas fijas sobre la misma copia.
Uso (desde pruebas/): CHROME=… python3 v8/fechalegal.py   (APPDIR=carpeta de la app). Usa assert; solo Chromium; no comprobado en iPhone.
"""
import datetime, os, re, shutil, subprocess, sys, tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v7116'))
import _c116 as C  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
APP = os.environ.get('APPDIR') or os.path.join(RAIZ, 'app')
HERR = os.path.join(RAIZ, 'herramientas', 'fecha_legal.py')
MUT = os.environ.get('MUTANTE', '')
TMP = tempfile.mkdtemp(prefix='fechalegal-', dir=os.environ.get('TMPDIR'))
COPIA = os.path.join(TMP, 'app')
shutil.copytree(APP, COPIA, ignore=shutil.ignore_patterns('stk'))
shutil.copytree(os.path.join(RAIZ, 'v8'), os.path.join(TMP, 'v8'))
os.makedirs(os.path.join(TMP, 'herramientas')); shutil.copy(os.path.join(RAIZ, 'herramientas', 'armar_v8.py'), os.path.join(TMP, 'herramientas'))
CAPA = os.path.join(TMP, 'v8', 'js', '51-legal.js')
if MUT == '2':
    s = open(CAPA, encoding='utf-8').read(); i = s.index('  const LEGAL_DIA = null;'); j = s.index('\n', s.index('const legalFecha', i)) + 1
    s2 = s[:i] + s[j:]; s2 = s2.replace("${t('lg_ver', { date: legalFecha() })}", "${t('lg_ver', { date: LEGAL_MARCA })}")
    assert s2 != s and 'LEGAL_DIA' not in s2, 'el mutante 2 no aplicó'
    open(CAPA, 'w', encoding='utf-8').write(s2)
if MUT == '1':
    p = os.path.join(COPIA, 'index.html'); s = open(p, encoding='utf-8').read()
    s2 = s.replace("t('date_long', { day: +m[3], month: monthName(+m[2] - 1), year: m[1] })", "(+m[3] + ' de ' + I18N.es.month_names.split(',')[+m[2] - 1] + ' de ' + m[1])")
    assert s2 != s, 'el mutante no aplicó'
    open(p, 'w', encoding='utf-8').write(s2)


def pie(f):
    s = open(os.path.join(COPIA, f), encoding='utf-8').read()
    m = re.search(r'<p class="ver">(.*?)</p>', s)
    return re.sub(r'<[^>]+>', '', m.group(1)) if m else None


async def hoja(b, carpeta, lang):
    ctx, pg, errs = await C.abrir(b, dict(C.estado([], []), lang=lang), lang=lang, carpeta=carpeta)
    await pg.evaluate("()=>{const x=document.createElement('button');x.dataset.action='lg-legal';document.body.appendChild(x);x.click();x.remove()}")
    await C.esperar(pg, 500)
    t = await pg.evaluate("()=>{const e=document.querySelector('.lg-ver');return e?e.textContent.trim():null}")
    await ctx.close()
    return t, errs[:3]


if MUT == '3':
    h = open(HERR, encoding='utf-8').read(); k = "    if os.path.basename(app) != 'app':"
    assert h.count(k) == 1, 'el mutante 3 no aplicó'
    h = h.replace(k, "    if False:"); HERR = os.path.join(TMP, 'herramientas', 'fecha_legal_m3.py'); open(HERR, 'w', encoding='utf-8').write(h)
if MUT in ('4', '5', '6', '7'):
    h = open(HERR, encoding='utf-8').read(); k = {'4': "    if d != hoy and os.environ.get('FECHA_LEGAL_OTRO_DIA') != '1':", '5': "    if os.path.realpath(v8) != v8:",
                                                  '6': "    if otros and os.environ.get('FECHA_LEGAL_TEXTO_NUEVO') != '1':",
                                                  '7': "        if os.path.realpath(p) != p or os.stat(p).st_nlink != 1:"}[MUT]
    assert h.count(k) == 1, f'el mutante {MUT} no aplicó'
    h = h.replace(k, k[:len(k) - len(k.lstrip())] + "if False:")
    if MUT == '5':   # sin ninguna regla de enlaces: desde la cuarta vuelta, c, la regla de cada archivo también ve v8/ enlazado
        k7 = "        if os.path.realpath(p) != p or os.stat(p).st_nlink != 1:"; assert h.count(k7) == 1, 'el mutante 5 no aplicó'; h = h.replace(k7, "        if False:")
    HERR = os.path.join(TMP, 'herramientas', f'fecha_legal_m{MUT}.py'); open(HERR, 'w', encoding='utf-8').write(h)


def poner(dia, carpeta=COPIA, cwd=None, otro_dia=True, nuevo=True):
    env = dict(os.environ); env.pop('FECHA_LEGAL_OTRO_DIA', None); env.pop('FECHA_LEGAL_TEXTO_NUEVO', None)
    if otro_dia: env['FECHA_LEGAL_OTRO_DIA'] = '1'
    if nuevo: env['FECHA_LEGAL_TEXTO_NUEVO'] = '1'
    r = subprocess.run([sys.executable, HERR, dia] + ([carpeta] if carpeta else []), capture_output=True, text=True, cwd=cwd, env=env)
    return r.returncode, (r.stdout + r.stderr).strip()[-300:]


ES_M = 'enero,febrero,marzo,abril,mayo,junio,julio,agosto,setiembre,octubre,noviembre,diciembre'.split(',')
EN_M = 'January,February,March,April,May,June,July,August,September,October,November,December'.split(',')


async def marcada(b):
    # Revisión 3, 1 dic, hallazgo 2: el día de la subida la app de la rama ya trae LEGAL_DIA; entonces la hoja dice la fecha escrita, no «[fecha]»
    m = re.search(r"const LEGAL_DIA = '(\d{4})-(\d{2})-(\d{2})';", open(os.path.join(APP, 'index.html'), encoding='utf-8').read())
    q_es, q_en = (f'{int(m[3])} de {ES_M[int(m[2]) - 1]} de {m[1]}', f'{EN_M[int(m[2]) - 1]} {int(m[3])}, {m[1]}') if m else ('[fecha]', '[fecha]')
    es, e1 = await hoja(b, APP, 'es'); en, e2 = await hoja(b, APP, 'en')
    return {'es': es, 'en': en, 'legal_dia': m[0] if m else None, 'ok_control_es': es == f'Versión del {q_es}', 'ok_control_en': en == f'Version of {q_en}', 'errores': e1 + e2}


def caso(dia, es_txt, en_txt):
    async def fn(b):
        code, out = poner(dia)
        es, e1 = await hoja(b, COPIA, 'es'); en, e2 = await hoja(b, COPIA, 'en')
        pies = {f: pie(f) for f in ('privacidad.html', 'terminos.html', 'privacy.html', 'terms.html')}
        return {'herramienta': [code, out], 'hoja_es': es, 'hoja_en': en, 'pies': pies,
                'ok_herramienta': code == 0,
                'ok_hoja_es': es == f'Versión del {es_txt}', 'ok_hoja_en': en == f'Version of {en_txt}',
                'ok_paginas_es': pies['privacidad.html'] == pies['terminos.html'] == f'Versión del {es_txt}',
                'ok_paginas_en': pies['privacy.html'] == pies['terms.html'] == f'Version of {en_txt}',
                'ok_sin_marca': not any('[fecha]' in (v or '') or '[date]' in (v or '') for v in list(pies.values()) + [es, en]),
                'errores': e1 + e2}
    return fn


def armar(*a):
    r = subprocess.run([sys.executable, os.path.join(TMP, 'herramientas', 'armar_v8.py'), *a], capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()[-200:]


async def rearmado(b):
    c1 = armar('--comprobar')
    raiz = poner('2026-10-20', None, TMP)  # el día de la subida: sin carpeta, desde la raíz (hallazgo 8)
    p = os.path.join(COPIA, 'index.html'); s = open(p, encoding='utf-8').read(); i = s.index('/*v8:js:inicio*/') + len('/*v8:js:inicio*/'); j = s.index('/*v8:js:fin*/')
    open(p, 'w', encoding='utf-8').write(s[:i] + s[j:])  # capa vacía: el armado tiene que escribirla de verdad desde v8/js
    vacia = armar('--comprobar'); c2 = armar(); c3 = armar('--comprobar')
    es, e1 = await hoja(b, COPIA, 'es'); en, e1b = await hoja(b, COPIA, 'en'); e1 = e1 + e1b
    capa = open(CAPA, encoding='utf-8').read().count("const LEGAL_DIA = '2026-10-20';")
    app_dia = open(p, encoding='utf-8').read().count("const LEGAL_DIA = '2026-10-20';")
    # hallazgo 4: un pie que no calza (terms.html a mano) y la herramienta no escribe nada
    p = os.path.join(COPIA, 'terms.html'); t0 = open(p, encoding='utf-8').read()
    open(p, 'w', encoding='utf-8').write(re.sub(r'<p class="ver">[^<]*</p>', '<p class="ver">Version: hecha a mano</p>', t0, count=1))
    antes = {f: open(os.path.join(COPIA, f), encoding='utf-8').read() for f in ('index.html', 'privacidad.html', 'terminos.html', 'privacy.html')}
    antes_capa = open(CAPA, encoding='utf-8').read()
    code, out = poner('2026-12-04')
    igual = all(open(os.path.join(COPIA, f), encoding='utf-8').read() == v for f, v in antes.items()) and open(CAPA, encoding='utf-8').read() == antes_capa
    open(p, 'w', encoding='utf-8').write(t0)
    code2, out2 = poner('2026-02-30')
    return {'comprobar_antes': c1, 'desde_la_raiz': raiz, 'con_capa_vacia': vacia, 'armar': c2, 'comprobar_despues': c3, 'hoja_es': es, 'hoja_en': en,
            'capa_con_fecha': capa, 'app_con_fecha': app_dia, 'pie_malo': [code, out], 'fecha_mala': [code2, out2],
            'ok_comprobar_antes': c1[0] == 0, 'ok_desde_la_raiz': raiz[0] == 0, 'ok_capa_vacia_se_nota': vacia[0] != 0, 'ok_armar': c2[0] == 0 and c3[0] == 0,
            'ok_hoja_sigue': es == 'Versión del 20 de octubre de 2026' and en == 'Version of October 20, 2026', 'ok_capa': capa == 1 and app_dia == 1,
            'ok_pie_malo_no_escribe': code != 0 and igual and 'No escribí nada' in out,
            'ok_fecha_mala': code2 != 0 and 'no es una fecha que exista' in out2 and 'Traceback' not in out2,
            'errores': e1}


async def otra_copia(b):
    otra = os.path.join(TMP, 'app-prueba'); shutil.copytree(COPIA, otra)
    fs = lambda c: {f: open(os.path.join(c, f), encoding='utf-8').read() for f in ('index.html', 'privacidad.html', 'terminos.html', 'privacy.html', 'terms.html')}
    antes, antes_otra, antes_capa = fs(COPIA), fs(otra), open(CAPA, encoding='utf-8').read()
    code, out = poner('2026-11-11', otra)
    igual = fs(COPIA) == antes and fs(otra) == antes_otra and open(CAPA, encoding='utf-8').read() == antes_capa
    enl = os.path.join(TMP, 'app-enlace'); os.symlink(COPIA, enl)
    code2, out2 = poner('2026-11-12', enl); c = armar('--comprobar')
    dia = open(os.path.join(COPIA, 'index.html'), encoding='utf-8').read().count("const LEGAL_DIA = '2026-11-12';") + open(CAPA, encoding='utf-8').read().count("const LEGAL_DIA = '2026-11-12';")
    es, e1 = await hoja(b, COPIA, 'es')
    return {'copia': [code, out], 'enlace': [code2, out2], 'comprobar': c, 'hoja_es': es,
            'ok_copia_no_escribe': code != 0 and igual and 'No escribí nada' in out, 'ok_enlace': code2 == 0 and dia == 2 and c[0] == 0,
            'ok_hoja': es == 'Versión del 12 de noviembre de 2026', 'errores': e1}


def _fs(c):
    return {f: open(os.path.join(c, f), encoding='utf-8').read() for f in ('index.html', 'privacidad.html', 'terminos.html', 'privacy.html', 'terms.html')}


async def hoy(b):
    h = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-6))).date(); ayer = h - datetime.timedelta(days=1)
    antes, antes_capa = _fs(COPIA), open(CAPA, encoding='utf-8').read()
    c1, o1 = poner(ayer.isoformat(), otro_dia=False); c2, o2 = poner('0001-01-01', otro_dia=False)
    igual = _fs(COPIA) == antes and open(CAPA, encoding='utf-8').read() == antes_capa
    c3, o3 = poner(h.isoformat(), otro_dia=False)
    puesto = open(os.path.join(COPIA, 'index.html'), encoding='utf-8').read().count(f"const LEGAL_DIA = '{h.isoformat()}';") + open(CAPA, encoding='utf-8').read().count(f"const LEGAL_DIA = '{h.isoformat()}';")
    return {'hoy_cr': h.isoformat(), 'ayer': [c1, o1], 'anio_0001': [c2, o2], 'hoy': [c3, o3],
            'ok_ayer_no_escribe': c1 != 0 and 'No escribí nada' in o1, 'ok_0001_no_escribe': c2 != 0 and 'No escribí nada' in o2, 'ok_nada_cambio': igual,
            'ok_hoy_escribe': c3 == 0 and puesto == 2, 'ok_lista_del_dia': c3 == 0 and 'subida_fecha.py' in o3 and 'terms-en.cjs' in o3}


async def enlace_v8(b):
    z = os.path.join(TMP, 'z'); otra_v8 = os.path.join(TMP, 'v8-otra'); shutil.copytree(os.path.join(TMP, 'v8'), otra_v8)
    shutil.copytree(COPIA, os.path.join(z, 'app')); os.symlink(otra_v8, os.path.join(z, 'v8'))
    capa_otra = os.path.join(otra_v8, 'js', '51-legal.js'); antes, antes_capa = _fs(os.path.join(z, 'app')), open(capa_otra, encoding='utf-8').read()
    code, out = poner('2026-11-13', os.path.join(z, 'app'))
    igual = _fs(os.path.join(z, 'app')) == antes and open(capa_otra, encoding='utf-8').read() == antes_capa
    return {'herramienta': [code, out], 'ok_no_escribe': code != 0 and 'No escribí nada' in out, 'ok_nada_cambio': igual}


async def candado(b):
    poner('2026-11-20')   # la fecha puesta, como el día de la subida
    antes, antes_capa = _fs(COPIA), open(CAPA, encoding='utf-8').read()
    c1, o1 = poner('2026-11-27', nuevo=False)
    igual = _fs(COPIA) == antes and open(CAPA, encoding='utf-8').read() == antes_capa
    c2, o2 = poner('2026-11-20', nuevo=False)
    c3, o3 = poner('2026-11-27')
    puesto = open(os.path.join(COPIA, 'index.html'), encoding='utf-8').read().count("const LEGAL_DIA = '2026-11-27';") + open(CAPA, encoding='utf-8').read().count("const LEGAL_DIA = '2026-11-27';")
    return {'otro_dia': [c1, o1], 'mismo_dia': [c2, o2], 'con_perilla': [c3, o3],
            'ok_otro_dia_no_escribe': c1 != 0 and 'No escribí nada' in o1 and 'FECHA_LEGAL_TEXTO_NUEVO=1' in o1, 'ok_nada_cambio': igual,
            'ok_mismo_dia_corre': c2 == 0, 'ok_con_perilla_escribe': c3 == 0 and puesto == 2}


async def enlaces(b):
    R = {}
    def copia(nombre):
        z = os.path.join(TMP, 'enl-' + nombre); shutil.copytree(COPIA, os.path.join(z, 'app')); shutil.copytree(os.path.join(TMP, 'v8'), os.path.join(z, 'v8')); return z
    otra = copia('otra')   # el otro lado de cada enlace
    for nombre, rel in (('capa_enlazada', os.path.join('v8', 'js', '51-legal.js')), ('index_enlace_duro', os.path.join('app', 'index.html')), ('privacy_enlazado', os.path.join('app', 'privacy.html'))):
        z = copia(nombre); p = os.path.join(z, rel); os.unlink(p)
        (os.link if nombre == 'index_enlace_duro' else os.symlink)(os.path.join(otra, rel), p)
        fs = lambda: {**_fs(os.path.join(z, 'app')), 'capa': open(os.path.join(z, 'v8', 'js', '51-legal.js'), encoding='utf-8').read(),
                      'otra': _fs(os.path.join(otra, 'app')), 'otra_capa': open(os.path.join(otra, 'v8', 'js', '51-legal.js'), encoding='utf-8').read()}
        antes = fs(); code, out = poner('2026-11-14', os.path.join(z, 'app'))
        R[nombre] = [code, out]
        R[f'ok_{nombre}_no_escribe'] = code != 0 and 'No escribí nada' in out and fs() == antes
    return R


if __name__ == '__main__':
    try:
        C.correr([('marcada', marcada), ('diciembre', caso('2026-12-04', '4 de diciembre de 2026', 'December 4, 2026')),
                  ('setiembre', caso('2026-09-15', '15 de setiembre de 2026', 'September 15, 2026')),
                  ('rearmado', rearmado), ('otra_copia', otra_copia), ('hoy', hoy), ('enlace_v8', enlace_v8), ('candado', candado), ('enlaces', enlaces)], 'fechalegal')
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
