"""v7102test.py · prueba de aceptación de la v7.102 (spec 6bb: «Otros», opción 4, y el encabezado B del historial en todas partes).

Regla 12: la escribió un agente que NO construyó la v7.102, desde el texto de 6bb (6bb.4 dice qué probar). Usa la misma armazón que v7101test.py
(estado sembrado, reloj fijo 28 oct 2026, Chromium, medidas con getBoundingClientRect, un JSON por caso, assert al final). Los oráculos no salen del
código nuevo: lo gastado por grupo y en total se suma aquí desde los gastos sembrados (y se cruza con el número de «Lo que anotaste», shBgList('all')); los
textos de bg_de_total se copian del spec; «Lo que anotaste» (k='all') se compara con el innerHTML de la v7.101 (e78cfe2c, o V7101_REF=archivo).

Casos (SOLO=id,id):
  otros-lineas   6bb.2  shBgList(k) de un grupo (comida, otros, gustos): debajo del número, «de {total} que gastaste en total» y «Hasta tu día de pago»
                        (.hint, con su color), después la barra de 6 px con lo del grupo entre el total, en el color del grupo
                        (var(--g-{color}), 6bc.2 de la v7.103; en «Otros», --muted); {total} = la suma de todos los grupos
                        = el número de «Lo que anotaste»; en la hoja no se ve texto de código («/*», «*/», «}»)
  otros-todo     6bb.2  shBgList('all'): sin las dos líneas ni la barra; igual a la v7.101
  encabezado-b   6bb.3  historial de tarjeta, préstamo, cuotas y una deuda quitada: «Historial de pagos» de título (negrita, 16 px, 22 px arriba) y
                        «Pagaste en total» debajo del número, con el color de .hint (nunca arriba); el total sigue siendo la suma de los pagos
  pays-b         6bb.3  shPays (Progreso): «Historial de pagos» es el título de la hoja y «Pagaste en total» va debajo del número, color de .hint
  idioma         6bb.2  bg_de_total en ES y EN con el texto del spec; ES y EN con las mismas claves; la única clave nueva frente a la v7.101 es
                        bg_de_total y ningún otro texto cambia, salvo los de CAMBIOS_DESPUES con el texto exacto de su spec (wi_no_plan, 6bd.1;
                        tip37, 6bf.4; el inglés de K005, 6bh.5); claves nuevas de su spec en CLAVES_DESPUES (6bz, 6bf.3, 6bf.5)
  desborde       6bb    a 320 × 568, día y noche, ES y EN: las hojas de 6bb sin nada fuera de la hoja
  consola        —      sin errores de consola ni de página
(La caché homecoming-v7.102 de 6bb.4 no se prueba aquí: sw.js no viaja con el index.html que se prueba.)

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome MOTORES=chromium
  python v7102test.py                         (la app de ../app)
  V7102_HTML=/ruta/index.html python v7102test.py     (otra versión; o el primer argumento)
  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v7102test.py
No comprobado en iPhone (letra SF Pro) ni en WebKit.
"""
import asyncio, json, os, subprocess, sys, tempfile, atexit, shutil, traceback

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import v7101test as T  # noqa: E402  (la armazón: estado, Sesion, MEDIR, medidas)
from v7101test import ok, cerca, cifra, money, norm, hoja, V, i18n, colores, async_playwright  # noqa: E402

REPO = T.REPO
_h = os.environ.get('V7102_HTML') or (sys.argv[1] if len(sys.argv) > 1 else os.path.join(REPO, 'app', 'index.html'))
HTML = os.path.join(_h, 'index.html') if os.path.isdir(_h) else os.path.abspath(_h)
REF_COMMIT = 'e78cfe2c'   # la v7.101 (proto/v7101)
SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]

TEXTO = {'es': 'de {amount} que gastaste en total', 'en': 'of {amount} you spent in total'}   # 6bb.2


def html_ref():
    p = os.environ.get('V7101_REF')
    if p:
        return os.path.abspath(p)
    d = tempfile.mkdtemp(prefix='v7102-ref-'); atexit.register(shutil.rmtree, d, True)
    out = os.path.join(d, 'index.html')
    with open(out, 'wb') as f:
        f.write(subprocess.run(['git', '-C', REPO, 'show', REF_COMMIT + ':app/index.html'], capture_output=True, check=True).stdout)
    return out


def gastado(k=None):
    return sum(a for _, _, a, kk, _ in T.GASTOS if k in (None, kk))


HINT_JS = """()=>{const p=document.createElement('p');p.className='hint';p.textContent='x';document.getElementById('sheetBody').appendChild(p);
  const c=getComputedStyle(p).color;p.remove();return c}"""

# lo que sigue al número grande, en orden: cada hermano visible (texto, color, clase, caja) y, si es una barra, su relleno
DEBAJO_JS = r"""()=>{const b=document.querySelector('#sheetBody .big');if(!b)return null;const out=[];let e=b.nextElementSibling;
  while(e){const r=e.getBoundingClientRect();if(r.height>0.5){const cs=getComputedStyle(e),i=e.children.length===1&&!__V.N(e.innerText)?e.children[0]:null;
    out.push({t:__V.N(e.innerText),c:cs.color,cls:e.className,tag:e.tagName,t0:r.top,b0:r.bottom,w:r.width,h:r.height,
      fill:i?{w:i.getBoundingClientRect().width,bg:getComputedStyle(i).backgroundColor}:null,bg:cs.backgroundColor});}e=e.nextElementSibling;}
  const r=b.getBoundingClientRect();return {big:__V.N(b.innerText),bb:r.bottom,sig:out};}"""


