"""abc762.py · pruebas 13, 14 y 15 de U3 («No perder datos») de la v7.62, escritas SOLO desde el spec: el bloque «Decidido el 16 oct (tarde): 1 a / 2 a / 3 a»
(1A, 2A, 3A) y las filas 13, 14 y 15 de la tabla de pruebas. No se leyó cómo se construye el cambio.

Uso (desde pruebas/):
  CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome python v762/abc762.py [carpeta-de-la-app]      (o APP=carpeta)
  SOLO=13 | SOLO=14 | SOLO=15 | SOLO=13,15      uno o varios
  También con la otra letra:  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v762/abc762.py ...   (la 13 mide; nunca FONTCONFIG_FILE vacío)
Reutiliza las ayudas de v762test.py (reloj fijo del 2 oct 2026, est(), con_estado(), recargar(), tarjeta(), sale(), UA, STANDALONE_MM, descarga(), mas()).
Cada caso imprime una línea de JSON. Claves «ok_*»: deben ser verdaderas; «ok_control_*»: la parte que demuestra que el caso puede fallar; «info_*»: solo
se leen; «errores*»: vacíos. Termina con assert (código de salida distinto de cero si algo falla).

Fila 13 (1A): con la tarjeta de instalar (iPhone/Safari, sin standalone, bienvenida y plan hechos, sale en la carga siguiente) y, por separado, con la de copia
(iPhone/Safari instalado, así la de instalar no se cruza; bkAt de hace 40 días), a 320×568, 375×667 y 390×844, ES y EN, día y noche: se toma una muestra cada
150 ms durante unos 3,5 s desde que carga Hoy (la píldora «Más abajo», #moreCue, dura 6,5 s); en cada muestra con la píldora a la vista, su rectángulo no
puede cruzarse con el texto de la tarjeta (los renglones de .nudge-q; el cuadro entero de .nudge-q se anota aparte). CONTROL (misma corrida): la píldora sale y
el texto de la tarjeta está en la parte de la pantalla que no tapan las pestañas, en la misma muestra. Una combinación sin control NO cuenta como pasada.
  - Tamaños que tienen que contar: en la v7.62, 375×667 y 390×844 (en la v7.62 sin 1A la píldora cruza ahí el texto). Desde la v7.63 (Piel), 390×844 con la
    de copia y 440×956 con las dos; a 375×667 (las dos tarjetas) y a 390×844 con la de instalar la píldora no sale porque el texto de la tarjeta ocupa el hueco, y eso se comprueba
    (ver DEBEN_CONTAR). Ojo: la tarjeta de instalar sale solo en Safari sin instalar, donde la ventana es más baja que 844 o 956 (no comprobado en iPhone). A 320×568 la tarjeta va debajo del bloque de
    «Ya pagué» (regla 2, Construido en la v7.62) y queda debajo de las pestañas (borde de arriba de la tarjeta ≈ 592 px contra pestañas en 488): la píldora solo
    sale con la página arriba del todo, y entonces la tarjeta no se ve, así que no hay nada que cruzar. Se anota «no cuenta» para ese tamaño; si una versión
    la sube y entra en pantalla, ahí sí cuenta y se exige.
Desde la v7.64 (6m.1 m, «Que se vaya», Wilmer, 19 oct) la píldora no sale en Hoy: la fila 13 pide eso y que la tarjeta esté a la vista; 1A se cumple porque
  no hay píldora. Este cambio de la fila 13 lo hizo el mismo autor del cambio del código (ya no es «solo desde el spec» para esa parte).
Fila 14 (2A): #restoreFile tiene accept="application/json,.json,application/octet-stream,text/plain" exacto. Controles en la misma corrida (Chromium no filtra
por accept al poner el archivo, así que estos pasan también con el selector viejo): un respaldo bueno con nombre sin extensión y tipo application/octet-stream
y otro .txt con text/plain se restauran; un .txt que no es respaldo se rechaza con restore_bad y no cambia ningún dato (ni se pide confirmar).
Fila 15 (3A): (a) teléfono nuevo y (b) el mismo teléfono, restaurando por Ajustes › Más › «Restaurar un respaldo» (selector de archivos de verdad y
confirmación), más el control sin restaurar.
"""
import asyncio, json, os, sys, traceback

