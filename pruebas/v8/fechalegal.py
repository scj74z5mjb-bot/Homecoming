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
sin P194, como estaba hasta el 1 dic (falla diciembre, setiembre, rearmado, otra_copia, hoy, candado y pies; desde la quinta vuelta no enlaces); MUTANTE=3 corre la herramienta sin la regla de la
carpeta «app» (falla otra_copia); MUTANTE=4 sin la regla del día de hoy (falla hoy); MUTANTE=5 sin realpath sobre v8/ ni la regla de cada archivo (falla enlace_v8 y enlaces);
MUTANTE=6 sin el candado (falla candado); MUTANTE=7 sin la regla de cada archivo (falla enlaces).
Quinta vuelta (Revisión 3, 2 dic 06:07Z, revision/2026-12-02-p194-cuarta/): pies (los dos LEGAL_DIA en null y los pies con fecha: no escribe), perilla
(«true», «0», «yes», « 1» no abren el candado), lista (correr_todas.py marca subida_fecha.py «ver» sin DIA_DE_SUBIDA=1) y, en candado, el mensaje de
medianoche. MUTANTE=8 (el candado sin los pies) falla pies; MUTANTE=9 (la perilla con cualquier valor) falla perilla; MUTANTE=10 (correr_todas sin la
regla) falla lista.
Sexta vuelta (Revisión 3, 2 dic 07:07Z, revision/2026-12-02-p194-quinta/): medianoche, en un repo de git con los seis archivos sin commit, con
`git add` y con commit, y un cambio sin commit en app/sw.js: se sigue el mensaje del candado y quedan la fecha de hoy y el cambio de sw.js. Con el
mensaje de la quinta vuelta (`git checkout -- app v8`) falla: sin commit pierde sw.js y con `git add` queda la fecha de ayer.
Séptima vuelta (Revisión 3, 2 dic 07:29Z, revision/2026-12-02-p194-sexta/): cuatro estados (sin commit, `git add`, commit y el día de la subida, con
la copia ya fechada), «ayer» corre con FECHA_LEGAL_TEXTO_NUEVO=1 como ese día; del mensaje se sacan el comando y la lista de `git add … y git commit`
(tienen que ser los seis archivos) y se corren tal cual desde la raíz; la fecha de hoy tiene que quedar en la carpeta y en HEAD (2 LEGAL_DIA y 4 pies),
y sw.js con su cambio y fuera del commit. Falla con la herramienta de 741f3b43 (15 claves) y de bad67a81 (19), y con 5 mutantes del mensaje (sin
FECHA_LEGAL_TEXTO_NUEVO=1, sin app/terms.html en el git add, sin git commit, con git checkout antes, con otra forma del comando).
Octava vuelta (Revisión 3 y su revisor, 2 dic 08:06Z, revision/2026-12-02-p194-septima/, H1 y H4): en hoy, la lista del final en su orden (commit de
los seis, el caché en CACHE_HOY, app/sw.js y APP_V con u4_contanos y su commit, y al final el clon de HEAD con DIA_DE_SUBIDA=1 v8/subida_fecha.py);
head, en un repo con la fecha de ayer en HEAD y la de hoy en la carpeta, sigue el clon y subida_fecha del mensaje: sin el commit falla, con el commit
del mensaje pasa (lo publicado se mide). En medianoche, git clone se permite.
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
if MUT in ('8', '9'):   # quinta vuelta: 8, el candado sin los pies; 9, la perilla abre con cualquier valor
    h = open(HERR, encoding='utf-8').read()
    k, n = {'8': ("            puestos.update(fecha_del_pie(s))", "            pass"),
            '9': ("    if otros and os.environ.get('FECHA_LEGAL_TEXTO_NUEVO') != '1':", "    if otros and not os.environ.get('FECHA_LEGAL_TEXTO_NUEVO'):")}[MUT]
    assert h.count(k) == 1, f'el mutante {MUT} no aplicó'
    HERR = os.path.join(TMP, 'herramientas', f'fecha_legal_m{MUT}.py'); open(HERR, 'w', encoding='utf-8').write(h.replace(k, n))