# ---------------------------------------------------------------- casos
async def c_otros_lineas(S, R):
    total = gastado()
    for lang, tema, W, H in (('es', 'light', 390, 844), ('en', 'dark', 320, 568)):
        pg = await S.pagina(lang=lang, tema=tema, W=W, H=H, caso='otros-lineas')
        await hoja(pg, "shBgList('all')")
        anotaste = await pg.evaluate("()=>{const e=document.querySelector('#sheetBody .big');return e?__V.N(e.innerText):null}")
        ok(R, f'control_lo_que_anotaste_{lang}_{tema}', cifra(anotaste) == total, {'lo_que_anotaste': anotaste, 'suma_gastos': total})
        C = await colores(pg)
        for k in ('comida', 'otros', 'gustos'):
            tg = f'{k}_{lang}_{tema}'
            await hoja(pg, f'shBgList({json.dumps(k)})')
            hint = await pg.evaluate(HINT_JS); C['muted_bg'] = await pg.evaluate("()=>__V.res('backgroundColor','var(--muted)')")
            d = await pg.evaluate(DEBAJO_JS)
            mio = gastado(k)
            t = await V(pg, 'texto()')
            ok(R, f'sin_codigo_a_la_vista_{tg}', not any(x in t for x in ('/*', '*/', '${', '}')), t[:240])
            ok(R, f'numero_del_grupo_{tg}', d and cifra(d['big']) == mio, {'big': d and d['big'], 'esperado': mio})
            sig = (d or {}).get('sig', [])
            l1 = norm(TEXTO[lang].replace('{amount}', money(total))); l2 = await i18n(pg, 'eb_until', lang)
            ok(R, f'dos_lineas_{tg}', len(sig) >= 2 and sig[0]['t'] == l1 and sig[1]['t'] == l2 and sig[0]['t0'] >= d['bb'] - 1 and sig[1]['t0'] >= sig[0]['b0'] - 1,
               {'visto': [s['t'] for s in sig[:3]], 'esperado': [l1, l2]})
            ok(R, f'lineas_color_hint_{tg}', len(sig) >= 2 and sig[0]['c'] == hint and sig[1]['c'] == hint, {'colores': [s['c'] for s in sig[:2]], 'hint': hint})
            bar = sig[2] if len(sig) > 2 else None
            esp = mio / total
            # 6bc.2 (v7.103): la barra de un grupo con color va en var(--g-{su color}); «Otros» sigue en --muted (6bb.2)
            col = next((c for i, _, c in T.GRP if i == k), None)
            esp_bg = await pg.evaluate("(c)=>__V.res('backgroundColor','var(--g-'+c+')')", col) if col else C['muted_bg']
            ok(R, f'barra_{tg}', bar and bar['fill'] and cerca(bar['h'], 6, 0.6) and bar['t0'] >= sig[1]['b0'] - 1 and abs(bar['fill']['w'] / bar['w'] - esp) < 0.012
               and bar['fill']['bg'] == esp_bg, {'barra': bar, 'esperado': esp, 'color_esperado': esp_bg, 'color_del_grupo': col})


async def c_otros_todo(S, R):
    for lang, tema, W, H in (('es', 'light', 390, 844), ('en', 'dark', 320, 568)):
        tg = f'{lang}_{tema}'
        pg = await S.pagina(lang=lang, tema=tema, W=W, H=H, caso='otros-todo'); pr = await S.pagina(lang=lang, tema=tema, W=W, H=H, ref=True, caso='otros-todo')
        await hoja(pr, "shBgList('all')"); await hoja(pg, "shBgList('all')")
        d = await pg.evaluate(DEBAJO_JS)
        t = await V(pg, 'texto()')
        l1 = norm(TEXTO[lang].split('{amount}')[-1]); l2 = await i18n(pg, 'eb_until', lang)
        ok(R, f'total_{tg}', d and cifra(d['big']) == gastado(), d and d['big'])
        ok(R, f'sin_codigo_a_la_vista_{tg}', not any(x in t for x in ('/*', '*/', '${', '}')), t[:240])
        ok(R, f'sin_lineas_ni_barra_{tg}', l1 not in t and l2 not in t and not any(s['fill'] for s in (d or {}).get('sig', [])), t[:200])
        a, b = await V(pg, 'html()'), await V(pr, 'html()')
        ok(R, f'igual_a_v7101_{tg}', a == b, {'v7102': a[:300], 'v7101': b[:300]})


