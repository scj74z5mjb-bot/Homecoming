"""c11-hojas · 6u.4 pantallas 2, 2b, 3, 4 y 6, y 6u.3 (la hoja de un gasto y «Anotar a mano» en 2 × 3): lo que la persona toca y lo que ve.
Las hojas no tienen ids en 6u.6: se reconocen por sus textos de 6u.5 (que la prueba lee del diccionario de la app) y se tocan por lo que dicen.

  grupo        la hoja de un grupo: nombre, «Te quedan {r} de {a}», «¿Cuánto gastaste?», «Anotar en {grupo}», «Lo último» (los 2 más recientes del período) y
               «Ver los {n} gastos ›» solo con más de 2 gastos (1A, 29 oct: con 1 o 2 no sale); sin gastos no hay «Lo último» ni «Ver los»; un grupo pasado dice su −{x}
  anotar       «Anotar lleva 2 toques y el monto»: el gasto entra en ese grupo con la fecha de hoy, sale «Anotado: {monto}», la pantalla cuadra con el modelo;
               con el campo vacío, en 0 o con letras no se anota nada
  lista        2b: título con el nombre y el total del período, solo los gastos del período de ese grupo, del más nuevo al más viejo, con la fecha en palabras,
               el monto y «›»; sin «Pegar lo del banco»; la fila de «Otros» abre la suya
  gasto        la hoja de un gasto: los 5 grupos y «Otros» en 2 × 3 (Otros al final); cambiar de grupo, tocar el marcado lo deja en «Otros», quitar pide confirmar
  mano         «Anotar a mano»: los 5 grupos y «Otros» en 2 × 3; sin grupo va a «Otros»; con grupo, a ese grupo; tocar el elegido otra vez lo suelta
  repartir     3: «Cuánto va a cada grupo»: título y frase, un nombre, un botón de color de 48 px y un campo por grupo con lo guardado, «Lo básico al mes {M}» que
               se suma mientras escribís, «Guardar» (cambia S.essentials y los grupos), con la suma en 0 no guarda, el nombre se cambia (tope 30; vacío = de fábrica)
  color        4: «Color de {grupo}»: 5 círculos con su nombre, el elegido con borde de 3 px en --text, nunca el azul de la barra; elegir y «Listo» vuelve; se guarda con «Guardar»
  desde_B0     5 y B0: la hoja abre con los montos guardados ya escritos y «Hoy tenés {ess} de lo básico.» (6ad.3: se abre desde la puerta
               «Repartí…» [data-action="bg-split"], porque el centro de la tarjeta B0 ahora es el número)
  puertas      6: la fila «Anotá lo que gastás» de la hoja «Lo básico» lleva a la tarjeta; con el PRO apagado sigue como hoy («Activar el PRO»)
Con la v7.70.4 falla: «bgState no existe».
"""
import os as _o_pegar  # v7.100 (spec 6az.8): «Pegar lo del banco» escondido en la beta; esta prueba lo enciende con window.HC_PEGAR
for _k in ('V764_INIT', 'V780_INIT', 'V790_INIT'):
    _o_pegar.environ.setdefault(_k, _o_pegar.path.join(_o_pegar.path.dirname(_o_pegar.path.abspath(__file__)), *(['..'] if _o_pegar.path.basename(_o_pegar.path.dirname(_o_pegar.path.abspath(__file__))) != 'pruebas' else []), 'pegar_init.js'))
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v780 import *  # noqa: E402,F401,F403
from _v780 import _rgb_de_hex  # noqa: E402
from _rev780 import aplicar_estado, revisar_actual  # noqa: E402
from _ui780 import hoja, tocar, escribir, teclear, afuera, confirmar, estado_s, tocar_caja, tocar_fila, tocar_48, cerrar_todo, tocar_en_tarjeta, tarjeta_fuera, textos_cajitas, abrir_lo_basico  # noqa: E402

HOY_ISO = '2026-10-28'
CASA = [('a', '2026-10-24', 150000, 'ALQUILER'), ('b', '2026-10-25', 20000, ''), ('c', '2026-10-26', 35000, 'PALI'), ('d', '2026-10-27', 12000, '')]


def estado_flujo():
    g = [gasto(f'c{i}', d, a, 'casa', m) for i, (_, d, a, m) in enumerate(CASA)]
    g.append(gasto('antes', '2026-10-23', 99999, 'casa', 'VIEJO'))                   # antes del pago (24): no cuenta
    g += [gasto('co1', '2026-10-26', 40000, 'comida', ''), gasto('fa1', '2026-10-25', 8000, 'familia', ''), gasto('fa2', '2026-10-27', 9000, 'familia', ''),
          gasto('gu1', '2026-10-26', 120000, 'gustos', 'CINE'), gasto('ot1', '2026-10-27', 15000, OTROS, 'CAFE'), gasto('ot2', '2026-10-25', 5000, OTROS, '')]
    return est_base(grp=grp_de(MAQUETA_A, nombres={'casa': 'Mi casa'}), gastos=g)


def _ver_gastos(h):
    """Los botones de la hoja de un grupo que llevan a la lista de gastos: «Ver los {n} gastos ›» (o el viejo «Ver el gasto ›»)."""
    return [b['texto'] for b in h.get('botones', []) if '›' in b['texto'] and ('Ver los' in b['texto'] or 'Ver el gasto' in b['texto'])]


LLEGO = """()=>{const sh=document.getElementById('sheet');const c=document.getElementById('bgCard');const r=c?c.getBoundingClientRect():null;
  const fuera=!!c&&c.classList.contains('tp-fuera'),hb=document.getElementById('sheetBody');
  const cajas=c?[...c.querySelectorAll('.bg-caj > button.cajita')].map(x=>'#'+x.id):[],src=hb?[...hb.querySelectorAll('.tp-rows > .row-btn[data-tp-src]')].map(x=>x.getAttribute('data-tp-src')):[];
  return {hoja:!!sh&&sh.classList.contains('open'),tab:tab,enPantalla:!!r&&r.width>0&&r.bottom>0&&r.top<innerHeight,fuera,
    hojaBasico:!!sh&&sh.classList.contains('open')&&cajas.length>0&&cajas.every(x=>src.includes(x))}}"""


def llego_ok(ll):
    """80-Q5: «Lo básico» lleva a la tarjeta. v8, fila 35 (spec 6v8.1 punto 1): con la tarjeta fuera de la pantalla, lleva a la hoja «Lo básico hasta tu día de
    pago» con una fila por cada cajita de la tarjeta, en Tu plata. Con la tarjeta a la vista (v7.114), sin hoja y con la tarjeta en pantalla."""
    if ll.get('fuera'):
        return ll['tab'] == 'savings' and ll['hojaBasico']
    return (not ll['hoja']) and ll['tab'] == 'savings' and ll['enPantalla']


async def _puerta_tu_mes(pg):
    """80-Q5: la fila «Lo básico» de «Tu mes» (#payOrder) lleva a la tarjeta: sin hoja abierta, en Tu plata, con la tarjeta a la vista."""
    await aplicar_estado(pg, estado_flujo(), RELOJ)
    if not await pg.evaluate("()=>!!document.querySelector('#payOrder [data-action=ess]')"):
        return False
    await pg.locator('#payOrder [data-action=ess]').first.scroll_into_view_if_needed()
    await pg.click('#payOrder [data-action=ess]'); await esperar(pg, 800)
    ll = await pg.evaluate(LLEGO)
    await cerrar_todo(pg)
    return llego_ok(ll)


JS_TOAST = "()=>{const t=document.getElementById('toast');return t?t.textContent.trim():''}"
JS_ESTADO = "()=>JSON.parse(JSON.stringify({g:(S.pro&&S.pro.g)||[],grp:(S.pro&&S.pro.grp)||null,ess:S.essentials}))"


async def abrir_tab(pg, est):
    await aplicar_estado(pg, est, RELOJ)