if MUT in ('4', '5', '6', '7'):
    h = open(HERR, encoding='utf-8').read(); k = {'4': "    if d != hoy and os.environ.get('FECHA_LEGAL_OTRO_DIA') != '1':", '5': "    if os.path.realpath(v8) != v8:",
                                                  '6': "    if otros and os.environ.get('FECHA_LEGAL_TEXTO_NUEVO') != '1':",
                                                  '7': "        if os.path.realpath(p) != p or os.stat(p).st_nlink != 1:"}[MUT]
    assert h.count(k) == 1, f'el mutante {MUT} no aplicó'
    h = h.replace(k, k[:len(k) - len(k.lstrip())] + "if False:")
    if MUT == '5':   # sin ninguna regla de enlaces: desde la cuarta vuelta, c, la regla de cada archivo también ve v8/ enlazado
        k7 = "        if os.path.realpath(p) != p or os.stat(p).st_nlink != 1:"; assert h.count(k7) == 1, 'el mutante 5 no aplicó'; h = h.replace(k7, "        if False:")
    HERR = os.path.join(TMP, 'herramientas', f'fecha_legal_m{MUT}.py'); open(HERR, 'w', encoding='utf-8').write(h)


def poner(dia, carpeta=COPIA, cwd=None, otro_dia=True, nuevo=True, valor='1'):
    env = dict(os.environ); env.pop('FECHA_LEGAL_OTRO_DIA', None); env.pop('FECHA_LEGAL_TEXTO_NUEVO', None)
    if otro_dia: env['FECHA_LEGAL_OTRO_DIA'] = '1'
    if nuevo: env['FECHA_LEGAL_TEXTO_NUEVO'] = valor
    r = subprocess.run([sys.executable, HERR, dia] + ([carpeta] if carpeta else []), capture_output=True, text=True, cwd=cwd, env=env)
    return r.returncode, (r.stdout + r.stderr).strip()[-1500:]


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
            'ok_hoy_escribe': c3 == 0 and puesto == 2, 'ok_lista_del_dia': c3 == 0 and 'subida_fecha.py' in o3 and 'terms-en.cjs' in o3,
            # octava vuelta (Revisión 3, 2 dic 08:06Z, H1 y H4): lista, commit de los seis, el caché en sus tres lugares con u4_contanos y su commit, y al final el clon de HEAD
            'ok_lista_en_orden': c3 == 0 and _orden(o3, ['armar_v8.py --comprobar', 'git add app/index.html v8/js/51-legal.js', 'git commit', 'pruebas/cache_hoy.py', 'APP_V',
                                                          'v7112/u4_contanos.py', 'Desde la raíz: git add pruebas/cache_hoy.py app/sw.js app/index.html y git commit',
                                                          '/herramientas/ultimo_paso.py']),   # novena vuelta (K339): el último tramo es el guion
            'ok_caché_en_tres_lugares': c3 == 0 and all(x in o3 for x in ('CACHE_HOY', 'app/sw.js', 'APP_V'))}


def _orden(texto, pasos):
    """Cada paso aparece en el texto después del anterior (la primera vez desde donde terminó el anterior)."""
    i = 0
    for x in pasos:
        j = texto.find(x, i)
        if j < 0: return False
        i = j + len(x)
    return True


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
            'ok_mismo_dia_corre': c2 == 0, 'ok_con_perilla_escribe': c3 == 0 and puesto == 2,
            # quinta vuelta, b: el mensaje dice qué hacer si pasó la medianoche y no dice «salió la beta»
            'ok_mensaje_medianoche': 'medianoche' in o1 and 'salió la beta' not in o1}   # la receta la mide el caso medianoche (sexta vuelta)


async def pies(b):
    """Quinta vuelta, a: los dos LEGAL_DIA vuelven a null (una unión de ramas vieja) y las cuatro páginas siguen con su fecha: no escribe nada."""
    poner('2026-11-21')
    for f in (os.path.join(COPIA, 'index.html'), CAPA):
        t = open(f, encoding='utf-8').read(); open(f, 'w', encoding='utf-8').write(t.replace("const LEGAL_DIA = '2026-11-21';", 'const LEGAL_DIA = null;'))
    antes, antes_capa = _fs(COPIA), open(CAPA, encoding='utf-8').read()
    c1, o1 = poner('2026-11-28', nuevo=False)
    igual = _fs(COPIA) == antes and open(CAPA, encoding='utf-8').read() == antes_capa
    c2, o2 = poner('2026-11-28')   # con la perilla sí (texto nuevo de la política)
    return {'sin_perilla': [c1, o1], 'con_perilla': [c2, o2], 'pies_antes': {f: v.count('21 de noviembre de 2026') + v.count('November 21, 2026') for f, v in antes.items()},
            'ok_no_escribe': c1 != 0 and 'No escribí nada' in o1 and '2026-11-21' in o1, 'ok_nada_cambio': igual, 'ok_con_perilla_escribe': c2 == 0}