AQUI_ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI_, '..'))           # pruebas/ (v762test.py, lista6l/)
sys.path.insert(0, os.path.join(AQUI_, '..', 'lista6l'))
import v762test as V                                     # noqa: E402  (lee la carpeta de la app de sys.argv[1] o APP=, como todas)
from v762test import (APP, BASE, CHROME, FUENTE, KEY_POR_DEFECTO, RELOJ, HOY, STANDALONE_MM, UA, a_hoy, bienvenida, con_estado, con_yp, confirmar, descarga,  # noqa: E402
                      es_dia, esperar, est, estado_guardado, fecha, mas, nudge_de, recargar, S, sale, tarjeta, vigilar)
from playwright.async_api import async_playwright       # noqa: E402

SOLO = [x for x in os.environ.get('SOLO', '').split(',') if x]
ACCEPT = 'application/json,.json,application/octet-stream,text/plain'
TAMANOS = ((320, 568), (375, 667), (390, 844), (440, 956))
# v7.63 (Piel, P15 densidad): Hoy sube y el texto de la tarjeta (.nudge-q, que 1A no deja tapar) cae justo en la franja de la píldora, entre el 60 % de
# la vista y las pestañas: a 375×667 (compacta, con las dos tarjetas) y a 390×844 con la de instalar ya no queda hueco de 44 px y la píldora no sale
# (regla «si no hay hueco, no sale»; sin 1A sí saldría y cruzaría el texto: lo prueba el mutante de la revisión). Ahí no hay nada que cruzar: esas combinaciones se miden igual, la píldora
# no puede cruzar el texto, y si no sale tiene que ser porque no hay hueco (ok_13_*_sin_pildora_porque_no_hay_hueco). El control queda donde sí sale con
# la v7.63: 390×844 con la de copia y 440×956 (el iPhone 17 Pro Max de Wilmer) con las dos.
DEBEN_CONTAR = {(390, 'bk_card'), (440, 'inst_card'), (440, 'bk_card')}
NO_CRUZA_SIEMPRE = (375, 390, 440)    # donde la v7.62 sin 1A cruza la píldora con el texto (375, 390) y el tamaño de Wilmer; en 320 la tarjeta queda fuera de pantalla (ver arriba)
# Hueco libre para la píldora, misma definición que primerusotest.py: 44 px de alto más 6 de holgura (la app busca de 6 en 6 px), unos 150 de ancho centrada,
# entre el 60 % de la vista y 14 px sobre las pestañas, sin botones, campos, títulos de la tarjeta de Hoy, el texto de .nudge-q, la frase del paso 2 ni avisos.
HUECO_JS = """()=>{const tb=document.querySelector('.tabs');let vb=innerHeight;if(tb&&getComputedStyle(tb).display!=='none')vb=innerHeight-tb.getBoundingClientRect().height;
 const x0=innerWidth/2-78,x1=innerWidth/2+78;
 const acts=[...document.querySelectorAll('#view button,#view input,#view select,#view textarea,#view a[href],#view [data-action],#view [role=button]')].map(e=>{const q=e.getBoundingClientRect();return {q,box:!/^(BUTTON|INPUT|SELECT|TEXTAREA|A)$/.test(e.tagName)&&q.height>100}}).filter(o=>!o.box).map(o=>o.q);
 const txt=[...document.querySelectorAll('#view .focus-title,#view .nudge-q,#wBudgetR .brk-note,[role=alert],.onb-err')].filter(e=>e.textContent.trim()).map(e=>e.getBoundingClientRect());
 const obs=acts.concat(txt).filter(q=>q.width>0&&q.height>0);
 for(let y=vb-14;y-50>=vb*.6;y-=2){if(!obs.some(q=>q.bottom>y-54&&q.top<y+4&&q.right>x0&&q.left<x1))return true;}return false}"""
MUESTRAS, PAUSA = 24, 150    # ≈ 3,6 s de muestreo (más la espera de cada evaluate), dentro de los 6,5 s que dura la píldora