async def _b(pg, R, tg, lang, E, titulo_hoja=False):
    """El encabezado B: «Historial de pagos» de título (en shHist, .mx-sec con 22 px arriba; en shPays, el h3 de la hoja) y «Pagaste en total» debajo
    del número con el color de .hint."""
    C = await colores(pg); hint = await pg.evaluate(HINT_JS)
    tit = await i18n(pg, 'history', lang); paid = await i18n(pg, 'dh_paid', lang)
    h = await V(pg, 'porTexto(a[0])', tit)
    if titulo_hoja:
        ok(R, f'titulo_de_la_hoja_{tg}', await V(pg, 'titulo()') == tit, await V(pg, 'titulo()'))
    else:
        ok(R, f'titulo_negrita_16_{tg}', h and h['fw'] >= 600 and cerca(h['fs'], 16, 0.6) and 'uppercase' not in h['tt'] and h['c'] != C['muted'], h)
        ok(R, f'titulo_22_arriba_{tg}', h and h['prevB'] is not None and cerca(h['r']['t'] - h['prevB'], 22, 2), h)
    bigs = await V(pg, 'bigs()'); big = bigs[0] if bigs else None
    ok(R, f'pagaste_debajo_{tg}', big and big['next'] and big['next']['t'] == paid and big['next']['r']['t'] >= big['r']['b'] - 1
       and not (big['prev'] and big['prev']['t'] == paid) and (titulo_hoja or (h and big['r']['t'] >= h['r']['b'] - 1)), big)
    ok(R, f'pagaste_color_hint_{tg}', big and big['next'] and big['next']['c'] == hint, {'color': big and big['next'] and big['next']['c'], 'hint': hint})
    ok(R, f'total_{tg}', big and cifra(big['t']) == E['T'], {'big': big and big['t'], 'E': E})


async def c_encabezado_b(S, R):
    for lang, tema in (('es', 'light'), ('en', 'dark')):
        for v, did, nom in (('base', 'd1', 'tarjeta'), ('base', 'd2', 'prestamo'), ('base', 'd3', 'cuotas'), ('quitada', 'dx', 'quitada')):
            pg = await S.pagina(v, lang=lang, tema=tema, caso='encabezado-b')
            await hoja(pg, f'shHist({json.dumps(did)})')
            await _b(pg, R, f'{nom}_{lang}_{tema}', lang, T.cuentas(T.estado(v)['payments'], did))


async def c_pays_b(S, R):
    for v, lang, tema in (('base', 'es', 'light'), ('sinpol', 'en', 'dark')):
        pg = await S.pagina(v, lang=lang, tema=tema, caso='pays-b')
        await hoja(pg, 'shPays()')
        await _b(pg, R, f'{v}_{lang}_{tema}', lang, T.cuentas(T.estado(v)['payments']), titulo_hoja=True)