async def perilla(b):
    """Quinta vuelta, d: la perilla del candado abre solo con «1»."""
    poner('2026-11-22'); R = {}
    antes, antes_capa = _fs(COPIA), open(CAPA, encoding='utf-8').read()
    for v in ('true', '0', 'yes', ' 1'):
        c, o = poner('2026-11-29', valor=v); R[repr(v)] = [c, o[-120:]]
        R[f'ok_{v.strip() or "espacio"}_no_abre'] = c != 0 and 'No escribí nada' in o
    R['ok_nada_cambio'] = _fs(COPIA) == antes and open(CAPA, encoding='utf-8').read() == antes_capa
    return R


async def lista(b):
    """Quinta vuelta, c: correr_todas.py marca v8/subida_fecha.py «ver» si corre sin DIA_DE_SUBIDA=1, y «pasa» con la perilla (subprocess falso que da 16 de 16)."""
    import types
    src = open(os.path.join(RAIZ, 'pruebas', 'correr_todas.py'), encoding='utf-8').read()
    if MUT == '10':
        k = "    if nombre == 'v8/subida_fecha.py' and env.get('DIA_DE_SUBIDA') != '1' and estado == 'pasa':"
        assert src.count(k) == 1, 'el mutante 10 no aplicó'; src = src.replace(k, '    if False:')
    m = types.ModuleType('correr_todas_p'); m.__file__ = os.path.join(RAIZ, 'pruebas', 'correr_todas.py')
    exec(compile(src.replace("if __name__ == '__main__':", 'if False:'), m.__file__, 'exec'), m.__dict__)
    class Falso:
        returncode = 0
    def run(args, cwd=None, env=None, stdout=None, stderr=None, timeout=None):
        stdout.write(f'subida_fecha: 16 de 16 (DIA_DE_SUBIDA={env.get("DIA_DE_SUBIDA")})\n'); return Falso()
    m.subprocess = types.SimpleNamespace(run=run, TimeoutExpired=subprocess.TimeoutExpired, STDOUT=subprocess.STDOUT)
    sal = os.path.join(TMP, 'lista'); os.makedirs(sal, exist_ok=True); viejo = os.environ.pop('DIA_DE_SUBIDA', None)
    try:
        r0 = m.correr(('v8/subida_fecha.py', {}), sal, 60)
        os.environ['DIA_DE_SUBIDA'] = '1'; r1 = m.correr(('v8/subida_fecha.py', {}), sal, 60)
        os.environ.pop('DIA_DE_SUBIDA'); r2 = m.correr(('v8/k287.py', {}), sal, 60)
    finally:
        os.environ.pop('DIA_DE_SUBIDA', None)
        if viejo is not None: os.environ['DIA_DE_SUBIDA'] = viejo
    return {'sin_perilla': r0['estado'], 'con_perilla': r1['estado'], 'otra_prueba': r2['estado'],
            'ok_sin_perilla_ver': r0['estado'] == 'ver', 'ok_con_perilla_pasa': r1['estado'] == 'pasa', 'ok_otra_prueba_pasa': r2['estado'] == 'pasa'}


SEIS = ('app/index.html', 'v8/js/51-legal.js', 'app/privacidad.html', 'app/terminos.html', 'app/privacy.html', 'app/terms.html')