# Una muestra: la píldora (si está a la vista), los renglones del texto de .nudge-q (Range), el cuadro de .nudge-q y el borde de arriba de las pestañas.
MUESTRA_JS = """()=>{const c=document.getElementById('moreCue');const R=r=>[Math.round(r.left*10)/10,Math.round(r.top*10)/10,Math.round(r.right*10)/10,Math.round(r.bottom*10)/10];
 let pill=null;if(c&&!c.hidden){const cs=getComputedStyle(c),r=c.getBoundingClientRect();if(cs.visibility!=='hidden'&&cs.display!=='none'&&+cs.opacity>0.05&&r.width>0&&r.height>0)pill=R(r);}
 const lines=[],boxes=[];for(const q of document.querySelectorAll('#view .nudge-q')){const b=q.getBoundingClientRect();if(b.width>0&&b.height>0)boxes.push(R(b));
   const g=document.createRange();g.selectNodeContents(q);for(const r of g.getClientRects())if(r.width>0&&r.height>0)lines.push(R(r));}
 const tb=document.querySelector('.tabs');let vb=innerHeight;if(tb&&getComputedStyle(tb).display!=='none'){const q=tb.getBoundingClientRect();if(q.height>0&&q.top>innerHeight/2)vb=q.top;}
 return {pill,lines,boxes,vb:Math.round(vb),sy:Math.round(scrollY)}}"""


def cruce(a, b):
    """Área (px²) donde se cruzan dos rectángulos [izq, arriba, der, abajo]; 0 si solo se tocan."""
    w = min(a[2], b[2]) - max(a[0], b[0]); h = min(a[3], b[3]) - max(a[1], b[1])
    return round(w * h, 1) if w > 0.5 and h > 0.5 else 0


def en_pantalla(rects, vb):
    """Algún renglón tiene parte arriba de las pestañas y debajo del borde de arriba de la pantalla."""
    return any(r[3] > 0 and r[1] < vb - 0.5 for r in rects)


# ================================================================ fila 13
async def medir13(nueva, W, H, clave, lang, tema):
    """Una combinación: carga Hoy con la tarjeta y mide la píldora contra el texto de la tarjeta en cada muestra."""
    # instalar: iPhone/Safari normal, bkAt de hace 7 días (la de copia no está por vencer); copia: instalada (standalone) para que la de instalar no salga
    if clave == 'inst_card':
        init, e = [], est(theme=tema, lang=lang, bkAt=fecha(-7))
    else:
        init, e = [STANDALONE_MM], est(theme=tema, lang=lang, bkAt=fecha(-40))
    ctx, pg, errs = await nueva(W=W, H=H, ua=UA['iphone_safari'], init=init, color_scheme=tema, locale='es-CR' if lang == 'es' else 'en-US')
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("(d)=>{localStorage.clear();for(const k in d)localStorage.setItem(k,d[k])}", {KEY_POR_DEFECTO: json.dumps(e)})
    await pg.goto(APP)                                       # carga nueva: la tarjeta sale (la bandera de «misma sesión» no existe en esta carga)
    ms = []; hueco = await pg.evaluate(HUECO_JS)            # con la página arriba del todo, recién cargada
    for _ in range(MUESTRAS):
        ms.append(await pg.evaluate(MUESTRA_JS)); await pg.wait_for_timeout(PAUSA)
    d = await tarjeta(pg, clave)
    vistas = [m for m in ms if m['pill']]
    con_texto = [m for m in vistas if en_pantalla(m['lines'], m['vb'])]
    cruces = []
    for i, m in enumerate(ms):
        if not m['pill']:
            continue
        a = max([cruce(m['pill'], r) for r in m['lines']] or [0]); b = max([cruce(m['pill'], r) for r in m['boxes']] or [0])
        if a or b:
            cruces.append({'muestra': i, 'pill': m['pill'], 'texto_px2': a, 'cuadro_px2': b, 'renglones': m['lines'], 'cuadro': m['boxes'], 'vb': m['vb']})
    r = {'tam': f'{W}x{H}', 'tarjeta': clave, 'lang': lang, 'tema': tema, 'muestras': len(ms), 'con_pildora': len(vistas), 'con_pildora_y_texto_en_pantalla': len(con_texto),
         'tarjeta_a_la_vista': bool(d.get('hay') and d.get('visible')), 'errores': errs,
         'ejemplo': {k: ms[0][k] for k in ('pill', 'lines', 'vb')} if not vistas else {k: vistas[0][k] for k in ('pill', 'lines', 'vb')},
         'cruces_con_el_texto': [c for c in cruces if c['texto_px2']][:3], 'cruces_solo_con_el_cuadro': [c['muestra'] for c in cruces if not c['texto_px2']][:5]}
    r['hueco'] = hueco
    r['cuenta'] = r['tarjeta_a_la_vista'] and len(con_texto) > 0
    r['cruza'] = any(c['texto_px2'] for c in cruces)
    await ctx.close()
    return r


