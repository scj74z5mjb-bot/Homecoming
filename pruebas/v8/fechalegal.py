"""P194 (Wil 23 nov 20:53:12Z, «La del día que sale la beta»; spec 6v8.10, lg_ver): la fecha de la política y los términos, escrita según el idioma.
herramientas/fecha_legal.py se corre en una copia de la app (nunca en app/):
  marcada    la app de la rama, sin fecha: la hoja «Privacidad y términos» dice «Versión del [fecha]» y «Version of [fecha]», como hasta hoy (control);
             si la rama ya trae LEGAL_DIA (el día de la subida), la fecha escrita según el idioma (Revisión 3, 1 dic, hallazgo 2)
  diciembre  fecha_legal.py 2026-12-04: la hoja «Versión del 4 de diciembre de 2026» / «Version of December 4, 2026»; privacidad.html y
             terminos.html «Versión del 4 de diciembre de 2026»; privacy.html y terms.html «Version of December 4, 2026»; sin «[fecha]» ni «[date]»
  setiembre  otra vez sobre la misma copia, 2026-09-15: «15 de setiembre de 2026» / «September 15, 2026» (se puede correr de nuevo)
  rearmado   (Revisión 3, 1 dic, hallazgo 1) la copia lleva también v8/ y herramientas/armar_v8.py: después de la herramienta,
             `armar_v8.py --comprobar` da 0 (la fecha quedó en v8/js/51-legal.js igual que en index.html), rearmar la capa da 0 y la
             hoja sigue con «15 de setiembre de 2026»; y con un pie que no calza la herramienta no escribe ningún archivo (hallazgo 4)
Mutantes: MUTANTE=1 escribe la fecha en español también en inglés (hace fallar diciembre y setiembre); MUTANTE=2 deja
v8/js/51-legal.js sin P194, como estaba hasta el 1 dic (hace fallar rearmado).
Uso (desde pruebas/): CHROME=… python3 v8/fechalegal.py   (APPDIR=carpeta de la app). Usa assert; solo Chromium; no comprobado en iPhone.
"""
import os, re, shutil, subprocess, sys, tempfile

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
    s2 = s[:i] + s[j:]; s2 = s2.replace("${t('lg_ver', { date: legalFecha() })}", "${t('lg_ver', { date: LEGAL_FECHA })}")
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


def poner(dia):
    r = subprocess.run([sys.executable, HERR, dia, COPIA], capture_output=True, text=True)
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
    c1 = armar('--comprobar'); c2 = armar(); c3 = armar('--comprobar')
    es, e1 = await hoja(b, COPIA, 'es')
    capa = open(CAPA, encoding='utf-8').read().count("const LEGAL_DIA = '2026-09-15';")
    # hallazgo 4: un pie que no calza (terms.html a mano) y la herramienta no escribe nada
    p = os.path.join(COPIA, 'terms.html'); t0 = open(p, encoding='utf-8').read()
    open(p, 'w', encoding='utf-8').write(re.sub(r'<p class="ver">[^<]*</p>', '<p class="ver">Version: hecha a mano</p>', t0, count=1))
    antes = {f: open(os.path.join(COPIA, f), encoding='utf-8').read() for f in ('index.html', 'privacidad.html', 'terminos.html', 'privacy.html')}
    antes_capa = open(CAPA, encoding='utf-8').read()
    code, out = poner('2026-12-04')
    igual = all(open(os.path.join(COPIA, f), encoding='utf-8').read() == v for f, v in antes.items()) and open(CAPA, encoding='utf-8').read() == antes_capa
    open(p, 'w', encoding='utf-8').write(t0)
    code2, out2 = poner('2026-02-30')
    return {'comprobar_antes': c1, 'armar': c2, 'comprobar_despues': c3, 'hoja_es': es, 'capa_con_fecha': capa, 'pie_malo': [code, out], 'fecha_mala': [code2, out2],
            'ok_comprobar_antes': c1[0] == 0, 'ok_armar': c2[0] == 0 and c3[0] == 0,
            'ok_hoja_sigue': es == 'Versión del 15 de setiembre de 2026', 'ok_capa': capa == 1,
            'ok_pie_malo_no_escribe': code != 0 and igual and 'No escribí nada' in out,
            'ok_fecha_mala': code2 != 0 and 'no es una fecha que exista' in out2 and 'Traceback' not in out2,
            'errores': e1}


if __name__ == '__main__':
    try:
        C.correr([('marcada', marcada), ('diciembre', caso('2026-12-04', '4 de diciembre de 2026', 'December 4, 2026')),
                  ('setiembre', caso('2026-09-15', '15 de setiembre de 2026', 'September 15, 2026')),
                  ('rearmado', rearmado)], 'fechalegal')
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