async def medianoche(b):
    """Sexta y séptima vuelta (Revisión 3 y su revisor, 2 dic 07:07Z y 07:29Z; revision/2026-12-02-p194-quinta/ y -sexta/): la herramienta corrió ayer
    (antes de las 12) y ya es hoy. En un repo de git de verdad, con los seis archivos sin commit, con `git add` y con commit, y un cambio del día sin
    commit en app/sw.js, se SIGUE el mensaje del candado: se sacan de él el comando de la herramienta y el `git add … y git commit`, y se corren tal
    cual desde la raíz. Tiene que quedar la fecha de hoy en la carpeta y en HEAD (los seis archivos), y el cambio de sw.js en la carpeta y fuera del
    commit. El mensaje del final dice la misma receta y ninguno nombra otro comando de git (solo «No uses git checkout»). Cuarto estado, dia_de_subida
    (H1 del revisor): la copia ya trae la fecha de hoy, como la rama ese día; la corrida de «ayer» lleva la perilla y el caso pasa igual."""
    R = {}
    hoy = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=6)).date(); ayer = hoy - datetime.timedelta(days=1)
    CMD = re.compile(r'(FECHA_LEGAL_TEXTO_NUEVO=1) python3 (herramientas/fecha_legal\.py) AAAA-MM-DD')
    ADD = re.compile(r'git add ((?:[\w./-]+ )+)y git commit')
    for estado in ('sin_commit', 'git_add', 'commit', 'dia_de_subida'):
        z = os.path.join(TMP, 'mn-' + estado)
        shutil.copytree(APP, os.path.join(z, 'app'), ignore=shutil.ignore_patterns('stk')); shutil.copytree(os.path.join(RAIZ, 'v8'), os.path.join(z, 'v8'))
        os.makedirs(os.path.join(z, 'herramientas')); shutil.copy(HERR, os.path.join(z, 'herramientas', 'fecha_legal.py'))
        g = lambda *a: subprocess.run(['git', '-c', 'user.name=prueba', '-c', 'user.email=prueba@ejemplo', *a], cwd=z, capture_output=True, text=True)
        if estado == 'dia_de_subida': poner(hoy.isoformat(), os.path.join(z, 'app'), otro_dia=False, nuevo=False)   # la rama ese día ya trae la fecha de hoy
        g('init', '-q'); g('add', 'app', 'v8', 'herramientas'); g('commit', '-q', '-m', 'base')
        c0, o0 = poner(ayer.isoformat(), os.path.join(z, 'app'))   # ayer, antes de las 12 (por eso las dos perillas: otro día y, si ya hay fecha, texto nuevo)
        if estado == 'git_add': g('add', *SEIS)
        if estado == 'commit': g('add', *SEIS); g('commit', '-q', '-m', 'fecha')
        sw = os.path.join(z, 'app', 'sw.js'); open(sw, 'a', encoding='utf-8').write('\n// cambio del día sin commit\n')
        c1, o1 = poner(hoy.isoformat(), None, cwd=z, otro_dia=False, nuevo=False)   # el candado, desde la raíz
        m, a = CMD.search(o1), ADD.search(o1)
        c2 = o2 = None
        if m:   # el comando del mensaje, tal cual, con el día nuevo en lugar de AAAA-MM-DD
            env = dict(os.environ); env.pop('FECHA_LEGAL_OTRO_DIA', None); env.pop('FECHA_LEGAL_TEXTO_NUEVO', None); k, v = m.group(1).split('=')
            env[k] = v; r = subprocess.run([sys.executable, m.group(2), hoy.isoformat()], cwd=z, capture_output=True, text=True, env=env)
            c2, o2 = r.returncode, (r.stdout + r.stderr).strip()
        if a:
            g('add', *a.group(1).split()); g('commit', '-q', '-m', 'la fecha de hoy')
        k = f"const LEGAL_DIA = '{hoy.isoformat()}';"
        carpeta = sum(open(os.path.join(z, f), encoding='utf-8').read().count(k) for f in SEIS[:2])
        head = sum(g('show', 'HEAD:' + f).stdout.count(k) for f in SEIS[:2])
        pies_head = sum(g('show', 'HEAD:' + f).stdout.count(t) for f, t in zip(SEIS[2:], (f'{hoy.day} de {ES_M[hoy.month - 1]} de {hoy.year}',) * 2 + (f'{EN_M[hoy.month - 1]} {hoy.day}, {hoy.year}',) * 2))
        sw_carpeta = 'cambio del día sin commit' in open(sw, encoding='utf-8').read()
        sw_fuera = 'cambio del día sin commit' not in g('show', 'HEAD:app/sw.js').stdout
        otros_git = sorted(set(re.findall(r'git [a-z]+', (o1 or '') + (o2 or ''))) - {'git add', 'git commit', 'git checkout', 'git clone'})   # git clone: el último paso de la octava vuelta, en una carpeta nueva
        R[estado] = {'ayer': [c0, o0[-160:]], 'candado': [c1, o1[-900:]], 'receta': [c2, (o2 or '')[-300:]], 'add': a.group(1) if a else None,
                     'legal_dia_carpeta': carpeta, 'legal_dia_head': head, 'pies_head': pies_head, 'sw_carpeta': sw_carpeta, 'sw_fuera_del_commit': sw_fuera}
        R[f'ok_{estado}_ayer_escribio'] = c0 == 0
        R[f'ok_{estado}_candado_no_escribe'] = c1 != 0 and 'No escribí nada' in o1
        R[f'ok_{estado}_mensaje_con_comando_y_commit'] = bool(m) and bool(a) and sorted(a.group(1).split()) == sorted(SEIS)
        R[f'ok_{estado}_final_dice_lo_mismo'] = bool(o2) and m is not None and a is not None and m.group(0) in o2 and a.group(0) in o2
        R[f'ok_{estado}_sin_otro_git'] = not otros_git and 'git checkout --' not in (o1 + (o2 or '')) and 'git restore' not in o1 and 'git stash' not in o1
        R[f'ok_{estado}_fecha_de_hoy_carpeta'] = c2 == 0 and carpeta == 2
        R[f'ok_{estado}_fecha_de_hoy_en_head'] = head == 2 and pies_head == 4
        R[f'ok_{estado}_sw_queda_y_fuera_del_commit'] = sw_carpeta and sw_fuera
        shutil.rmtree(z, ignore_errors=True)
    return R