async def c13(nueva):
    R = {}; combos = []
    for W, H in TAMANOS:
        for clave in ('inst_card', 'bk_card'):
            for lang in ('es', 'en'):
                for tema in ('light', 'dark'):
                    r = await medir13(nueva, W, H, clave, lang, tema)
                    combos.append(r)
                    k = f'{W}_{clave}_{lang}_{tema}'
                    # v7.64, 6m.1 m («Que se vaya», Wilmer, 19 oct, 21:31:00Z): en Hoy la píldora no sale nunca, así que 1A se cumple porque no hay píldora.
                    # Se pide que no salga, y como control que la tarjeta sí esté a la vista (si no, no se mide nada) donde antes contaba. Que la píldora sigue
                    # viva fuera de Hoy lo controla v764/q28.py (Deudas). Antes de 6m.1 m se pedía aquí que saliera (DEBEN_CONTAR) o que no hubiera hueco.
                    R[f'ok_13_{k}_no_sale_en_hoy'] = r['con_pildora'] == 0
                    if (W, clave) in DEBEN_CONTAR:
                        R[f'ok_control_13_{k}_tarjeta_a_la_vista'] = r['tarjeta_a_la_vista']
                    if r['cuenta'] or W in NO_CRUZA_SIEMPRE:
                        R[f'ok_13_{k}_pildora_no_cruza_el_texto'] = not r['cruza']
                    else:
                        R[f'info_13_{k}_no_cuenta'] = {'pildora': r['con_pildora'], 'tarjeta_a_la_vista': r['tarjeta_a_la_vista'], 'cruza': r['cruza'], 'ejemplo': r['ejemplo']}
                    R[f'errores_13_{k}'] = r.pop('errores')
    R['info_13_resumen'] = [{k: c[k] for k in ('tam', 'tarjeta', 'lang', 'tema', 'con_pildora', 'con_pildora_y_texto_en_pantalla', 'hueco', 'cuenta', 'cruza')} for c in combos]
    R['info_13_cruces'] = [{k: c[k] for k in ('tam', 'tarjeta', 'lang', 'tema', 'cruces_con_el_texto')} for c in combos if c['cruza']]
    R['info_13_solo_cuadro'] = [{k: c[k] for k in ('tam', 'tarjeta', 'lang', 'tema', 'cruces_solo_con_el_cuadro')} for c in combos if c['cruces_solo_con_el_cuadro'] and not c['cruza']]
    R['info_13_no_cuentan'] = [f"{c['tam']} {c['tarjeta']} {c['lang']} {c['tema']}" for c in combos if not c['cuenta']]
    R['ok_control_13_la_tarjeta_se_ve_en_alguna'] = any(c['tarjeta_a_la_vista'] for c in combos)
    return R


# ================================================================ ayudas de 14 y 15
async def bajar_respaldo(nueva, estado_origen, **kw):
    """Un teléfono con `estado_origen`: Ajustes › Más › «Descargar respaldo»; devuelve el archivo (dict) tal como se bajó."""
    ctx, pg, errs = await nueva(**kw)
    await con_estado(pg, estado_origen)
    await mas(pg)
    nom, txt_ = await descarga(pg, lambda: pg.click('#sheet [data-action=backup]'))
    await ctx.close()
    assert nom, 'no bajó el respaldo: ' + str(txt_)
    return json.loads(txt_)