# textos que cambiaron después, con su spec: un cambio de estos se acepta solo si dice exactamente lo del spec (en los dos idiomas); cualquier otro
# texto distinto de la referencia sigue fallando
CAMBIOS_DESPUES = {
    'wi_no_plan': {'spec': '6bd.1 (v7.104, Wilmer 6 nov 02:22:13Z y 02:28:30Z)',
                   'es': 'Con tu pago de ahora la deuda no empieza a bajar. Primero hay que subir el pago.',
                   'en': "With your current payment, the debt won't start going down. You need to raise your payment first."},
    'tip37': {'spec': '6bf.4 (v7.106, Wilmer 6 nov 06:05:52Z: «apruebo el texto»)',
              'es': 'El día de pago, después de lo básico y tus deudas, apartá el ahorro antes de gastar en lo demás. Aunque sea poco.',
              'en': 'On payday, after the basics and your debts, set your savings aside before spending on anything else. Even a little.'},
    # 6bh.5 (v7.109, spec 27e588b2, Wilmer 6 nov 18:31:49Z: «si a los 9»): K005, el inglés de 6t.4 y 6t.6. «El español no cambia»:
    # 'es': None pide el español igual al de la referencia
    'pa_q': {'spec': '6bh.5 (v7.109, K005)', 'es': None, 'en': 'Is that all for {name} this month?'},
    'pa_plan': {'spec': '6bh.5 (v7.109, K005)', 'es': None, 'en': 'Planned'},
    'pa_paid': {'spec': '6bh.5 (v7.109, K005)', 'es': None, 'en': 'Paid'},
    'pa_yes': {'spec': '6bh.5 (v7.109, K005)', 'es': None, 'en': "Yes, that's it"},
    'pa_no': {'spec': '6bh.5 (v7.109, K005)', 'es': None, 'en': "No, there's more to pay"},
    'pa_line': {'spec': '6bh.5 (v7.109, K005)', 'es': None, 'en': "If that's it, you've got {amount} extra to spend this month."},
    # entre {month} y {year} va el espacio duro (\u00a0) que ya tenía la clave en la referencia, en ES y EN (el spec lo escribe como espacio; no se ve)
    'yv_again_q': {'spec': '6bh.5 (v7.109, K005)', 'es': None, 'en': 'You already marked {month}\u00a0{year} as paid on {date}. Is this a new payment?'},
    'yv_again_yes': {'spec': '6bh.5 (v7.109, K005)', 'es': None, 'en': "Yes, it's new"},
    'yv_again_no': {'spec': '6bh.5 (v7.109, K005)', 'es': None, 'en': 'No, same one'},
    # 6cb.3 (v7.111, spec c032cf88; Wilmer 7 nov 01:04:27Z, «Tus horas»): el paso 1 del recorrido de Progreso cambia de texto en los dos idiomas
    'ct_prog1_t': {'spec': '6cb.3 (v7.111)', 'es': 'Tus horas', 'en': 'Your hours'},
    'ct_prog1_b': {'spec': '6cb.3 (v7.111)', 'es': 'Las horas que traés de vuelta a casa. Cada logro trae un sticker.',
                   'en': 'The hours you bring back home. Each milestone earns a sticker.'},
    # 6bl.3 (v7.113, Wilmer 10 nov 03:30:25Z, «este mes» y «1 mes»): el «en» pasa de la frase al número, para que el último mes no diga «en este mes».
    # Lo que se lee con 2 o más meses no cambia. Los textos son los del spec 6bl.3 (wz2_zero y wz2_ends «terminás {m}», wz_in «en {n} meses ({date})»,
    # las 12 wz4_why_* con «la ves en cero {m}»); {m} = «en 21 meses», «en 1 mes» o «este mes».
    'wz2_zero': {'spec': '6bl.3 (v7.113)', 'es': 'Pagando {mins} al mes, terminás {m}.',
        'en': 'Paying {mins} a month, you finish {m}.'},
    'wz2_ends': {'spec': '6bl.3 (v7.113)', 'es': 'Con eso terminás {m}.',
        'en': 'With that you finish {m}.'},
    'wz_in': {'spec': '6bl.3 (v7.113)', 'es': 'en {n} meses ({date})',
        'en': 'in {n} months ({date})'},
    'wz4_why_snow': {'spec': '6bl.3 (v7.113)', 'es': 'Es la más pequeña: la ves en cero {m}. La más cara te ahorraría {amount} de intereses, menos de una semana de tu trabajo.',
        'en': 'It is the smallest: you see it at zero {m}. The most expensive would save you {amount} in interest, less than a week of your work.'},
    'wz4_why_snow_costs': {'spec': '6bl.3 (v7.113)', 'es': 'Es la más pequeña: la ves en cero {m}. La más cara te ahorraría {amount} de intereses.',
        'en': 'It is the smallest: you see it at zero {m}. The most expensive would save you {amount} in interest.'},
    'wz4_why_equal': {'spec': '6bl.3 (v7.113)', 'es': 'Da casi igual por cuál empecés. Es la más pequeña: la ves en cero {m}.',
        'en': 'It hardly matters which one you start with. It is the smallest: you see it at zero {m}.'},
    'wz4_why_snow_cuo': {'spec': '6bl.3 (v7.113); 6v8.76 (Wil 24 nov 19:00:47Z, «Los tres cambios»)', 'es': 'Es la más pequeña, sin contar las compras a cuotas: la ves en cero {m}. La más cara te ahorraría {amount} de intereses, menos de una semana de tu trabajo.',
        'en': 'It is the smallest, not counting installment purchases: you see it at zero {m}. The most expensive would save you {amount} in interest, less than a week of your work.'},
    'wz4_why_snow_costs_cuo': {'spec': '6bl.3 (v7.113); 6v8.76 (Wil 24 nov 19:00:47Z, «Los tres cambios»)', 'es': 'Es la más pequeña, sin contar las compras a cuotas: la ves en cero {m}. La más cara te ahorraría {amount} de intereses.',
        'en': 'It is the smallest, not counting installment purchases: you see it at zero {m}. The most expensive would save you {amount} in interest.'},
    'wz4_why_equal_cuo': {'spec': '6bl.3 (v7.113)', 'es': 'Da casi igual por cuál empecés. Es la más pequeña, sin contar las compras a cuotas: la ves en cero {m}.',
        'en': 'It hardly matters which one you start with. It is the smallest, not counting installment purchases: you see it at zero {m}.'},
    'wz4_why_snow_onb': {'spec': '6bl.3 (v7.113); 6v8.76 (Wil 24 nov 19:00:47Z, «Los tres cambios»)', 'es': 'Es la más pequeña de las que anotaste: la ves en cero {m}. La más cara te ahorraría {amount} de intereses, menos de una semana de tu trabajo.',
        'en': 'It is the smallest of the ones you logged: you see it at zero {m}. The most expensive would save you {amount} in interest, less than a week of your work.'},
    'wz4_why_snow_costs_onb': {'spec': '6bl.3 (v7.113); 6v8.76 (Wil 24 nov 19:00:47Z, «Los tres cambios»)', 'es': 'Es la más pequeña de las que anotaste: la ves en cero {m}. La más cara te ahorraría {amount} de intereses.',
        'en': 'It is the smallest of the ones you logged: you see it at zero {m}. The most expensive would save you {amount} in interest.'},
    'wz4_why_equal_onb': {'spec': '6bl.3 (v7.113)', 'es': 'Da casi igual por cuál empecés. Es la más pequeña de las que anotaste: la ves en cero {m}.',
        'en': 'It hardly matters which one you start with. It is the smallest of the ones you logged: you see it at zero {m}.'},
    'wz4_why_snow_cuo_onb': {'spec': '6bl.3 (v7.113); 6v8.76 (Wil 24 nov 19:00:47Z, «Los tres cambios»)', 'es': 'Es la más pequeña de las que anotaste, sin contar las compras a cuotas: la ves en cero {m}. La más cara te ahorraría {amount} de intereses, menos de una semana de tu trabajo.',
        'en': 'It is the smallest of the ones you logged, not counting installment purchases: you see it at zero {m}. The most expensive would save you {amount} in interest, less than a week of your work.'},
    'wz4_why_snow_costs_cuo_onb': {'spec': '6bl.3 (v7.113); 6v8.76 (Wil 24 nov 19:00:47Z, «Los tres cambios»)', 'es': 'Es la más pequeña de las que anotaste, sin contar las compras a cuotas: la ves en cero {m}. La más cara te ahorraría {amount} de intereses.',
        'en': 'It is the smallest of the ones you logged, not counting installment purchases: you see it at zero {m}. The most expensive would save you {amount} in interest.'},
    'wz4_why_equal_cuo_onb': {'spec': '6bl.3 (v7.113)', 'es': 'Da casi igual por cuál empecés. Es la más pequeña de las que anotaste, sin contar las compras a cuotas: la ves en cero {m}.',
        'en': 'It hardly matters which one you start with. It is the smallest of the ones you logged, not counting installment purchases: you see it at zero {m}.'},
    # v7.114 · spec 6n.8 c (Wilmer «b», 11 nov 15:58:54Z): en dh_zero el espacio entre «en» y «cero.» (y entre «at» y «zero.») es un espacio que no parte
    # (U+00A0, escrito aquí como \u00a0); «Las palabras no cambian». Dónde caen los renglones lo mide v765/t65-p32.py
    'dh_zero': {'spec': '6n.8 c (v7.114)', 'es': 'Esta deuda ya está en\u00a0cero.', 'en': 'This debt is already at\u00a0zero.'},
}