async def sheet_texto(pg):
    return (await hoja(pg)).get('texto', '')


async def filas_con_monto(pg):
    h = await hoja(pg)
    return h, [a_num(f['monto']) for f in h.get('filas', []) if a_num(f['monto']) is not None]


def parejas_2x3(h):
    """Los chips de grupo de una hoja (botones con aria-pressed): 6, en 2 columnas y 3 filas, el último abajo a la derecha."""
    ch = [b for b in h.get('botones', []) if b['pressed'] is not None]
    if len(ch) != 6:
        return False, f'hay {len(ch)} botones con aria-pressed, no 6'
    xs = sorted({round(b['r'][0]) for b in ch}); ys = sorted({round(b['r'][1]) for b in ch})
    if len(xs) != 2 or len(ys) != 3:
        return False, f'no es 2 × 3: columnas {xs}, filas {ys}'
    ult = max(ch, key=lambda b: (round(b['r'][1]), b['r'][0]))
    return True, ult['texto']


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(est=estado_flujo(), arriba=False)
    D = await diccionario(pg)
    if not await requiere(pg, R, ('bgState',)):
        R['errores'] = errs
        return R
    T = lambda kk, **v: tx(D, 'es', kk, **v)   # noqa: E731
    dw = lambda iso: pg.evaluate("(d)=>dateWords(d)", iso)   # noqa: E731  (la función de fechas en palabras que la v7.70.4 ya tenía)

    # ---------------- grupo
    await abrir_tab(pg, estado_flujo())
    bs = await pg.evaluate("()=>bgState()")
    casa = next(x for x in bs['grp'] if x['id'] == 'casa')
    R['ok_grupo_el_estado_es_el_esperado'] = casa['s'] == 217000 and casa['r'] == 83000
    await tocar_caja(pg, 'casa')
    h, montos = await filas_con_monto(pg)
    R['ok_grupo_abre_una_hoja'] = bool(h.get('abierta'))
    R['ok_grupo_nombre_en_el_titulo'] = 'Mi casa' in h.get('titulo', '') or 'Mi casa' in h.get('texto', '')[:60]
    R['ok_grupo_te_quedan_de'] = hay(T('bg_left_of', left='₡83,000', amount='₡300,000'), h.get('texto', ''))
    R['ok_grupo_cuanto_gastaste'] = hay(T('pf_hand_q'), h.get('texto', ''))
    btn = [b['texto'] for b in h.get('botones', [])]
    R['ok_grupo_boton_anotar_en'] = any(hay(T('bg_log', group='Mi casa'), b) for b in btn)
    R['ok_grupo_lo_ultimo'] = hay(T('bg_last'), h.get('texto', ''))
    R['ok_grupo_dos_mas_recientes_en_orden'] = montos == [12000, 35000]
    R['ok_grupo_ver_los_4_gastos'] = any(hay(T('bg_all', n=4), b) and '›' in b for b in btn)
    R['ok_grupo_no_cuenta_el_de_antes_del_pago'] = '99,999' not in h.get('texto', '')
    R['ok_grupo_hay_barrita'] = await pg.evaluate("""()=>{const sh=document.getElementById('sheet');return [...sh.querySelectorAll('*')].some(e=>{const r=e.getBoundingClientRect();return r.width>40&&r.height>=3&&r.height<=14&&(e.children.length>0||e.tagName==='PROGRESS')&&!(e.textContent||'').trim()})}""")
    await cerrar_todo(pg)
    # sin gastos
    await tocar_caja(pg, 'pasajes')
    h = await hoja(pg)
    btn = [b['texto'] for b in h.get('botones', [])]
    R['ok_grupo_sin_gastos_sin_lo_ultimo'] = not hay(T('bg_last'), h.get('texto', ''))
    R['ok_grupo_sin_gastos_sin_ver_los'] = not any(hay(T('bg_all', n=0), b) or hay(T('bg_all', n='').replace('  ', ' '), b) for b in btn) and not hay('Ver los', h.get('texto', ''))
    R['ok_grupo_sin_gastos_igual_se_puede_anotar'] = any(hay(T('bg_log', group='Pasajes o gasolina'), b) for b in btn)
    await cerrar_todo(pg)
    # un gasto: «Lo último» con una fila. 6u.4 2 (1A, 29 oct 08:14:42Z): «solo con más de 2 gastos, "Ver los {n} gastos ›"; con 1 o 2 ya están todos
    # en "Lo último"». `bg_all_one` salió del diccionario (6u.1, última línea de «Decidido»): con 1 gasto no sale ningún «Ver…gastos ›»
    await tocar_caja(pg, 'comida')
    h, montos = await filas_con_monto(pg)
    R['ok_grupo_un_gasto_una_fila'] = montos == [40000]
    R['ok_1A_grupo_un_gasto_no_trae_Ver_gastos'] = not _ver_gastos(h)
    R['ok_1A_grupo_un_gasto_no_dice_Ver_los_1_gastos'] = not any(hay(T('bg_all', n=1), b['texto']) for b in h.get('botones', []))
    await cerrar_todo(pg)
    # dos gastos (misma regla: 6u.4 2, «con 1 o 2 ya están todos en "Lo último"»)
    await tocar_caja(pg, 'familia')
    h, montos = await filas_con_monto(pg)
    R['ok_grupo_dos_gastos_orden'] = montos == [9000, 8000]
    R['ok_1A_grupo_dos_gastos_no_trae_Ver_gastos'] = not _ver_gastos(h)
    R['ok_1A_grupo_dos_gastos_no_dice_Ver_los_2_gastos'] = not any(hay(T('bg_all', n=2), b['texto']) for b in h.get('botones', []))
    await cerrar_todo(pg)
    # tres gastos: el borde de «más de 2» (6u.4 2); el botón sale y lleva a la lista (2b) con las tres filas
    e3 = estado_flujo(); e3['pro']['g'] = [x for x in e3['pro']['g'] if x['id'] != 'xc0']
    n_casa3 = len([x for x in e3['pro']['g'] if x['k'] == 'casa' and x['d'] >= '2026-10-24'])
    await aplicar_estado(pg, e3, RELOJ)
    await tocar_caja(pg, 'casa')
    h, montos = await filas_con_monto(pg)
    R['ok_1A_borde_casa_con_3_gastos_en_el_periodo'] = n_casa3 == 3
    R['ok_1A_grupo_tres_gastos_dice_Ver_los_3_gastos'] = any(hay(T('bg_all', n=3), b['texto']) and '›' in b['texto'] for b in h.get('botones', []))
    if await tocar(pg, T('bg_all', n=3), exacto=False):
        hl3 = await hoja(pg)
        R['ok_1A_grupo_tres_gastos_Ver_los_3_abre_la_lista_con_tres_filas'] = bool(hl3.get('abierta')) and len(hl3.get('filas', [])) == 3
    else:
        R['ok_1A_grupo_tres_gastos_Ver_los_3_abre_la_lista_con_tres_filas'] = False
    await cerrar_todo(pg)
    await aplicar_estado(pg, estado_flujo(), RELOJ)
    # pasado
    await tocar_caja(pg, 'gustos')
    h = await hoja(pg)
    R['ok_grupo_pasado_dice_su_menos'] = '−₡30,000' in h.get('texto', '')
    # 80-Q2 (6u.5b): con r < 0 la hoja no dice «Te quedan −₡30,000 de…» sino «−₡30,000 te pasaste de ₡90,000» (bg_over_of), como la tarjeta
    R['ok_grupo_pasado_80Q2_dice_menos_te_pasaste_de_el_monto'] = hay('−₡30,000 ' + T('bg_over_of', amount='₡90,000'), h.get('texto', ''))
    R['ok_grupo_pasado_80Q2_no_dice_Te_quedan'] = not hay('Te quedan', h.get('texto', '')) and not hay(T('bg_left_of', left='−₡30,000', amount='₡90,000'), h.get('texto', ''))
    await cerrar_todo(pg)

    # ---------------- anotar (2 toques y el monto)
    await abrir_tab(pg, estado_flujo())
    antes = await pg.evaluate(JS_ESTADO)
    X0 = (await pg.evaluate("()=>bgState()"))['X']
    await tocar_caja(pg, 'casa')                                   # toque 1
    ok_campo = await escribir(pg, 0, '12500')
    R['ok_anotar_hay_campo_de_monto'] = ok_campo
    ok_btn = await tocar(pg, T('bg_log', group='Mi casa'), exacto=False, espera=500)       # toque 2
    R['ok_anotar_hay_boton'] = ok_btn
    despues = await pg.evaluate(JS_ESTADO)
    nuevos = [x for x in despues['g'] if x['id'] not in {y['id'] for y in antes['g']}]
    R['ok_anotar_un_gasto_nuevo'] = len(nuevos) == 1
    if len(nuevos) == 1:
        n = nuevos[0]
        R['ok_anotar_en_casa_12500_con_fecha_de_hoy'] = (n['k'], n['a'], n['d']) == ('casa', 12500, HOY_ISO)
    R['ok_anotar_aviso_Anotado'] = hay(T('pp_added', amount='₡12,500'), await pg.evaluate(JS_TOAST))
    R['info_anotar_la_hoja_se_cierra'] = not (await hoja(pg)).get('abierta')
    bs = await pg.evaluate("()=>bgState()")
    R['ok_anotar_X_baja_12500'] = bs['X'] == X0 - 12500
    await cerrar_todo(pg)
    dif, m, rd, est2 = await revisar_actual(pg, RELOJ, D, etiqueta='[después de anotar] ')
    R['ok_anotar_la_pantalla_cuadra_con_el_modelo'] = m['ok'] and not dif.d
    if dif.d:
        R['info_anotar_dif'] = {k: [str(x) for x in v[:2]] for k, v in dif.d.items()}
    for nombre, v in (('vacio', ''), ('cero', '0'), ('letras', 'abc')):
        n0 = len((await pg.evaluate(JS_ESTADO))['g'])
        await tocar_caja(pg, 'casa')
        if v:
            await escribir(pg, 0, v)
        await tocar(pg, T('bg_log', group='Mi casa'), exacto=False, espera=400)
        n1 = len((await pg.evaluate(JS_ESTADO))['g'])
        R[f'ok_anotar_{nombre}_no_anota'] = n1 == n0
        await cerrar_todo(pg)

    # ---------------- lista (2b)
    await abrir_tab(pg, estado_flujo())
    await tocar_caja(pg, 'casa')
    R['ok_lista_se_llega_con_Ver_los'] = await tocar(pg, T('bg_all', n=4), exacto=False)
    h, montos = await filas_con_monto(pg)
    R['ok_lista_titulo_es_el_grupo'] = 'Mi casa' in h.get('titulo', '')
    R['ok_lista_total_del_periodo'] = '₡217,000' in h.get('texto', '')
    R['ok_lista_cuatro_filas_del_mas_nuevo_al_mas_viejo'] = montos == [12000, 35000, 20000, 150000]
    R['ok_lista_sin_el_de_antes_del_pago'] = '99,999' not in h.get('texto', '') and 'VIEJO' not in h.get('texto', '')
    filas = h.get('filas', [])
    fechas = [await dw(d) for _, d, _, _ in reversed(CASA)]
    R['ok_lista_fecha_en_palabras_monto_y_chevron'] = len(filas) == 4 and all(hay(f, fi['texto']) and '›' in fi['texto'] for f, fi in zip(fechas, filas))
    R['ok_lista_comercio_o_el_grupo'] = (len(filas) == 4 and 'PALI' in filas[1]['texto'].upper() and 'ALQUILER' in filas[3]['texto'].upper()
                                         and hay('Mi casa', filas[0]['texto']) and hay('Mi casa', filas[2]['texto']))
    R['ok_lista_sin_pegar_lo_del_banco'] = not hay(T('pf_paste'), h.get('texto', ''))
    # Otros
    await cerrar_todo(pg)
    await tocar_en_tarjeta(pg, '#bgOther')
    h, montos = await filas_con_monto(pg)
    R['ok_lista_otros_titulo_y_total'] = hay(T('bg_other'), h.get('titulo', '')) and '₡20,000' in h.get('texto', '')
    R['ok_lista_otros_filas_en_orden'] = montos == [15000, 5000]
    R['ok_lista_otros_sin_pegar'] = not hay(T('pf_paste'), h.get('texto', ''))
    await cerrar_todo(pg)

    # ---------------- gasto
    await abrir_tab(pg, estado_flujo())
    await tocar_caja(pg, 'casa')
    await tocar(pg, T('bg_all', n=4), exacto=False)
    await tocar_fila(pg, 0)                                            # el de ₡12,000
    h = await hoja(pg)
    R['ok_gasto_abre_su_hoja'] = bool(h.get('abierta')) and '₡12,000' in h.get('texto', '')
    ok23, ultimo = parejas_2x3(h)
    R['ok_gasto_grupos_en_2x3'] = ok23
    R['ok_gasto_Otros_al_final'] = ok23 and hay(T('bg_other'), ultimo)
    marcado = [b['texto'] for b in h.get('botones', []) if b['pressed'] == 'true']
    R['ok_gasto_marcado_es_su_grupo'] = len(marcado) == 1 and hay('Mi casa', marcado[0])
    R['ok_gasto_sin_Sin_grupo'] = not hay('Sin grupo', h.get('texto', ''))
    gid = next(x['id'] for x in (await pg.evaluate(JS_ESTADO))['g'] if x['a'] == 12000)
    k_de = lambda: pg.evaluate("(i)=>{const x=S.pro.g.find(y=>y.id===i);return x?x.k:null}", gid)   # noqa: E731
    await tocar(pg, 'Comida', exacto=True)
    R['ok_gasto_cambiar_de_grupo'] = await k_de() == 'comida'
    bs = await pg.evaluate("()=>bgState()")
    c = {x['id']: x for x in bs['grp']}
    R['ok_gasto_cambiar_mueve_lo_gastado'] = c['casa']['s'] == 205000 and c['comida']['s'] == 52000
    h = await hoja(pg)
    marcado = [b['texto'] for b in h.get('botones', []) if b['pressed'] == 'true']
    R['ok_gasto_la_hoja_sigue_con_el_nuevo_marcado'] = bool(h.get('abierta')) and len(marcado) == 1 and hay('Comida', marcado[0])
    await tocar(pg, 'Comida', exacto=True)                              # el marcado
    R['ok_gasto_tocar_el_marcado_lo_deja_en_Otros'] = await k_de() == 'otros'
    bs = await pg.evaluate("()=>bgState()")
    R['ok_gasto_Otros_sube_G'] = bs['O'] == 20000 + 12000 and bs['G'] == 32000
    await tocar(pg, T('bg_other'), exacto=True)
    R['info_gasto_tocar_Otros_estando_en_Otros_queda'] = await k_de()
    await tocar(pg, 'Gustitos', exacto=True)
    R['ok_gasto_de_Otros_a_un_grupo'] = await k_de() == 'gustos'
    await tocar(pg, T('remove_short'), exacto=False, espera=500)
    pregunta = await pg.evaluate("()=>{const c=document.getElementById('confirm');return c&&c.classList.contains('open')?c.innerText.replace(/\\s+/g,' '):null}")
    R['ok_gasto_quitar_pide_confirmar'] = pregunta is not None and hay(T('pp_rm_q', amount='₡12,000'), pregunta)
    if pregunta is not None:
        await confirmar(pg, 600)
    R['ok_gasto_quitar_lo_saca'] = gid not in [x['id'] for x in (await pg.evaluate(JS_ESTADO))['g']]
    # 80-Q11 (6u.5b): después de confirmar, «Quitar» vuelve a la hoja de donde se abrió (aquí, la lista de Mi casa), ya sin ese gasto
    hq = await hoja(pg)
    R['ok_gasto_quitar_80Q11_vuelve_a_la_lista_de_donde_se_abrio'] = bool(hq.get('abierta')) and 'Mi casa' in hq.get('titulo', '') and len(hq.get('filas', [])) == 3
    dif, m, rd, est2 = await revisar_actual(pg, RELOJ, D, etiqueta='[después de quitar] ')
    R['ok_gasto_la_pantalla_cuadra_con_el_modelo'] = m['ok'] and not dif.d
    await cerrar_todo(pg)

    # ---------------- 80-Q11 con calma: la lista del grupo y la de «Otros» vuelven con el total nuevo; abierta sola, se cierra
    await abrir_tab(pg, estado_flujo())
    await tocar_caja(pg, 'casa')
    await tocar(pg, T('bg_all', n=4), exacto=False)
    await tocar_fila(pg, 0)                                            # el de ₡12,000
    gid1 = next(x['id'] for x in (await pg.evaluate(JS_ESTADO))['g'] if x['a'] == 12000)
    await tocar(pg, T('remove_short'), exacto=False, espera=500)
    R['ok_Q11_lista_del_grupo_pide_confirmar'] = await pg.evaluate("()=>{const c=document.getElementById('confirm');return !!c&&c.classList.contains('open')}")
    await confirmar(pg, 700)
    h, montos = await filas_con_monto(pg)
    R['ok_Q11_lista_del_grupo_el_gasto_ya_no_esta'] = gid1 not in [x['id'] for x in (await pg.evaluate(JS_ESTADO))['g']]
    R['ok_Q11_lista_del_grupo_vuelve_a_la_lista_de_Mi_casa'] = bool(h.get('abierta')) and 'Mi casa' in h.get('titulo', '')
    R['ok_Q11_lista_del_grupo_sin_ese_gasto_y_con_el_total_nuevo'] = montos == [35000, 20000, 150000] and '₡205,000' in h.get('texto', '') and '₡217,000' not in h.get('texto', '')
    bs = await pg.evaluate("()=>bgState()")
    R['ok_Q11_lista_del_grupo_Casa_baja_a_gastado_205000'] = next(x for x in bs['grp'] if x['id'] == 'casa')['s'] == 205000
    await cerrar_todo(pg)
    dif, m, rd, est2 = await revisar_actual(pg, RELOJ, D, etiqueta='[Q11 grupo] ')
    R['ok_Q11_la_tarjeta_cuadra_despues'] = m['ok'] and not dif.d
    # desde la lista de «Otros»
    await abrir_tab(pg, estado_flujo())
    await tocar_en_tarjeta(pg, '#bgOther')
    await tocar_fila(pg, 0)                                            # el de ₡15,000
    gid2 = next(x['id'] for x in (await pg.evaluate(JS_ESTADO))['g'] if x['a'] == 15000)
    await tocar(pg, T('remove_short'), exacto=False, espera=500)
    await confirmar(pg, 700)
    h, montos = await filas_con_monto(pg)
    R['ok_Q11_lista_de_Otros_vuelve_a_la_lista_de_Otros'] = bool(h.get('abierta')) and hay(T('bg_other'), h.get('titulo', ''))
    R['ok_Q11_lista_de_Otros_sin_ese_gasto_y_con_el_total_nuevo'] = gid2 not in [x['id'] for x in (await pg.evaluate(JS_ESTADO))['g']] and montos == [5000] and '₡5,000' in h.get('texto', '') and '₡20,000' not in h.get('texto', '')
    await cerrar_todo(pg)
    # abierta sola (sin otra hoja debajo): se cierra. El spec no dice cómo se abre sola; se usa shGasto(id), que ya existía en la v7.70.4.
    await abrir_tab(pg, estado_flujo())
    gid3 = next(x['id'] for x in (await pg.evaluate(JS_ESTADO))['g'] if x['a'] == 40000)
    await pg.evaluate("(i)=>{try{closeSheet(true)}catch(_){}shGasto(i)}", gid3); await esperar(pg, 500)
    h = await hoja(pg)
    R['ok_Q11_sola_abre_la_hoja_del_gasto'] = bool(h.get('abierta')) and '₡40,000' in h.get('texto', '')
    await tocar(pg, T('remove_short'), exacto=False, espera=500)
    await confirmar(pg, 700)
    R['ok_Q11_sola_se_cierra_al_quitar'] = (not (await hoja(pg)).get('abierta')) and gid3 not in [x['id'] for x in (await pg.evaluate(JS_ESTADO))['g']]
    await cerrar_todo(pg)
    # desde «Lo último» de la hoja del grupo (el spec nombra solo las dos listas): se anota a dónde vuelve
    await abrir_tab(pg, estado_flujo())
    await tocar_caja(pg, 'casa')
    await tocar_fila(pg, 0)
    await tocar(pg, T('remove_short'), exacto=False, espera=500)
    await confirmar(pg, 700)
    h = await hoja(pg)
    R['info_Q11_desde_Lo_ultimo_vuelve_a_la_hoja_del_grupo'] = {'abierta': bool(h.get('abierta')), 'titulo': h.get('titulo')}
    await cerrar_todo(pg)

    # ---------------- mano
    await abrir_tab(pg, estado_flujo())
    await pg.evaluate("()=>document.querySelector('[data-action=pf-hand]').click()"); await esperar(pg, 500)   # en la v8 la fila está escondida (6v8.1 fila 26)
    h = await hoja(pg)
    R['ok_mano_titulo'] = hay(T('pf_hand'), h.get('titulo', ''))
    ok23, ultimo = parejas_2x3(h)
    R['ok_mano_grupos_en_2x3'] = ok23
    R['ok_mano_Otros_al_final'] = ok23 and hay(T('bg_other'), ultimo)
    R['ok_mano_dice_cuanto_gastaste'] = hay(T('pf_hand_q'), h.get('texto', ''))
    R['ok_mano_ninguno_marcado'] = all(b['pressed'] != 'true' for b in h.get('botones', []))
    O0 = (await pg.evaluate("()=>bgState()"))['O']
    await escribir(pg, 0, '8000')
    await tocar(pg, T('pp_add'), exacto=True)
    bs = await pg.evaluate("()=>bgState()")
    R['ok_mano_sin_grupo_va_a_Otros'] = bs['O'] == O0 + 8000
    R['ok_mano_aviso_Anotado'] = hay(T('pp_added', amount='₡8,000'), await pg.evaluate(JS_TOAST))
    R['ok_mano_se_cierra'] = not (await hoja(pg)).get('abierta')
    s_fam = next(x for x in bs['grp'] if x['id'] == 'familia')['s']
    await pg.evaluate("()=>document.querySelector('[data-action=pf-hand]').click()"); await esperar(pg, 500)   # en la v8 la fila está escondida (6v8.1 fila 26)
    await escribir(pg, 0, '6000')
    await tocar(pg, 'Familia y salud', exacto=True)
    h = await hoja(pg)
    marcado = [b['texto'] for b in h.get('botones', []) if b['pressed'] == 'true']
    R['ok_mano_tocar_un_grupo_lo_marca'] = len(marcado) == 1 and hay('Familia y salud', marcado[0])
    await tocar(pg, T('pp_add'), exacto=True)
    bs = await pg.evaluate("()=>bgState()")
    R['ok_mano_con_grupo_va_a_ese_grupo'] = next(x for x in bs['grp'] if x['id'] == 'familia')['s'] == s_fam + 6000
    await pg.evaluate("()=>document.querySelector('[data-action=pf-hand]').click()"); await esperar(pg, 500)   # en la v8 la fila está escondida (6v8.1 fila 26)
    await escribir(pg, 0, '4000')
    await tocar(pg, 'Comida', exacto=True); await tocar(pg, 'Comida', exacto=True)
    h = await hoja(pg)
    R['ok_mano_tocar_otra_vez_lo_suelta'] = all(b['pressed'] != 'true' for b in h.get('botones', []))
    O1 = (await pg.evaluate("()=>bgState()"))['O']
    await tocar(pg, T('pp_add'), exacto=True)
    R['ok_mano_soltado_va_a_Otros'] = (await pg.evaluate("()=>bgState()"))['O'] == O1 + 4000
    dif, m, rd, est2 = await revisar_actual(pg, RELOJ, D, etiqueta='[después de anotar a mano] ')
    R['ok_mano_la_pantalla_cuadra_con_el_modelo'] = m['ok'] and not dif.d

    # ---------------- repartir (3)
    await abrir_tab(pg, estado_flujo())
    R['ok_repartir_se_abre_desde_la_sexta_cajita'] = await tocar(pg, T('bg_edit'), exacto=False, dentro='#bgCard')
    await esperar(pg, 400)
    h = await hoja(pg)
    # 80-Q9 (6u.5b): la hoja abre con el foco en el primer campo de monto (`data-amt`)
    foco = await pg.evaluate("""()=>{const sh=document.getElementById('sheet');const a=document.activeElement;const m=[...sh.querySelectorAll('input[data-amt]')].filter(e=>e.getBoundingClientRect().width>0);
      return {en_hoja:!!a&&sh.contains(a),es_el_primero:!!m.length&&a===m[0],tag:a?a.tagName:'',id:a?a.id:''}}""")
    R['ok_repartir_80Q9_la_hoja_abre_con_el_foco_en_el_primer_monto'] = foco['es_el_primero']
    if not foco['es_el_primero']:
        R['info_repartir_80Q9_foco'] = foco
    # 80-Q9: el nombre de cada grupo es un campo de texto siempre a la vista (los campos sin data-amt); con nombre escrito trae el valor,
    # sin nombre queda vacío y el de fábrica es el placeholder
    cn = [c for c in h.get('campos', []) if not c['amt']]
    fab = [T('g_casa'), T('pf_g_com'), T('pf_g_pas'), T('g_familia'), T('pf_g_gus')]
    R['ok_repartir_80Q9_cinco_campos_de_nombre_a_la_vista'] = len(cn) == 5
    R['ok_repartir_80Q9_el_nombre_escrito_es_el_valor'] = len(cn) == 5 and cn[0]['valor'] == 'Mi casa'
    R['ok_repartir_80Q9_sin_nombre_el_campo_queda_vacio_con_el_de_fabrica_de_placeholder'] = len(cn) == 5 and all(c['valor'] == '' and c['ph'] == f for c, f in zip(cn[1:], fab[1:]))
    if len(cn) != 5:
        R['info_repartir_80Q9_campos'] = [{'valor': c['valor'], 'ph': c['ph']} for c in cn]
    # 80-Q9 (3A, 29 oct 08:14:42Z): el nombre de cada grupo «con el borde y el fondo de los otros campos para que se note que se toca».
    # Los otros campos son los de monto (`data-amt`) de la misma hoja, sin foco (el primero abre con el foco y con su aro azul): el nombre tiene el mismo grosor, estilo y color de borde, y el mismo fondo
    estilo = await pg.evaluate("""()=>{const f=e=>{const q=getComputedStyle(e),r=e.getBoundingClientRect();return {w:q.borderTopWidth,s:q.borderTopStyle,c:q.borderTopColor,bg:q.backgroundColor,bgi:q.backgroundImage,sh:q.boxShadow,vis:r.width>0&&r.height>0}};
      const ins=[...document.querySelectorAll('#sheet input,#sheet textarea')].filter(e=>e.type!=='hidden');
      const nom=ins.filter(e=>!e.hasAttribute('data-amt')).map(f),mon=ins.filter(e=>e.hasAttribute('data-amt')).map(f);return {nom,mon}}""")
    nom_s, mon_s = estilo['nom'], estilo['mon']
    con_borde = lambda x: x['s'] not in ('none', 'hidden') and float(x['w'][:-2] or 0) > 0   # noqa: E731
    # v7.99, spec 6aw (reemplaza 3A del 29 oct): el nombre del grupo, sin foco, es texto gris con una raya de puntos debajo, sin caja (sin borde
    # ni fondo propio); la caja sale al tocarlo. Puesto al día por el hilo de App (no por otro agente): la prueba vieja pedía el borde de 3A.
    sin_borde = lambda x: x['s'] in ('none', 'hidden') or float(x['w'][:-2] or 0) == 0   # noqa: E731
    R['ok_repartir_6aw_los_cinco_nombres_sin_borde'] = len(nom_s) == 5 and all(sin_borde(x) for x in nom_s)
    # v7.105 · spec 6be.3 (Wilmer, 6 nov 04:35:22Z, «El lápiz…») cambia 6aw.2 d: «el nombre del grupo pierde la raya de puntos» y lleva un lápiz a su
    # derecha; su prueba pide «sin puntitos (sin fondo en el campo)». Antes aquí se pedía la raya (un gradient de fondo). El lápiz lo mide v799/aw-d.py.
    R['ok_repartir_6be3_los_cinco_nombres_sin_raya_de_puntos'] = len(nom_s) == 5 and all((x['bgi'] or 'none') == 'none' for x in nom_s)
    R['ok_repartir_6aw_el_monto_sigue_con_borde'] = bool(mon_s) and all(not sin_borde(x) for x in mon_s)
    if not (R['ok_repartir_6aw_los_cinco_nombres_sin_borde'] and R['ok_repartir_6be3_los_cinco_nombres_sin_raya_de_puntos']):
        R['info_repartir_6aw_nombre_y_monto'] = {'nombre': nom_s[:1], 'monto': mon_s[-1:]}
    R['ok_repartir_titulo_y_frase'] = hay(T('bg_split_t'), h.get('titulo', '')) and hay(T('bg_split_b'), h.get('texto', ''))
    valores = [a_num('₡' + c['valor']) if c['valor'] else None for c in h.get('campos', []) if c['amt']]
    R['ok_repartir_cinco_campos_con_lo_guardado'] = valores == [300000, 250000, 100000, 60000, 90000]
    nombres_ = [b['texto'] for b in h.get('botones', [])] + [c['valor'] or c['ph'] for c in h.get('campos', []) if not c['amt']]
    R['ok_repartir_un_nombre_por_grupo'] = all(any(hay(n, b) for b in nombres_) for n in ('Mi casa', 'Comida', 'Pasajes o gasolina', 'Familia y salud', 'Gustitos'))
    c48 = [b for b in h.get('botones', []) if abs((b['r'][2] - b['r'][0]) - 48) < 1.6 and abs((b['r'][3] - b['r'][1]) - 48) < 1.6]
    R['ok_repartir_cinco_botones_de_color_de_48_px'] = len(c48) == 5
    # 80-Q10 y 6u.6 (29 oct): en esta hoja el botón de color es `.bg-cbtn`, un círculo de 48 px
    cb = await pg.evaluate("""()=>[...document.querySelectorAll('#sheet .bg-cbtn')].filter(e=>e.getBoundingClientRect().width>0).map(e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return {w:Math.round(r.width*10)/10,h:Math.round(r.height*10)/10,radio:parseFloat(q.borderTopLeftRadius),tag:e.tagName}})""")
    R['ok_repartir_80Q10_cinco_bg_cbtn_circulos_de_48_px'] = len(cb) == 5 and all(abs(c['w'] - 48) < 1.6 and abs(c['h'] - 48) < 1.6 and c['radio'] >= 23 for c in cb)
    # 6v8.68 (P204, Wil 24 nov 07:25:57Z): sin la fila «Lo básico al mes»; la frase de arriba lleva la cuenta (antes: f_ess y ₡800,000 abajo)
    R['ok_repartir_suma_a_la_vista'] = hay('Te falta repartir ₡0 de ₡800,000.', h.get('texto', ''))
    R['ok_repartir_hay_Guardar'] = any(hay('Guardar', b) for b in nombres_)
    await escribir(pg, [c['amt'] for c in h['campos']].index(True), '100000')
    h = await hoja(pg)
    R['ok_repartir_la_suma_se_mueve_mientras_escribis'] = hay('Te falta repartir ₡200,000 de ₡800,000.', h.get('texto', ''))   # 6v8.68: 800,000 − 600,000
    # renombrar
    # el campo de nombre ya está a la vista (80-Q9): se escribe en él sin tocar nada antes
    nuevo_campo = [c for c in h.get('campos', []) if not c['amt']]
    R['ok_repartir_tocar_el_nombre_da_un_campo_de_texto'] = len(nuevo_campo) >= 1
    if nuevo_campo:
        idx = [c['amt'] for c in h['campos']].index(False)
        await escribir(pg, idx, 'Casita')
    await tocar(pg, 'Guardar', exacto=True)
    st = await pg.evaluate(JS_ESTADO)
    by = {x['id']: x for x in st['grp']}
    R['ok_repartir_guardar_cambia_los_montos_y_lo_basico'] = by['casa']['a'] == 100000 and st['ess'] == 600000 and sum(x['a'] for x in st['grp']) == 600000
    R['ok_repartir_guardar_cambia_el_nombre'] = by['casa'].get('n') == 'Casita'
    R['ok_repartir_guardar_cierra_la_hoja'] = not (await hoja(pg)).get('abierta')
    bs = await pg.evaluate("()=>bgState()")
    R['ok_repartir_la_tarjeta_sigue_con_cajitas'] = bs['ok'] is True and bs['M'] == 600000
    dif, m, rd, est2 = await revisar_actual(pg, RELOJ, D, etiqueta='[después de repartir] ')
    R['ok_repartir_la_pantalla_cuadra_con_el_modelo'] = m['ok'] and not dif.d
    if dif.d:
        R['info_repartir_dif'] = {k: [str(x) for x in v[:2]] for k, v in dif.d.items()}
    # tope de 30 y vacío = de fábrica
    await tocar(pg, T('bg_edit'), exacto=False, dentro='#bgCard'); await esperar(pg, 400)
    h = await hoja(pg)
    nc = [c for c in h.get('campos', []) if not c['amt']]
    if nc:
        idx = [c['amt'] for c in h['campos']].index(False)
        await escribir(pg, idx, 'x' * 40)
        await tocar(pg, 'Guardar', exacto=True)
        n = next(x for x in (await pg.evaluate(JS_ESTADO))['grp'] if x['id'] == 'casa').get('n', '')
        R['ok_repartir_nombre_de_40_letras_queda_en_30_o_menos'] = 1 <= len(n) <= 30
        await tocar(pg, T('bg_edit'), exacto=False, dentro='#bgCard'); await esperar(pg, 400)
        h = await hoja(pg)
        idx = [c['amt'] for c in h['campos']].index(False)
        await escribir(pg, idx, '')
        await tocar(pg, 'Guardar', exacto=True)
        n = next(x for x in (await pg.evaluate(JS_ESTADO))['grp'] if x['id'] == 'casa').get('n', '')
        R['ok_repartir_nombre_vacio_es_el_de_fabrica'] = n == ''
        nombre_pantalla = (await textos_cajitas(pg) or [''])[0]   # v8, fila 35: en la hoja «Lo básico»
        R['ok_repartir_nombre_vacio_se_ve_Casa'] = hay(T('g_casa'), nombre_pantalla)
    else:
        R['ok_repartir_nombre_de_40_letras_queda_en_30_o_menos'] = False
        R['ok_repartir_nombre_vacio_es_el_de_fabrica'] = False
        R['ok_repartir_nombre_vacio_se_ve_Casa'] = False
    # 80-Q3 (6u.5b): un nombre con «<» o «>» queda vacío (el de fábrica) y no descarta los grupos; al teclear, esos dos signos no entran
    await tocar(pg, T('bg_edit'), exacto=False, dentro='#bgCard'); await esperar(pg, 400)
    h = await hoja(pg)
    idx = [c['amt'] for c in h['campos']].index(False)
    await teclear(pg, idx, 'a<b>c')
    h = await hoja(pg)
    # el spec dice «Al escribir, esos dos signos no entran» sin decir si el campo los esconde o si solo no llegan al nombre: el campo se anota (info),
    # lo que se exige es lo guardado
    R['info_Q3_el_campo_muestra_tras_teclear'] = [c for c in h['campos'] if not c['amt']][0]['valor']
    await tocar(pg, 'Guardar', exacto=True)
    st = await pg.evaluate(JS_ESTADO)
    R['ok_Q3_al_teclear_menor_y_mayor_no_entran_lo_guardado_es_abc'] = st['grp'] is not None and st['grp'][0].get('n') == 'abc'
    await tocar(pg, T('bg_edit'), exacto=False, dentro='#bgCard'); await esperar(pg, 400)
    # lo mismo con el signo al final (80-Q3: «esos dos signos no entran»): la última tecla no deja el nombre sin signo pero vacío
    await teclear(pg, idx, 'hola<')
    await tocar(pg, 'Guardar', exacto=True)
    st = await pg.evaluate(JS_ESTADO)
    R['ok_Q3_al_teclear_un_menor_al_final_no_entra_lo_guardado_es_hola'] = st['grp'] is not None and st['grp'][0].get('n') == 'hola'
    await tocar(pg, T('bg_edit'), exacto=False, dentro='#bgCard'); await esperar(pg, 400)
    await escribir(pg, idx, 'x<img>y')                       # de un golpe (pegado o autocompletar): lo que se guarde no trae signos
    await tocar(pg, 'Guardar', exacto=True)
    st = await pg.evaluate(JS_ESTADO)
    nombres_g = [(x.get('n') or '') for x in (st['grp'] or [])]
    R['ok_Q3_pegado_no_guarda_signos_y_no_descarta_los_grupos'] = st['grp'] is not None and len(st['grp']) == 5 and all('<' not in n and '>' not in n for n in nombres_g) and sum(x['a'] for x in st['grp']) == st['ess']
    R['info_Q3_pegado_quedo_como'] = nombres_g[0]
    # suma en 0: no guarda
    antes = await pg.evaluate(JS_ESTADO)
    await tocar(pg, T('bg_edit'), exacto=False, dentro='#bgCard'); await esperar(pg, 400)
    for i in [k for k, c in enumerate((await hoja(pg))['campos']) if c['amt']]:
        await escribir(pg, i, '0')
    await tocar(pg, 'Guardar', exacto=True)
    despues = await pg.evaluate(JS_ESTADO)
    R['ok_repartir_suma_cero_no_guarda'] = despues['ess'] == antes['ess'] and despues['grp'] == antes['grp']
    await cerrar_todo(pg)

    # ---------------- color (4)
    est = estado_flujo()
    await abrir_tab(pg, est)
    await tocar(pg, T('bg_edit'), exacto=False, dentro='#bgCard'); await esperar(pg, 400)
    R['ok_color_se_llega_desde_el_boton_de_48'] = await tocar_48(pg, 0)
    h = await hoja(pg)
    R['ok_color_titulo_y_frase'] = hay(T('bg_color_t', group='Mi casa'), h.get('titulo', '')) and hay(T('bg_color_b'), h.get('texto', ''))
    nombres_c = [T(f'c_{c}') for c in COLORES]
    R['ok_color_los_cinco_nombres_en_orden'] = all(n in h.get('texto', '') for n in nombres_c) and \
        [h['texto'].find(n) for n in nombres_c] == sorted(h['texto'].find(n) for n in nombres_c)
    # v8 (6v8.4 y v8/css/12-hoja-oscura-tokens-de-noche.css): la hoja es oscura de día y de noche y lleva los tokens de noche. --text, --cta y los colores
    # se resuelven DENTRO de la hoja (antes en body: con la v7.114 da lo mismo, porque la hoja no redefinía tokens); abajo se exige además D4 de noche en la v8
    circ = await pg.evaluate("""()=>{const sh=document.getElementById('sheet');const rgbDe=css=>{const d=document.createElement('div');d.style.cssText='position:absolute;width:1px;height:1px;background:'+css;(document.getElementById('sheetBody')||document.body).appendChild(d);const c=getComputedStyle(d).backgroundColor;d.remove();return c};
      const out=[...sh.querySelectorAll('[data-action="bg-c"] .bg-ci')].map(b=>({r:b.getBoundingClientRect(),q:getComputedStyle(b)})).filter(o=>Math.abs(o.r.width-o.r.height)<1.6&&o.r.width>=40&&o.r.width<=64&&parseFloat(o.q.borderTopLeftRadius)>=o.r.width/2-1)
        .map(o=>({w:Math.round(o.r.width),fondo:o.q.backgroundColor,borde:o.q.borderTopWidth,borde_estilo:o.q.borderTopStyle,borde_color:o.q.borderTopColor,caja:o.q.boxSizing,x:o.r.left}));
      return {circ:out.sort((a,b)=>a.x-b.x),text:rgbDe('var(--text)'),cta:rgbDe('var(--cta)'),tok:['dorado','verde','celeste','rosado','violeta'].map(k=>rgbDe('var(--g-'+k+')'))}}""")
    R['ok_color_cinco_circulos'] = len(circ['circ']) == 5
    bc_ = await pg.evaluate("""()=>[...document.querySelectorAll('#sheet [data-action="bg-c"]')].filter(e=>e.getBoundingClientRect().width>0).map(b=>{const c=b.querySelector('.bg-ci'),rb=b.getBoundingClientRect(),rc=c?c.getBoundingClientRect():null;
      const w=document.createTreeWalker(b,NodeFilter.SHOW_TEXT);let abajo=true,hay=false,n;while(n=w.nextNode()){if(!n.textContent.trim()||(c&&c.contains(n.parentNode))||n.parentNode.closest('.sr'))continue;hay=true;const rg=document.createRange();rg.selectNodeContents(n);const q=rg.getBoundingClientRect();if(!rc||q.top<rc.bottom-1)abajo=false}
      const sin=b.cloneNode(true);sin.querySelectorAll('.bg-cu,.sr,.bg-ci').forEach(x=>x.remove()); /* v7.81.1 · spec 6x.2 (K007): la marca «en {grupo}» va aparte, debajo del nombre (y entera en .sr, para el lector de pantalla) */
      /* v7.89 · 6ac: el círculo (.bg-ci) lleva adentro el emoji del grupo o «?» (6ac punto 2); el nombre del botón es el texto de afuera del círculo */
      return {tag:b.tagName,texto:(sin.textContent||'').replace(/\\s+/g,' ').trim(),circulo:!!c,dentro:!!rc&&rc.left>=rb.left-.5&&rc.right<=rb.right+.5&&rc.top>=rb.top-.5&&rc.bottom<=rb.bottom+.5,nombre_abajo:hay&&abajo,alto:rb.height}})""")
    R['info_color_80Q10_botones'] = bc_
    R['ok_color_80Q10_cinco_botones_con_el_circulo_y_el_nombre_abajo_adentro'] = (len(bc_) == 5 and all(b['tag'] == 'BUTTON' and b['circulo'] and b['dentro'] and b['nombre_abajo'] and b['alto'] > 48 for b in bc_)
                                                                                 and [b['texto'] for b in bc_] == [T(f'c_{c}') for c in COLORES])
    R['info_color_circulos'] = circ
    # la hoja es oscura (color-scheme dark: de noche, y en la v8 también de día) → D4 de noche; si no, D4 de día
    oscura = await pg.evaluate("()=>/dark/.test(getComputedStyle(document.getElementById('sheet')).colorScheme)||!document.documentElement.classList.contains('light')")
    d4 = [_rgb_de_hex(COLOR_HEX[k][1 if oscura else 0]) for k in COLORES]
    R['info_color_hoja_oscura'] = oscura
    R['ok_color_los_colores_son_los_de_D4_y_no_el_azul'] = (sorted(c['fondo'] for c in circ['circ']) == sorted(circ['tok']) and circ['tok'] == d4
                                                           and circ['cta'] not in [c['fondo'] for c in circ['circ']])
    sel = [c for c in circ['circ'] if c['borde'] == '3px' and c['borde_color'] == circ['text']]
    R['ok_color_solo_el_elegido_tiene_borde_de_3_px_en_el_color_del_texto'] = len(sel) == 1
    # 80-Q10: los otros llevan el MISMO borde (3 px) transparente, para que ninguno cambie de tamaño; el borde va por dentro de los 48 px
    R['ok_color_80Q10_los_otros_cuatro_llevan_el_mismo_borde_de_3_px_transparente'] = len(circ['circ']) == 5 and all(
        c['borde'] == '3px' and c['borde_estilo'] == 'solid' and c['borde_color'] in ('rgba(0, 0, 0, 0)', 'transparent') for c in circ['circ'] if c not in sel)
    R['ok_color_80Q10_los_cinco_circulos_miden_48_px_con_el_borde_adentro'] = len(circ['circ']) == 5 and all(c['w'] == 48 and c['caja'] == 'border-box' for c in circ['circ'])
    R['ok_color_el_borde_es_el_color_del_texto'] = len(sel) == 1 and sel[0]['borde_color'] == circ['text']
    R['ok_color_el_elegido_es_el_de_ahora'] = len(sel) == 1 and sel[0]['fondo'] == circ['tok'][0]       # Casa de fábrica: dorado
    # elegir el rosado
    # se toca el círculo (el cuarto de izquierda a derecha, Rosado, según el orden de 6u.5)
    await pg.evaluate("""()=>{const sh=document.getElementById('sheet');const c=[...sh.querySelectorAll('[data-action="bg-c"] .bg-ci')].map(b=>({b,r:b.getBoundingClientRect(),q:getComputedStyle(b)}))
      .filter(o=>Math.abs(o.r.width-o.r.height)<1.6&&o.r.width>=40&&o.r.width<=64&&parseFloat(o.q.borderTopLeftRadius)>=o.r.width/2-1).sort((a,b)=>a.r.left-b.r.left);
      document.querySelectorAll('[data-v780]').forEach(e=>e.removeAttribute('data-v780'));if(c[3])c[3].b.setAttribute('data-v780','1')}""")
    await pg.click('[data-v780="1"]'); await esperar(pg, 500)
    circ2 = await pg.evaluate("""()=>{const sh=document.getElementById('sheet');return [...sh.querySelectorAll('[data-action="bg-c"] .bg-ci')].map(b=>({r:b.getBoundingClientRect(),q:getComputedStyle(b)})).filter(o=>Math.abs(o.r.width-o.r.height)<1.6&&o.r.width>=40&&o.r.width<=64&&parseFloat(o.q.borderTopLeftRadius)>=o.r.width/2-1).map(o=>({fondo:o.q.backgroundColor,borde:o.q.borderTopWidth,borde_color:o.q.borderTopColor,x:o.r.left})).sort((a,b)=>a.x-b.x)}""")
    marcado = [c for c in circ2 if c['borde'] == '3px' and c['borde_color'] == circ['text']]
    R['ok_color_elegir_mueve_el_borde'] = len(marcado) == 1 and marcado[0]['fondo'] == circ['tok'][3]
    R['ok_color_Listo_vuelve_a_repartir'] = await tocar(pg, 'Listo', exacto=True)
    h = await hoja(pg)
    R['ok_color_Listo_deja_la_hoja_de_repartir'] = hay(T('bg_split_t'), h.get('titulo', ''))
    await tocar(pg, 'Guardar', exacto=True)
    st = await pg.evaluate(JS_ESTADO)
    R['ok_color_Guardar_guarda_el_color'] = next(x for x in st['grp'] if x['id'] == 'casa')['c'] == 'rosado'
    v8_fuera = await tarjeta_fuera(pg)
    if v8_fuera:
        await abrir_lo_basico(pg)
    punto = await pg.evaluate("""()=>{const k=document.querySelector('#bgCard [data-g=casa]'),fuera=document.getElementById('bgCard').classList.contains('tp-fuera');
      const c=fuera?document.querySelector('#sheetBody .tp-rows > .row-btn[data-tp-src="#'+k.id+'"]'):k,dentro=fuera?document.getElementById('sheetBody'):document.body;
      const rgbDe=css=>{const d=document.createElement('div');d.style.cssText='position:absolute;width:1px;height:1px;background:'+css;dentro.appendChild(d);const x=getComputedStyle(d).backgroundColor;d.remove();return x};
      const ps=[...c.querySelectorAll('*')].filter(e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>=5&&r.width<=24&&Math.abs(r.width-r.height)<1.5&&parseFloat(q.borderTopLeftRadius)>=r.width/2-1&&!(e.textContent||'').trim()&&q.backgroundColor!=='rgba(0, 0, 0, 0)'}).map(e=>getComputedStyle(e).backgroundColor);
      return {ps,rosado:rgbDe('var(--g-rosado)')}}""")
    # en la v8 el rosado de la hoja es el de noche de D4 (#D06C98), de día y de noche
    R['ok_color_la_cajita_toma_el_color_nuevo'] = punto['rosado'] in punto['ps'] and (not v8_fuera or punto['rosado'] == _rgb_de_hex(COLOR_HEX['rosado'][1]))
    R['info_color_punto'] = punto
    await cerrar_todo(pg)

    # ---------------- desde_B0 (5)
    e0 = est_base(grp=grp_de({'casa': 300000, 'comida': 200000, 'pasajes': 0, 'familia': 0, 'gustos': 0}), essentials=800000)       # Σ = 500,000 ≠ 800,000
    await abrir_tab(pg, e0)
    if await tarjeta_fuera(pg):   # v8, fila 35: la tarjeta B0 se ve en la hoja «Lo básico» (copia sus puertas)
        await abrir_lo_basico(pg)
        R['ok_desde_B0_la_tarjeta_dice_Reparti'] = hay(T('bg_start'), await sheet_texto(pg))
        puerta = pg.locator('#sheetBody [data-tp-src=\'#bgCard .doors [data-action="bg-split"]\']')
    else:
        R['ok_desde_B0_la_tarjeta_dice_Reparti'] = hay(T('bg_start'), await pg.evaluate("()=>(document.getElementById('bgCard')||{}).innerText||''"))
        puerta = pg.locator('#bgCard [data-action="bg-split"]')
    # 6ad.3 (cambia 80-Q6): la tarjeta B0 ya no es solo la puerta; el centro es el número de 6ad.2. Se toca la puerta «Repartí lo básico en grupos ›»
    # ([data-action="bg-split"] dentro de #bgCard), no el centro de la tarjeta.
    R['ok_desde_B0_la_puerta_Reparti_es_bg_split'] = await puerta.count() == 1
    await puerta.first.scroll_into_view_if_needed(); await puerta.first.click(); await esperar(pg, 500)
    h = await hoja(pg)
    valores = [a_num('₡' + c['valor']) if c['valor'] else None for c in h.get('campos', []) if c['amt']]
    R['ok_desde_B0_montos_guardados_ya_escritos'] = valores == [300000, 200000, 0, 0, 0] or valores == [300000, 200000, None, None, None]
    R['ok_desde_B0_frase_Hoy_tenes'] = hay('Te falta repartir ₡300,000 de ₡800,000.', h.get('texto', ''))   # 6v8.68 (antes bg_now «Hoy tenés ₡800,000 de lo básico.»): 800,000 − 500,000
    await cerrar_todo(pg)

    # ---------------- puertas (6)
    await abrir_tab(pg, estado_flujo())
    await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}shEss()}"); await esperar(pg, 500)
    R['ok_puertas_la_hoja_Lo_basico_tiene_la_fila'] = await tocar(pg, T('pf_row'), exacto=False)
    await esperar(pg, 700)
    llego = await pg.evaluate(LLEGO)
    R['ok_puertas_fila_lleva_a_la_tarjeta'] = llego_ok(llego)
    R['info_puertas_fila_llegada'] = llego
    # con el PRO apagado todo queda como hoy
    ap = estado_flujo(); ap['pro']['on'] = False
    await abrir_tab(pg, ap)
    await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}shEss()}"); await esperar(pg, 500)
    await tocar(pg, T('pf_row'), exacto=False)
    await esperar(pg, 600)
    h = await hoja(pg)
    R['ok_puertas_PRO_apagado_sigue_como_hoy_Activar'] = bool(h.get('abierta')) and hay(T('pf_on'), h.get('texto', ''))
    await cerrar_todo(pg)
    # 80-Q5 (6u.5b): con el PRO prendido y lo básico anotado, TODA puerta «Lo básico» (`ess`) lleva a la tarjeta, también la fila de «Tu mes».
    # Las puertas se buscan en las cuatro pestañas por data-action="ess" (así se llaman desde la v7.70.4); el spec no dice cuántas hay ni dónde.
    JS_PUERTAS = "()=>[...document.querySelectorAll('#view [data-action=ess]')].filter(e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'}).length"
    total_puertas = 0
    for tab_ in ('savings', 'today', 'debts', 'progress'):
        await aplicar_estado(pg, estado_flujo(), RELOJ, tab=tab_)
        n_ = await pg.evaluate(JS_PUERTAS)
        total_puertas += n_
        llegan = []
        for k_ in range(n_):
            await aplicar_estado(pg, estado_flujo(), RELOJ, tab=tab_)
            ok_ = await pg.evaluate("""(k)=>{const f=[...document.querySelectorAll('#view [data-action=ess]')].filter(e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'});
              document.querySelectorAll('[data-v780]').forEach(e=>e.removeAttribute('data-v780'));if(!f[k])return false;f[k].setAttribute('data-v780','1');f[k].scrollIntoView({block:'center'});return true}""", k_)
            if not ok_:
                llegan.append(False); continue
            await pg.click('[data-v780="1"]'); await esperar(pg, 800)
            ll = await pg.evaluate(LLEGO)
            llegan.append(llego_ok(ll))
            await cerrar_todo(pg)
        R[f'info_puertas_Q5_{tab_}_hay_{n_}'] = n_
        if n_:
            R[f'ok_puertas_Q5_{tab_}_todas_las_puertas_Lo_basico_llevan_a_la_tarjeta'] = all(llegan)
    R['ok_puertas_Q5_la_fila_de_Tu_mes_existe_y_lleva_a_la_tarjeta'] = (await _puerta_tu_mes(pg)) is True
    # 6u.4 punto 6 dice «tocar “Lo básico” en Hoy»; en Hoy no hay un elemento `ess`. Se anota a dónde lleva la cajita «Hasta tu día de pago» (el spec no dice cuál es)
    await aplicar_estado(pg, estado_flujo(), RELOJ, tab='today')
    if await pg.evaluate("()=>!!document.querySelector('#view [data-action=until]')"):
        await pg.click('#view [data-action=until]'); await esperar(pg, 800)
        R['info_puertas_Q5_Hoy_Hasta_tu_dia_de_pago_lleva_a'] = await pg.evaluate(LLEGO)
        await cerrar_todo(pg)
    R['ok_puertas_Q5_hay_al_menos_una_puerta_Lo_basico'] = total_puertas >= 1
    await cerrar_todo(pg)
    R['errores'] = errs
    return R


if __name__ == '__main__':
    solo_este('c11-hojas', caso)