async def restaurar_ui(pg, nombre, mime, contenido):
    """Ajustes › Más › «Restaurar un respaldo»: el selector de archivos de verdad (Chromium no filtra por accept), el archivo con `nombre` y `mime`, y la
    confirmación si sale. Devuelve (confirmó, texto del aviso que salió en los siguientes ~1,2 s)."""
    await mas(pg)
    async with pg.expect_file_chooser(timeout=6000) as fc:
        await pg.click('#sheet [data-action=restore]')
    ch = await fc.value
    cuerpo = contenido if isinstance(contenido, (bytes, bytearray)) else (contenido if isinstance(contenido, str) else json.dumps(contenido, ensure_ascii=False)).encode('utf-8')
    await ch.set_files({'name': nombre, 'mimeType': mime, 'buffer': cuerpo})
    aviso, c = '', False
    for _ in range(8):
        await pg.wait_for_timeout(150)
        if await pg.locator('#confirmYes').count() and await pg.is_visible('#confirmYes'):
            c = await confirmar(pg); break
        aviso = await pg.evaluate("()=>{const e=document.getElementById('toast');return e&&e.classList.contains('on')?e.textContent:''}") or aviso
    if c:
        await pg.wait_for_timeout(300)
        aviso = await pg.evaluate("()=>{const e=document.getElementById('toast');return e&&e.classList.contains('on')?e.textContent:''}") or aviso
    return c, aviso


def nombres(d):
    return [x['name'] for x in d]


async def deudas(pg):
    return await pg.evaluate("()=>S.debts.map(x=>x.name)")


def sin_nudge(v):
    """«Ausente»: no existe, es null o no trae ninguna de las dos fechas."""
    return v == '__ausente__' or v is None or (isinstance(v, dict) and not v.get('inst') and not v.get('bk'))


# ================================================================ fila 14
async def c14(nueva):
    R = {}
    base = await bajar_respaldo(nueva, est(bkAt=fecha(-5)))
    base['debts'] = [dict(x, name='Archivo ' + x['name']) for x in base['debts']]      # para ver que el archivo entró
    quiere = nombres(base['debts'])
    R['info_14_archivo_de_prueba_deudas'] = quiere
    ctx, pg, errs = await nueva()
    await con_estado(pg, est())
    acc = await pg.get_attribute('#restoreFile', 'accept')
    R['info_14_accept'] = acc
    R['ok_14_accept_exacto'] = acc == ACCEPT                                              # lo único que puede fallar (Chromium no filtra al poner el archivo)
    R['errores_14_attr'] = errs; await ctx.close()
    # los controles: dos respaldos buenos con nombres y tipos genéricos se restauran
    casos = [('sin_extension_octet_stream', 'respaldo-de-whatsapp', 'application/octet-stream'), ('txt_text_plain', 'respaldo.txt', 'text/plain')]
    for nom, archivo, mime in casos:
        ctx, pg, errs = await nueva()
        await con_estado(pg, est())
        R[f'ok_control_14_{nom}_antes_no_estaba'] = await deudas(pg) != quiere
        c, aviso = await restaurar_ui(pg, archivo, mime, base)
        await a_hoy(pg)
        R[f'info_14_{nom}_confirmo'] = c; R[f'info_14_{nom}_aviso'] = aviso
        R[f'ok_14_{nom}_se_restaura'] = c and await deudas(pg) == quiere
        g = await estado_guardado(pg)
        R[f'ok_14_{nom}_queda_guardado'] = nombres((g or {}).get('debts', [])) == quiere
        R[f'errores_14_{nom}'] = errs; await ctx.close()
    # un .txt que no es respaldo: error de siempre, nada cambia, ni se pide confirmar
    for lang in ('es', 'en'):
        for nom, contenido in (('texto', 'hola, esto no es un respaldo de Homecoming\n'), ('json_ajeno', '{"hola": 1, "otra": [1, 2, 3]}')):
            ctx, pg, errs = await nueva(locale='es-CR' if lang == 'es' else 'en-US')
            await con_estado(pg, est(lang=lang))
            antes = await pg.evaluate("()=>JSON.stringify(S)"); ls0 = await pg.evaluate("(k)=>localStorage.getItem(k)", KEY_POR_DEFECTO)
            c, aviso = await restaurar_ui(pg, 'notas.txt', 'text/plain', contenido)
            malo = await pg.evaluate("(l)=>I18N[l].restore_bad", lang)
            k = f'{lang}_{nom}'
            R[f'info_14_rechazo_{k}_aviso'] = aviso
            R[f'ok_14_rechazo_{k}_dice_el_error_de_siempre'] = aviso == malo and bool(malo)
            R[f'ok_14_rechazo_{k}_no_pide_confirmar'] = c is False
            R[f'ok_14_rechazo_{k}_los_datos_no_cambian'] = await pg.evaluate("()=>JSON.stringify(S)") == antes and await pg.evaluate("(k)=>localStorage.getItem(k)", KEY_POR_DEFECTO) == ls0
            R[f'errores_14_rechazo_{k}'] = errs; await ctx.close()
    return R