async def head(b):
    """Novena vuelta (K339; Revisión 3 y su revisor, 2 dic 09:27Z, revision/2026-12-02-p194-octava/): el último tramo es herramientas/ultimo_paso.py.
    En un repo de git con un origin propio (beta-prueba = lo publicado, con la fecha de ayer y el caché de hoy), del mensaje del final sale la ruta
    del guion y se corre tal cual desde pruebas/ (no desde la raíz) y con APPDIR apuntando a la carpeta de trabajo (A1 del revisor). Tiene que fallar
    con la fecha sin commit, sin cambiar el caché, con el caché solo en sw.js, con el caché sin commit (H1 y H2 de la octava) y con un archivo nuevo
    sin commit; y pasar con los dos commits, dos veces seguidas (H3: carpeta nueva cada vez), sin dejar clones."""
    R = {}
    hoy = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=6)).date(); ayer = hoy - datetime.timedelta(days=1)
    GUION = re.compile(r'python3 (\S+/herramientas/ultimo_paso\.py)')
    ADD = re.compile(r'git add ((?:[\w./-]+ )+)y git commit')
    z, zo, tz = os.path.join(TMP, 'head'), os.path.join(TMP, 'head-origin.git'), os.path.join(TMP, 'head-tmp')
    shutil.copytree(APP, os.path.join(z, 'app')); shutil.copytree(os.path.join(RAIZ, 'v8'), os.path.join(z, 'v8'))
    for x in ('herramientas', os.path.join('pruebas', 'v8'), os.path.join('pruebas', 'v7116')): os.makedirs(os.path.join(z, x))
    shutil.copy(HERR, os.path.join(z, 'herramientas', 'fecha_legal.py'))
    for x in (os.path.join('herramientas', 'armar_v8.py'), os.path.join('herramientas', 'ultimo_paso.py'), os.path.join('pruebas', 'v8', 'subida_fecha.py'),
              os.path.join('pruebas', 'v7116', '_c116.py'), os.path.join('pruebas', 'cache_hoy.py')):
        if os.path.isfile(os.path.join(RAIZ, x)): shutil.copy(os.path.join(RAIZ, x), os.path.join(z, x))
    os.makedirs(tz)
    g = lambda *a: subprocess.run(['git', '-c', 'user.name=prueba', '-c', 'user.email=prueba@ejemplo', *a], cwd=z, capture_output=True, text=True)
    c0, _ = poner(ayer.isoformat(), os.path.join(z, 'app'))   # lo publicado: la fecha de ayer y el caché de hoy
    g('init', '-q'); g('add', '.'); g('commit', '-q', '-m', 'publicada')
    subprocess.run(['git', 'init', '-q', '--bare', zo], capture_output=True); g('remote', 'add', 'origin', zo); g('push', '-q', 'origin', 'HEAD:beta-prueba')
    c1, o1 = poner(hoy.isoformat(), None, cwd=z, otro_dia=False, nuevo=True)   # el día de la subida: la herramienta desde la raíz
    m, a = GUION.search(o1), ADD.search(o1)
    def paso(nombre):
        if not m: return None, 'el mensaje no nombra herramientas/ultimo_paso.py'
        env = dict(os.environ); env['APPDIR'] = os.path.join(z, 'app'); env['TMPDIR'] = tz; env.pop('PUBLICADA', None); env.pop('DIA_DE_SUBIDA', None)
        r = subprocess.run([sys.executable, m.group(1)], cwd=os.path.join(z, 'pruebas'), capture_output=True, text=True, env=env)   # desde pruebas/, tal cual
        o = (r.stdout + r.stderr).strip(); R['info'][nombre] = [r.returncode, o[-500:]]; return r.returncode, o
    def cache(nombre, tres=True):
        for f, viejo, nuevo in (('app/sw.js', "const CACHE='", "const CACHE='"), ('pruebas/cache_hoy.py', "CACHE_HOY = '", "CACHE_HOY = '"), ('app/index.html', "const APP_V='", "const APP_V='")):
            if not tres and f != 'app/sw.js': continue
            p = os.path.join(z, f); t = open(p, encoding='utf-8').read()
            t = re.sub(re.escape(viejo) + r"(homecoming-v)?[^']+'", lambda k: viejo + (k.group(1) or '') + nombre + "'", t, count=1)
            open(p, 'w', encoding='utf-8').write(t)
    R['info'] = {'ayer': c0, 'hoy': c1, 'guion': m.group(1) if m else None}
    R['ok_mensaje_nombra_el_guion_con_su_ruta'] = c0 == 0 and c1 == 0 and bool(m) and bool(a) and os.path.isabs(m.group(1)) if m else False
    r1, o1b = paso('fecha_sin_commit')
    R['ok_fecha_sin_commit_falla'] = r1 not in (None, 0) and 'git status' in o1b
    g('add', *(a.group(1).split() if a else SEIS)); g('commit', '-q', '-m', 'la fecha de hoy')
    r2, o2 = paso('cache_sin_cambiar')
    R['ok_cache_sin_cambiar_falla'] = r2 not in (None, 0) and 'mismo de lo publicado' in o2
    cache('8.0-prueba9', tres=False); g('add', 'app/sw.js'); g('commit', '-q', '-m', 'solo sw')
    r3, o3 = paso('cache_solo_sw')
    R['ok_cache_solo_sw_falla'] = r3 not in (None, 0) and 'tres lugares' in o3
    cache('8.0-prueba9')
    r4, o4 = paso('cache_sin_commit')
    R['ok_cache_sin_commit_falla'] = r4 not in (None, 0) and 'git status' in o4
    g('add', 'pruebas/cache_hoy.py', 'app/sw.js', 'app/index.html'); g('commit', '-q', '-m', 'el caché')
    nuevo = os.path.join(z, 'app', 'a_medias.html'); open(nuevo, 'w').write('<p>a medias</p>')
    r5, o5 = paso('archivo_nuevo_sin_commit')
    R['ok_archivo_nuevo_sin_commit_falla'] = r5 not in (None, 0) and 'a_medias.html' in o5
    os.unlink(nuevo)
    r6, o6 = paso('todo'); r7, o7 = paso('todo_otra_vez')
    R['ok_todo_pasa_dos_veces'] = r6 == 0 and r7 == 0 and 'ultimo_paso:' in o6
    R['info']['quedan_en_tmp'] = sorted(os.listdir(tz)); R['ok_sin_clones_que_queden'] = not [x for x in os.listdir(tz) if x.startswith('ultimo-paso-')]   # lo de subida_fecha no cuenta
    shutil.rmtree(z, ignore_errors=True); shutil.rmtree(zo, ignore_errors=True); shutil.rmtree(tz, ignore_errors=True)
    return R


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
                  ('rearmado', rearmado), ('otra_copia', otra_copia), ('hoy', hoy), ('enlace_v8', enlace_v8), ('candado', candado), ('enlaces', enlaces),
                  ('pies', pies), ('perilla', perilla), ('lista', lista), ('medianoche', medianoche), ('head', head)], 'fechalegal')
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