# 6bl.3 (v7.113): las cuatro claves nuevas del último mes (textos del spec, aprobados por Wilmer el 10 nov 03:30:25Z)
TEXTOS_6BL3 = {'plan_end_now': ('Terminás todo este mes.', 'Everything is paid this month.'),
               'plan_end_one': ('Terminás todo en 1 mes.', 'Everything is paid in 1 month.'),
               'wz_in_now': ('este mes ({date})', 'this month ({date})'),
               'wz_in_one': ('en 1 mes ({date})', 'in 1 month ({date})')}
# claves nuevas después, con su spec (cada una nombrada con `clave` en el spec): 6bz (v7.107, hoja de ahorro), 6bf.3 (v7.106, intereses) y
# 6bf.5 C5 (v7.108, spec 4544b351: int_guess e int_guess_n, la línea de la tasa supuesta)
CLAVES_DESPUES = {'plan_end_now', 'plan_end_one', 'wz_in_now', 'wz_in_one',   # 6bl.3 (v7.113)
                  'cah_1', 'cah_1s', 'cah_1z', 'cah_2', 'cah_2s', 'cah_3', 'cah_3s', 'cah_4', 'cah_4s', 'cah_5', 'cah_5s', 'cah_h',
                  'int_end', 'int_h', 'int_lab', 'int_min', 'int_never', 'int_never_n', 'int_none', 'int_note', 'int_plan', 'int_row',
                  'int_same', 'int_sec', 'int_slab', 'int_guess', 'int_guess_n',
                  # 6bz.7 (v7.110, spec 6bi; Wilmer 6 nov 13:28:59Z, Q): la sugerencia del ahorro; el texto lo mide v6bz/sugerir.py
                  'cah_sug0', 'cah_sug1', 'cah_llw', 'cah_ll1', 'cah_ll2', 'cah_ll3',
                  # v7.111 · spec 6bf.6: int_save, int_from e int_def son «(nueva)» en su tabla; 6cb, 3: los textos de la tarjeta «Tus intereses»
                  # («pagaste este año», «Con tu plan te ahorrás», «Ver tus intereses»; el spec no nombra sus claves). Los textos los mide v7106test
                  'int_save', 'int_from', 'int_def', 'int_paid_y', 'int_saves', 'int_see',
                  # v7.112 · spec U4 («Contanos», textos aprobados por Wilmer; nota en el spec, línea ~1789): las claves fb_*; el texto lo mide v7112/u4_contanos.py
                  'fb_auto', 'fb_auto_off', 'fb_copied', 'fb_copy', 'fb_day', 'fb_door', 'fb_door_sub', 'fb_empty', 'fb_h', 'fb_hint', 'fb_night', 'fb_q', 'fb_wa',
                  # v7.112 · spec 6bk.3 (Wilmer eligió T, 7 nov 08:59:28Z): el motivo de la hoja de ahorro; el texto lo mide v7112/t_ahorro_motivo.py
                  'cah_ok', 'cah_no', 'cah_no_go', 'cah_done',
                  # v7.111 · spec 6cb.4 (Wilmer 7 nov 01:44:23Z, B): el paso «Tus intereses» del recorrido de Progreso; el texto lo mide v7100/textos.py
                  'ct_prog_int_t', 'ct_prog_int_b',
                  # 6cb.4, corrección (Wilmer 7 nov 04:46:15Z): el paso sin la promesa del ahorro
                  'ct_prog_int_b0'}