# ================================================================ fila 15
async def c15(nueva):
    R = {}
    ayer = fecha(-1)
    # el archivo: se baja de verdad en «otro teléfono» el día de hoy (con nudge.inst de ayer, que lo trae el teléfono de origen) y se dejan las tres fechas
    # tal como las pide el spec: nudge.inst de ayer, nudge.bk y bkAt de hoy
    archivo = await bajar_respaldo(nueva, est(bkAt=fecha(-3), nudge={'inst': ayer}), ua=UA['iphone_safari'])
    R['info_15_archivo_bajado_trae'] = {'bkAt': archivo.get('bkAt'), 'nudge': archivo.get('nudge')}
    archivo['debts'] = [dict(x, name='Del otro ' + x['name']) for x in archivo['debts']]
    archivo['bkAt'] = HOY; archivo['nudge'] = {'inst': ayer, 'bk': HOY}
    quiere = nombres(archivo['debts'])

    # (a) teléfono nuevo: iPhone/Safari, sin standalone, bienvenida hecha de verdad y sin nudge
    ctx, pg, errs = await nueva(ua=UA['iphone_safari'])
    await bienvenida(pg)
    R['ok_control_15a_antes_sin_nudge'] = sin_nudge(await S(pg, 'nudge'))
    R['ok_control_15a_antes_no_tiene_el_archivo'] = await deudas(pg) != quiere
    c, aviso = await restaurar_ui(pg, 'respaldo.json', 'application/json', archivo)
    R['info_15a_confirmo'] = c; R['info_15a_aviso'] = aviso
    R['ok_15a_se_restauro'] = c and await deudas(pg) == quiere
    await recargar(pg); await a_hoy(pg)
    R['15a_tarjetas'] = {k: await sale(pg, k) for k in ('inst_card', 'bk_card')}
    R['ok_15a_carga_siguiente_sale_ponela_en_tu_inicio'] = R['15a_tarjetas']['inst_card']
    R['15a_bkAt'] = await S(pg, 'bkAt'); R['15a_nudge'] = await S(pg, 'nudge')
    R['ok_15a_bkAt_es_el_del_archivo'] = es_dia(R['15a_bkAt'], HOY)
    R['ok_15a_nudge_sigue_ausente'] = sin_nudge(R['15a_nudge'])
    g = await estado_guardado(pg) or {}
    R['ok_15a_nudge_ausente_tambien_en_lo_guardado'] = sin_nudge(g.get('nudge', '__ausente__')) and es_dia(g.get('bkAt'), HOY)
    R['errores_15a'] = errs; await ctx.close()

    # control, misma corrida: un teléfono sin restaurar y con las mismas fechas que trae el archivo NO ve la tarjeta; sin esas fechas, sí
    ctx, pg, errs = await nueva(ua=UA['iphone_safari'])
    await con_estado(pg, est(bkAt=HOY, nudge={'inst': ayer, 'bk': HOY})); await a_hoy(pg)
    R['ok_control_15_con_las_fechas_del_archivo_sin_restaurar_no_sale'] = not await sale(pg, 'inst_card')
    R['errores_15_control_con_fechas'] = errs; await ctx.close()
    ctx, pg, errs = await nueva(ua=UA['iphone_safari'])
    await con_estado(pg, est(bkAt=HOY)); await a_hoy(pg)
    R['ok_control_15_sin_esas_fechas_si_sale'] = await sale(pg, 'inst_card')
    R['errores_15_control_sin_fechas'] = errs; await ctx.close()

    # (b) el mismo teléfono, con nudge.inst y nudge.bk propios; el archivo trae otras fechas
    propio = con_yp({'inst': fecha(-10), 'bk': fecha(-9)})  # v7.114 · spec 6bo.9 punto 3: el suyo, con «¿Ya pagaste?» ya contestada (ver est() en v762test.py)
    ctx, pg, errs = await nueva(ua=UA['iphone_safari'])
    await con_estado(pg, est(bkAt=fecha(-20), nudge=dict(propio)))
    R['ok_control_15b_antes_tiene_lo_propio'] = await S(pg, 'nudge') == propio
    R['ok_control_15b_antes_la_tarjeta_sale'] = await sale(pg, 'inst_card')          # sus fechas dejan la puerta abierta
    c, aviso = await restaurar_ui(pg, 'respaldo.json', 'application/json', archivo)
    R['info_15b_confirmo'] = c
    R['ok_15b_se_restauro'] = c and await deudas(pg) == quiere
    R['15b_nudge_despues'] = await S(pg, 'nudge')
    R['ok_15b_quedan_las_fechas_propias'] = R['15b_nudge_despues'] == propio
    R['ok_15b_bkAt_es_el_del_archivo'] = es_dia(await S(pg, 'bkAt'), HOY)
    await recargar(pg); await a_hoy(pg)
    R['ok_15b_tras_recargar_siguen_las_propias'] = await S(pg, 'nudge') == propio and (await estado_guardado(pg) or {}).get('nudge') == propio
    R['ok_15b_con_sus_fechas_la_tarjeta_sale'] = await sale(pg, 'inst_card')           # con las del archivo (inst ayer) la puerta de 7 días la tendría cerrada
    R['errores_15b'] = errs; await ctx.close()

    # (b2) al revés: lo propio es reciente (cierra la puerta) y el archivo trae fechas viejas (la abrirían): cuentan las propias
    propio2 = con_yp({'inst': fecha(-2), 'bk': fecha(-2)})  # v7.114 · spec 6bo.9 punto 3, como arriba
    viejo = dict(archivo, bkAt=fecha(-20), nudge={'inst': fecha(-20), 'bk': fecha(-20)})
    ctx, pg, errs = await nueva(ua=UA['iphone_safari'])
    await con_estado(pg, est(bkAt=fecha(-20), nudge=dict(propio2)))
    R['ok_control_15b2_antes_no_sale'] = not await sale(pg, 'inst_card')
    c, aviso = await restaurar_ui(pg, 'respaldo.json', 'application/json', viejo)
    R['ok_15b2_se_restauro'] = c and await deudas(pg) == quiere
    await recargar(pg); await a_hoy(pg)
    R['15b2_nudge_despues'] = await S(pg, 'nudge')
    R['ok_15b2_quedan_las_fechas_propias'] = R['15b2_nudge_despues'] == propio2
    R['ok_15b2_con_sus_fechas_la_tarjeta_sigue_escondida'] = not await sale(pg, 'inst_card')
    R['errores_15b2'] = errs; await ctx.close()
    return R