# v7.114 (11 nov): las claves nuevas con el texto exacto del spec en los dos idiomas (es, en, sección). Una clave nueva solo se acepta si está aquí Y su
# texto es este, letra por letra; cualquier otra clave nueva, o una de estas con otro texto, hace fallar la prueba.
TEXTOS_V7114 = {
    # spec 6bp.2 (aprobados con W: Wilmer, 11 nov 01:46:10Z): la fila «Color», la hoja «Color de {debt}» y los 6 primeros nombres
    'dcol_row': ('Color', 'Color', '6bp.2'), 'dcol_t': ('Color de {debt}', '{debt} color', '6bp.2'),
    'dcol_0': ('Azul', 'Blue', '6bp.2'), 'dcol_1': ('Naranja', 'Orange', '6bp.2'), 'dcol_2': ('Turquesa', 'Teal', '6bp.2'),
    'dcol_3': ('Morado', 'Purple', '6bp.2'), 'dcol_4': ('Mostaza', 'Mustard', '6bp.2'), 'dcol_5': ('Fucsia', 'Fuchsia', '6bp.2'),
    # spec 6bp.4, tabla del punto 1 y punto 7 (Wilmer, 11 nov 06:31:55Z: «si a los nombres de los colores»): los nombres 7 a 12
    'dcol_6': ('Verde', 'Green', '6bp.4'), 'dcol_7': ('Rojo', 'Red', '6bp.4'), 'dcol_8': ('Celeste', 'Sky blue', '6bp.4'),
    'dcol_9': ('Café', 'Brown', '6bp.4'), 'dcol_10': ('Lila', 'Lilac', '6bp.4'), 'dcol_11': ('Agua', 'Aqua', '6bp.4'),
    # spec 6bn.9, «Rótulo nuevo» (Wilmer, 11 nov 06:01:41Z: «1 ok»): reemplaza a «Lo que sobra» / «The rest»
    'ing_sug_left': ('Podés ahorrar', 'You can save', '6bn.9'),
    # spec 6bo, «Respuestas de Wilmer (11 nov)»: el título Q (01:46:10Z) y los textos 2 a 7 (01:51:11Z, «si a los textos»)
    'yp_t': ('¿Ya pagaste?', 'Did you pay?', '6bo título'), 'yp_yes': ('Sí', 'Yes', '6bo texto 2'), 'yp_later': ('Recordame', 'Remind me', '6bo texto 3'),
    'yp_toast': ('Te pregunto de nuevo en 3 días.', "I'll ask again in 3 days.", '6bo texto 4'), 'yp_still': ('Todavía no', 'Not yet', '6bo texto 5'),
    'yp_sheet': ('Pagos hasta el {date}', 'Payments due by {date}', '6bo texto 6'), 'pd30_q': ('¿Te pagan el 30?', 'Is your payday the 30th?', '6bo texto 7'),
    # spec 6bq.1 (H): español aprobado; inglés aprobado por Wilmer el 11 nov 19:20:06Z («si a la traduccion»)
    'save_fail': ('No se pudo guardar en este teléfono.', "Couldn't save on this phone.", '6bq.1'),
    # v7.115 · spec 6bt.1 (V-1): español R2 (Wilmer, 12 nov 17:12:16Z) e inglés (Wilmer, 12 nov 18:56:09Z)
    'paid_on_m': ('pagado el {day} {month}', 'paid on {month} {day}', '6bt.1'),
}
CLAVES_DESPUES |= set(TEXTOS_V7114)