CASOS = [('13', c13), ('14', c14), ('15', c15)]


async def principal():
    fallan = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)

        async def nueva(W=390, H=844, reloj=RELOJ, locale='es-CR', reducir=True, init=(), ua=None, **kw):
            o = dict(viewport={'width': W, 'height': H}, locale=locale, service_workers='block', timezone_id='America/Costa_Rica',
                     reduced_motion='reduce' if reducir else 'no-preference', accept_downloads=True)
            if ua:
                o['user_agent'] = ua
            o.update(kw)
            ctx = await b.new_context(**o)
            ctx.set_default_timeout(10000); ctx.set_default_navigation_timeout(45000)
            for s in init:
                await ctx.add_init_script(s)
            pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
            if reloj:
                await pg.clock.install(time=reloj)
            await pg.goto(APP); await esperar(pg, 700)
            return ctx, pg, errs

        for nombre, fn in CASOS:
            if SOLO and nombre not in SOLO:
                continue
            try:
                R = await fn(nueva)
            except Exception as ex:
                R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:400],
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'abc762' in l][-4:]}
            malos = [k for k, v in R.items() if k.startswith(('ok_', 'ok_control_')) and not v]
            if 'excepcion' in R:
                malos.append('excepcion')
            errs = [x for k, v in R.items() if k.startswith('errores') for x in (v or [])]
            if errs:
                malos.append('errores de consola')
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos)
            print(json.dumps({'caso': nombre, 'app': FUENTE, **R}, ensure_ascii=False)); sys.stdout.flush()
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': 'abc762', 'fallan': fallan}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, 'abc762 falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(principal())