# v7.116 (17 nov): las claves nuevas de la v7.116 con el texto exacto del spec en los dos idiomas (es, en, sección). Al cargar se comprueba que cada
# texto está tal cual en su sección del spec (una copia mal hecha no pasa callada).
#   6bu.11 (P038, «Aprobados por Wil», 13 nov): doce avisos de los campos; ins_bad en inglés con «installment» (Wil, tarjeta de Diseño 16 nov
#   21:31:36Z; antes «…less than the payment.»). date_before_start: 6bu.18 (Wil, 13 nov 08:08:10Z, «Explicar con la fecha»; la tabla de 6bu.11
#   date_before_start ya está aprobado en 6bu.15 y 6bu.18; el encabezado «Propuesto por App» de la tabla quedó viejo). bad_data: 116-Q53 (Wil, 14 nov 16:35:06Z).
TEXTOS_V7116 = {
    'num_bad': ('No entendí ese monto. Escribilo solo con números, por ejemplo 150.000.', "I couldn't read that amount. Use numbers only, for example 150,000.", '### 6bu.11'),
    'num_big': ('Ese monto es demasiado grande. Revisalo.', 'That amount is too large. Please check it.', '### 6bu.11'),
    'rate_big': ('Revisá la tasa: ¿es {rate}% al año?', 'Check the rate: is it {rate}% a year?', '### 6bu.11'),
    'sal_range': ('Revisá el salario: tiene que ser lo que te entra al mes, por ejemplo 450.000.', 'Check your salary: it should be what you get each month, for example 450,000.', '### 6bu.11'),
    'wz_budget_all': ('Con ese monto pagás todas tus deudas de una vez.', 'With that amount you pay off all your debts at once.', '### 6bu.11'),
    'ins_bad': ('La póliza tiene que ser menos que la cuota.', 'Insurance must be less than the installment.', '### 6bu.11'),
    'day_range': ('El día de pago va del 1 al 31.', 'Your payday goes from 1 to 31.', '### 6bu.11'),
    'rate_bad': ('No entendí esa tasa. Escribila solo con números, por ejemplo 36.', "I couldn't read that rate. Use numbers only, for example 36.", '### 6bu.11'),
    'hrs_range': ('Las horas a la semana van de 1 a 112.', 'Hours per week go from 1 to 112.', '### 6bu.11'),
    'wi_amt_hint': ('Escribí un monto, solo números.', 'Enter an amount, numbers only.', '### 6bu.11'),
    'wi_raise_hint': ('Escribí un porcentaje entre 1 y 100.', 'Enter a percentage from 1 to 100.', '### 6bu.11'),
    'wi_surprise_never': ('Con un gasto así, el plan no termina con tu pago de ahora.', "With an expense like that, the plan won't finish at your current payment.", '### 6bu.11'),
    'date_before_start': ('Esa fecha es de antes de tu plan. Elegí una desde el {date}.', 'That date is before your plan started. Pick one from {date} on.', '### 6bu.18'),
    'bad_data': ('No pude leer tus datos guardados. Los guardé aparte para no perderlos. Si tenés un respaldo, restauralo.',
                 "I couldn't read your saved data. I saved it separately so it isn't lost. If you have a backup, restore it.", '### 6bu.13'),
}
CLAVES_DESPUES |= set(TEXTOS_V7116)
# v7.116 · spec 6bw.4 (opción 13): mn_o_debts_done pasa a «Pagadas ✓» (Wil) / «Paid ✓» (Wil, 13 nov 22:30:26Z)
CAMBIOS_DESPUES['mn_o_debts_done'] = {'spec': '6bw.4 (v7.116)', 'es': 'Pagadas ✓', 'en': 'Paid ✓', 'sec': '### 6bw.4'}
# v7.116 · spec 6cd.2 (Wil, 18 nov 09:21:32Z, opción 3; commit 50710dc5): currency_hint (Ajustes › Moneda) cambia a propósito
CAMBIOS_DESPUES['currency_hint'] = {'spec': '6cd.2 (v7.116)', 'es': 'Elegí la moneda en que están tus deudas. Cambiarla no convierte lo que ya escribiste.',
                                    'en': "Pick the currency your debts are in. Switching won't convert what you've already entered.", 'sec': '### 6cd.2'}


def _seccion_del_spec(titulo):
    s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'HOMECOMING-v7-SPEC.md'), encoding='utf-8').read()
    i = s.index(titulo + ' ')
    j = s.find('\n### ', i + 1)
    return s[i:j if j > 0 else len(s)]


for _k, (_es, _en, _sec) in list(TEXTOS_V7116.items()) + [(_c, (CAMBIOS_DESPUES[_c]['es'], CAMBIOS_DESPUES[_c]['en'], CAMBIOS_DESPUES[_c]['sec'])) for _c in ('mn_o_debts_done', 'currency_hint')]:
    _t = _seccion_del_spec(_sec)
    assert _es in _t and _en in _t, ('el texto de la prueba no está en el spec', _k, _sec)
# spec 6bq.1 (H): «No se pudo guardar en este teléfono.» está aprobado en español. El inglés NO: «Inglés: «Couldn't save on this phone.» Wilmer aprobó el
# español; el inglés va con foto para su sí.» Por eso save_fail NO está en CLAVES_DESPUES: la prueba sigue roja por esa sola clave hasta que el spec
# diga que Wilmer dio el sí al inglés (entonces se pasa a TEXTOS_V7114 con la cita). El español se comprueba igual.
SAVE_FAIL_ES = 'No se pudo guardar en este teléfono.'


def cambio_aceptado(k, a, b):
    """el texto de `a` es el del spec en los dos idiomas; con 'es': None, el español es el de la referencia `b` (no cambia)"""
    c = CAMBIOS_DESPUES.get(k)
    if not c:
        return False
    es = b['es'].get(k) if c['es'] is None else c['es']
    return a['es'].get(k) == es and a['en'].get(k) == c['en']


async def c_idioma(S, R):
    pg = await S.pagina(caso='idioma'); pr = await S.pagina(ref=True, caso='idioma')
    q = "()=>JSON.parse(JSON.stringify({es:I18N.es,en:I18N.en}))"
    a, b = await pg.evaluate(q), await pr.evaluate(q)
    ok(R, 'bg_de_total_es_en', a['es'].get('bg_de_total') == TEXTO['es'] and a['en'].get('bg_de_total') == TEXTO['en'],
       {'es': a['es'].get('bg_de_total'), 'en': a['en'].get('bg_de_total')})
    ok(R, 'es_en_mismas_claves', set(a['es']) == set(a['en']), {'solo_es': sorted(set(a['es']) - set(a['en']))[:10], 'solo_en': sorted(set(a['en']) - set(a['es']))[:10]})
    ok(R, 'textos_6bl3_del_spec', all((a['es'].get(k), a['en'].get(k)) == v for k, v in TEXTOS_6BL3.items()), {k: (a['es'].get(k), a['en'].get(k)) for k in TEXTOS_6BL3})   # 6bl.3
    ok(R, 'textos_v7114_del_spec', all((a['es'].get(k), a['en'].get(k)) == v[:2] for k, v in TEXTOS_V7114.items()),
       {k: (a['es'].get(k), a['en'].get(k)) for k, v in TEXTOS_V7114.items() if (a['es'].get(k), a['en'].get(k)) != v[:2]})   # 6bp.2, 6bp.4, 6bn.9, 6bo
    ok(R, 'save_fail_es_del_spec', a['es'].get('save_fail') == SAVE_FAIL_ES, a['es'].get('save_fail'))   # 6bq.1
    ok(R, 'textos_v7116_del_spec', all((a['es'].get(k), a['en'].get(k)) == v[:2] for k, v in TEXTOS_V7116.items()),
       {k: (a['es'].get(k), a['en'].get(k)) for k, v in TEXTOS_V7116.items() if (a['es'].get(k), a['en'].get(k)) != v[:2]})   # 6bu.11, 6bu.18, 116-Q53
    if 'save_fail' in a['en'] and 'save_fail' not in b['en']:
        R['info_save_fail_en'] = 'sin el sí de Wilmer al inglés (spec 6bq.1: «el inglés va con foto para su sí»): ' + repr(a['en']['save_fail'])
    ok(R, 'solo_bg_de_total_es_nueva', set(a['es']) - set(b['es']) - CLAVES_DESPUES == {'bg_de_total'} and set(a['en']) - set(b['en']) - CLAVES_DESPUES == {'bg_de_total'} and not set(b['es']) - set(a['es']),
       {'sin_spec': sorted(set(a['es']) - set(b['es']) - CLAVES_DESPUES - {'bg_de_total'}), 'nuevas': sorted(set(a['es']) - set(b['es'])), 'quitadas': sorted(set(b['es']) - set(a['es']))})
    dist = [k for k in b['es'] if k in a['es'] and (a['es'][k] != b['es'][k] or a['en'].get(k) != b['en'].get(k)) and not cambio_aceptado(k, a, b)]
    ok(R, 'ningun_texto_cambiado', not dist, dist[:10])
    R['info_cambios_aceptados'] = [k for k in b['es'] if k in a['es'] and (a['es'][k] != b['es'][k] or a['en'].get(k) != b['en'].get(k)) and cambio_aceptado(k, a, b)]


HOJAS = [('grupo_comida', 'base', "shBgList('comida')"), ('grupo_otros', 'base', "shBgList('otros')"), ('todo', 'base', "shBgList('all')"),
         ('hist_tarjeta', 'base', "shHist('d1')"), ('hist_prestamo', 'base', "shHist('d2')"), ('hist_cuotas', 'base', "shHist('d3')"),
         ('hist_quitada', 'quitada', "shHist('dx')"), ('pays', 'base', 'shPays()')]


async def c_desborde(S, R):
    for tema in ('light', 'dark'):
        for lang in ('es', 'en'):
            malos = []
            for nom, v, js in HOJAS:
                pg = await S.pagina(v, W=320, H=568, tema=tema, lang=lang, caso='desborde')
                await hoja(pg, js)
                d = await V(pg, 'desborde()')
                if d['sw'] > d['cw'] + 1 or d['out']:
                    malos.append((nom, d))
            ok(R, f'320_{tema}_{lang}', not malos, malos[:6])


CASOS = [('otros-lineas', c_otros_lineas), ('otros-todo', c_otros_todo), ('encabezado-b', c_encabezado_b), ('pays-b', c_pays_b),
         ('idioma', c_idioma), ('desborde', c_desborde), ('consola', None)]


async def main():
    assert os.path.isfile(HTML), HTML
    base = T.servir_html(HTML); base_ref = T.servir_html(html_ref())
    resumen, fallan = {}, []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=T.CHROME) if T.CHROME else await p.chromium.launch()
        S = T.Sesion(b, base, base_ref)
        try:
            for nom, fn in CASOS:
                if SOLO and nom not in SOLO:
                    continue
                R = {'caso': nom}
                if fn is None:
                    ok(R, 'sin_errores', not T.ERRS, T.ERRS[:8])
                else:
                    n0 = len(T.ERRS)
                    try:
                        await fn(S, R)
                    except Exception as ex:
                        R['ok_sin_excepcion'] = False; R['excepcion'] = (type(ex).__name__ + ': ' + str(ex))[:400]; R['traza'] = traceback.format_exc()[-600:]
                    await S.cerrar()
                    if len(T.ERRS) > n0:
                        R['errores_consola'] = [e[1:] for e in T.ERRS[n0:n0 + 5]]
                pasa = all(v for k, v in R.items() if k.startswith('ok_')) and any(k.startswith('ok_') for k in R)
                R['pasa'] = pasa
                print(json.dumps(R, ensure_ascii=False, default=str)); sys.stdout.flush()
                resumen[nom] = 'pasa' if pasa else 'falla'
                if not pasa:
                    fallan.append(nom)
        finally:
            await S.cerrar(); await b.close()
    print(json.dumps({'resumen': 'v7102test', 'html': HTML, 'motor': os.environ.get('MOTORES', 'chromium'), 'letra': T.LETRA, 'casos': resumen, 'fallan': fallan},
                     ensure_ascii=False))
    assert resumen and not fallan, f'fallan: {fallan}'


if __name__ == '__main__':
    asyncio.run(main())
