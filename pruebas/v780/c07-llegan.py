"""c07-llegan · 6u.6 «Datos que llegan» (B1, B1c, B3 y la regla 6): lo que entra por el almacenamiento, por un archivo o por «Cargar un ejemplo».

  migra_al_abrir     (B3) los gastos de la v7.70 se pasan al abrir la app: com → comida, pas → pasajes, rec → casa, gus → gustos, '' → otros;
                     cualquier otro k se descarta; los que ya vienen con el id nuevo se quedan; con grupos buenos la tarjeta los cuenta ahí
  migra_en_archivo   lo mismo al leer un archivo viejo; además un gasto roto (fecha, monto, src, __proto__) se descarta y lo demás entra (R14)
  grupos_rotos       (B1) un archivo con S.pro.grp al que le falta algo (un id, un id repetido, a negativo / decimal / texto / null / 10¹², un color que
                     no existe, Σ a = 0, no es lista, seis grupos) lo descarta ENTERO; lo demás del archivo entra; un grp bueno entra tal cual
  colores            colores que no existen (naranja, azul —el --cta no se ofrece—, DORADO, vacío, sin la llave): se descarta; los cinco buenos entran
  proto              un «__proto__» propio en S.pro, en un grupo o en un gasto no contamina Object.prototype ni queda adentro (el spec no dice si el
                     archivo entero se rechaza o solo esa parte; la prueba no lo pide)
  html               nombres con HTML (esc(), regla 6) en la tarjeta, las hojas, la lista, el gasto y «Anotar a mano»: se ven como texto y no se ejecutan
  ejemplo            (B1c) cargar un ejemplo deja los nombres y los colores, los montos en 0 (B0) y la lista de gastos vacía; el PRO sigue prendido
                     (6ad.3, v7.87: la tarjeta B0 ya no es solo la puerta: tiene el número de 6ad.2 y «Repartí…»; lo compara comparar() de _v780.py)
Con la v7.70.4 falla: «bgState no existe».
"""
import os, sys, json, copy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v780 import *  # noqa: E402,F401,F403
from _rev780 import aplicar_estado, revisar_actual  # noqa: E402
from _ui780 import hoja, tocar, escribir, afuera, confirmar, estado_s, restaurar_archivo, tocar_caja, tocar_fila, tocar_48, cerrar_todo, textos_cajitas, tocar_en_tarjeta  # noqa: E402

SUMA = {'casa': 300000, 'comida': 250000, 'pasajes': 100000, 'familia': 60000, 'gustos': 90000}
VIEJOS = [
    ('v1', '2026-10-26', 40000, 'com', 'comida'), ('v2', '2026-10-26', 25000, 'pas', 'pasajes'), ('v3', '2026-10-26', 300000, 'rec', 'casa'),
    ('v4', '2026-10-27', 18000, 'gus', 'gustos'), ('v5', '2026-10-27', 9000, '', 'otros'), ('v6', '2026-10-27', 7000, 'comida', 'comida'),
    ('v7', '2026-10-27', 5000, 'zzz', None), ('v8', '2026-10-27', 5000, None, None), ('v9', '2026-10-27', 5000, 'g', None), ('v10', '2026-10-27', 6000, 'otros', 'otros'),
]


def gastos_viejos():
    return [{'id': i, 'd': d, 'a': a, 'k': k, 'g': 'b' if k in ('com', 'pas', 'rec') else 'q', 'm': '', 'src': 'mano'} for i, d, a, k, _ in VIEJOS]


ESPERADO = {i: nuevo for i, _, _, _, nuevo in VIEJOS if nuevo}


async def ids_y_k(pg):
    return await pg.evaluate("()=>(S.pro&&Array.isArray(S.pro.g)?S.pro.g:[]).map(x=>[x.id,x.k])")


JS_PROTO = """()=>{const bad=[];(function scan(o,p,d){if(!o||typeof o!=='object'||d>8)return;if(Object.prototype.hasOwnProperty.call(o,'__proto__'))bad.push(p);
  for(const k of Object.keys(o))scan(o[k],p+'.'+k,d+1)})(S,'S',0);
  return {sucio:({}).polluted!==undefined||Object.prototype.polluted!==undefined,propios:bad}}"""


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(est=est_base(grp=grp_de(SUMA)), arriba=False)
    D = await diccionario(pg)
    if not await requiere(pg, R, ('bgState',)):
        R['errores'] = errs
        return R
    T = lambda kk, **v: tx(D, 'es', kk, **v)   # noqa: E731
    await pg.evaluate("()=>{window.__hits=0}")

    # ---------------- migra_al_abrir (con grupos buenos: la tarjeta los cuenta ahí)
    e = est_base(grp=grp_de(SUMA))
    e['pro']['g'] = gastos_viejos()
    ctx2, pg2, errs2 = await nueva(est=e, arriba=False)
    await pg2.click('.tabs [data-tab=savings]'); await esperar(pg2, 500)
    pares = dict((i, k) for i, k in await ids_y_k(pg2))
    R['ok_migra_al_abrir_cada_k'] = pares == ESPERADO
    if pares != ESPERADO:
        R['info_migra_al_abrir'] = pares
    bs = await pg2.evaluate("()=>bgState()")
    R['ok_migra_al_abrir_la_tarjeta_los_cuenta_ahi'] = bs['ok'] and [x['s'] for x in bs['grp']] == [300000, 40000 + 7000, 25000, 0, 18000] and bs['O'] == 9000 + 6000
    dif, m, rd, est = await revisar_actual(pg2, RELOJ, D, etiqueta='[migra al abrir] ')
    R['ok_migra_al_abrir_pantalla_igual_al_modelo'] = not dif.d
    R['errores_migra_al_abrir'] = errs2
    await ctx2.close()

    # ---------------- migra_en_archivo
    await aplicar_estado(pg, est_base(on=True), RELOJ)
    rotos = [
        {'id': 'r1', 'd': '2026-13-45', 'a': 1000, 'k': 'com', 'g': 'b', 'm': '', 'src': 'mano'},       # fecha rota
        {'id': 'r2', 'd': '2026-10-26', 'a': 0, 'k': 'com', 'g': 'b', 'm': '', 'src': 'mano'},           # monto 0
        {'id': 'r3', 'd': '2026-10-26', 'a': 1.5, 'k': 'com', 'g': 'b', 'm': '', 'src': 'mano'},         # monto con decimales
        {'id': 'r4', 'd': '2026-10-26', 'a': -5, 'k': 'com', 'g': 'b', 'm': '', 'src': 'mano'},          # monto negativo
        {'id': 'r5', 'd': '2026-10-26', 'a': 10 ** 12, 'k': 'com', 'g': 'b', 'm': '', 'src': 'mano'},    # 10¹²
        {'id': 'r6', 'd': '2026-10-26', 'a': 1000, 'k': 'com', 'g': 'b', 'm': '', 'src': 'raro'},         # src raro
    ]
    r = await restaurar_archivo(pg, {'pro': {'on': True, 'g': gastos_viejos() + rotos, 'q': {'on': False, 'a': 0}}, 'essentials': 800000})
    R['info_migra_en_archivo_aviso'] = r
    pares = dict((i, k) for i, k in await ids_y_k(pg))
    R['ok_migra_en_archivo_cada_k'] = pares == ESPERADO
    if pares != ESPERADO:
        R['info_migra_en_archivo'] = pares
    R['ok_migra_en_archivo_los_rotos_se_descartan'] = not any(i.startswith('r') for i in pares)

    # ---------------- grupos_rotos
    bueno = grp_de(SUMA, nombres={'casa': 'Mi casa', 'comida': 'El súper'}, colores={'gustos': 'rosado', 'casa': 'violeta'})

    def romper(f):
        g = copy.deepcopy(bueno)
        return f(g)

    def set_(i, **kw):
        def h(g):
            for x in g:
                if x['id'] == i:
                    x.update(kw)
            return g
        return h

    def quitar_llave(i, k):
        def h(g):
            for x in g:
                if x['id'] == i:
                    x.pop(k, None)
            return g
        return h

    variantes = {
        'faltan_id': lambda g: g[:4],
        'id_repetido': set_('gustos', id='casa'),
        'id_raro': set_('gustos', id='otros'),
        'a_negativo': set_('familia', a=-1),
        'a_decimal': set_('familia', a=1.5),
        'a_texto': set_('familia', a='100'),
        'a_nulo': set_('familia', a=None),
        'a_enorme': set_('familia', a=10 ** 12),
        'a_falta': quitar_llave('familia', 'a'),
        'color_inexistente': set_('pasajes', c='naranja'),
        'color_azul': set_('pasajes', c='azul'),
        'color_mayuscula': set_('pasajes', c='DORADO'),
        'color_vacio': set_('pasajes', c=''),
        'color_nulo': set_('pasajes', c=None),
        'color_falta': quitar_llave('pasajes', 'c'),
        'suma_cero': lambda g: [dict(x, a=0) for x in g],
        'no_es_lista': lambda g: {'casa': 1},
        'seis_grupos': lambda g: g + [{'id': 'casa', 'n': '', 'a': 1, 'c': 'verde'}],
    }
    g2 = gastos_de(MAQUETA_S, '2026-10-26')
    for nombre, f in variantes.items():
        grp = romper(f)
        await restaurar_archivo(pg, {'pro': {'on': True, 'g': g2, 'q': {'on': False, 'a': 0}, 'grp': grp}, 'essentials': 800000})
        st = await estado_s(pg)
        pro = st['pro'] or {}
        R[f'ok_grupos_rotos_{nombre}_se_descarta_entero'] = pro.get('grp') is None
        R[f'ok_grupos_rotos_{nombre}_lo_demas_entra'] = st['ess'] == 800000 and len(pro.get('g') or []) == len(g2) and pro.get('on') is True
    # un grupo bueno entra tal cual (nombres, colores y montos)
    await restaurar_archivo(pg, {'pro': {'on': True, 'g': g2, 'q': {'on': False, 'a': 0}, 'grp': bueno}, 'essentials': 800000})
    st = await estado_s(pg)
    got = [(x['id'], x.get('n', ''), x['a'], x['c']) for x in (st['pro'].get('grp') or [])]
    R['ok_grupos_rotos_el_bueno_entra_tal_cual'] = got == [(x['id'], x['n'], x['a'], x['c']) for x in bueno]
    dif, m, rd, est = await revisar_actual(pg, RELOJ, D, etiqueta='[grupo bueno] ')
    R['ok_grupos_rotos_el_bueno_dibuja_la_tarjeta'] = m['ok'] and not dif.d
    # los cinco colores buenos
    for c in COLORES:
        await restaurar_archivo(pg, {'pro': {'on': True, 'g': g2, 'q': {'on': False, 'a': 0}, 'grp': grp_de(SUMA, colores={i: c for i in IDS})}, 'essentials': 800000})
        st = await estado_s(pg)
        R[f'ok_colores_{c}_entra'] = [x['c'] for x in (st['pro'].get('grp') or [])] == [c] * 5

    # ---------------- proto
    texto_base = {'pro': {'on': True, 'g': g2, 'q': {'on': False, 'a': 0}, 'grp': bueno}, 'essentials': 800000}
    marca = '"__proto__":{"polluted":"yes"},'
    tocs = {
        'en_pro': lambda s: s.replace('"pro": {', '"pro": {' + marca, 1),
        'en_un_grupo': lambda s: s.replace('{"id": "casa"', '{' + marca + '"id": "casa"', 1),
        'en_un_gasto': lambda s: s.replace('{"id": "x1"', '{' + marca + '"id": "x1"', 1),
        'en_q': lambda s: s.replace('"q": {', '"q": {' + marca, 1),
    }
    for nombre, f in tocs.items():
        antes = len(errs)
        txt_ok = {}
        def cambiar(s, f=f, nombre=nombre):
            t2 = f(s)
            txt_ok['cambio'] = t2 != s
            return t2
        await restaurar_archivo(pg, texto_base, tocar_texto=cambiar)
        pr = await pg.evaluate(JS_PROTO)
        R[f'ok_proto_{nombre}_se_escribio_el_archivo_malo'] = txt_ok.get('cambio', False)
        R[f'ok_proto_{nombre}_no_contamina'] = not pr['sucio']
        R[f'ok_proto_{nombre}_no_queda_adentro'] = pr['propios'] == []
        R[f'ok_proto_{nombre}_la_app_sigue'] = await pg.evaluate("()=>{try{bgState();return true}catch(e){return false}}") and len(errs) == antes

    # ---------------- html (esc, regla 6)
    HTML = ['<img src=x onerror=__hits++>', '<b>negrita</b>', '&<script>__hits=99</script>', "'\"><svg onload=__hits=7>", 'Gasto <i>x</i> 30 chars......']
    assert all(len(h) <= 30 for h in HTML)
    nombres = dict(zip(IDS, HTML))
    e = est_base(grp=grp_de(SUMA, nombres=nombres), gastos=[
        gasto(1, '2026-10-26', 20000, 'casa', HTML[0]), gasto(2, '2026-10-26', 5000, 'comida', HTML[1]), gasto(3, '2026-10-27', 7000, 'gustos', HTML[3]),
        gasto(4, '2026-10-27', 70000, OTROS, HTML[2]), gasto(5, '2026-10-27', 8000, 'familia', ''),
        # 6u.4 2 (1A): «Ver los {n} gastos ›» sale solo con más de 2 gastos; la casa lleva 3 para que la lista siga a un toque
        gasto(6, '2026-10-26', 3000, 'casa', HTML[0]), gasto(7, '2026-10-27', 4000, 'casa', HTML[0])])
    await pg.evaluate("()=>{window.__hits=0}")
    await aplicar_estado(pg, e, RELOJ)

    async def sin_html(donde):
        n = await pg.evaluate("()=>[window.__hits||0, document.querySelectorAll('#view img[src=x],#sheet img[src=x],#view svg[onload],#sheet svg[onload],#view script:not([src]),#sheet script').length, document.querySelectorAll('#view b,#sheet b').length]")
        return n

    h0 = await sin_html('tarjeta')
    # v8, fila 35: las cajitas se ven en la hoja «Lo básico» (textos_cajitas abre la hoja como la persona); el HTML tampoco se ejecuta ahí
    cajas = await textos_cajitas(pg)
    h0b = await sin_html('hoja lo básico')
    R['info_html_tarjeta_textos'] = cajas
    R['ok_html_tarjeta_se_ve_como_texto'] = len(cajas) == 5 and all(n in c for n, c in zip(HTML, cajas)) and h0[0] == 0 and h0[1] == 0 and h0b[0] == 0 and h0b[1] == 0
    # la hoja de un grupo con un gasto cuyo comercio es HTML, la lista y la hoja del gasto (con los seis botones de grupo)
    await tocar_caja(pg, 'casa')
    hj = await hoja(pg)
    R['ok_html_hoja_del_grupo_texto'] = bool(hj.get('abierta')) and HTML[0] in hj['texto']
    await tocar(pg, 'Ver los', exacto=False)
    hl = await hoja(pg)
    R['ok_html_lista_del_grupo_texto'] = bool(hl.get('abierta')) and HTML[0] in hl['texto']
    await tocar_fila(pg, 0)
    hg = await hoja(pg)
    R['ok_html_hoja_del_gasto_texto'] = bool(hg.get('abierta')) and HTML[0] in hg['titulo'] and all(n in ' '.join(b['texto'] for b in hg['botones']) for n in HTML[:5] if True)
    await cerrar_todo(pg)
    await tocar_en_tarjeta(pg, '#bgOther')
    hl = await hoja(pg)
    R['ok_html_lista_de_otros_texto'] = bool(hl.get('abierta')) and HTML[2] in hl['texto']
    await cerrar_todo(pg)
    await tocar(pg, T('bg_edit'), exacto=False, dentro='#bgCard')
    hs = await hoja(pg)
    R['ok_html_hoja_de_montos_texto'] = bool(hs.get('abierta')) and all(n in hs['texto'] or n in ' '.join(b['texto'] for b in hs['botones']) or n in ' '.join(c['valor'] for c in hs['campos']) for n in HTML)
    R['ok_html_hoja_de_montos_hay_botones_de_color'] = await tocar_48(pg, 0)
    hc = await hoja(pg)
    R['info_html_color_titulo'] = hc.get('titulo')
    R['ok_html_hoja_de_color_titulo'] = bool(hc.get('abierta')) and any(h in hc['titulo'] for h in HTML)
    await cerrar_todo(pg)
    await pg.evaluate("()=>document.querySelector('[data-action=pf-hand]').click()"); await esperar(pg, 500)   # en la v8 la fila está escondida (6v8.1 fila 26)
    hm = await hoja(pg)
    R['ok_html_anotar_a_mano_texto'] = bool(hm.get('abierta')) and all(n in ' '.join(b['texto'] for b in hm['botones']) for n in HTML)
    await cerrar_todo(pg)
    h1 = await sin_html('todo')
    R['ok_html_nada_se_ejecuto_ni_se_armo'] = h1[0] == 0 and h1[1] == 0
    # por un archivo: lo que pase con el nombre (el spec no dice si se descarta o se limpia), no se ejecuta
    await restaurar_archivo(pg, {'pro': {'on': True, 'g': g2, 'q': {'on': False, 'a': 0}, 'grp': grp_de(SUMA, nombres=nombres)}, 'essentials': 800000})
    await pg.evaluate("()=>{tab='savings';render(true)}"); await esperar(pg, 400)
    quedo = await pg.evaluate("()=>(S.pro.grp||[]).map(x=>[x.id,x.n,x.a,x.c])")
    R['info_html_archivo_queda'] = quedo
    h2 = await sin_html('archivo')
    R['ok_html_archivo_no_se_ejecuta'] = h2[0] == 0 and h2[1] == 0
    # 80-Q3 (6u.5b): un nombre con «<» o «>» de un archivo queda vacío (el de fábrica) y NO descarta los grupos enteros: ids, montos y colores entran
    R['ok_Q3_archivo_con_signos_no_descarta_los_grupos'] = [(i, a, c) for i, _, a, c in quedo] == [(x['id'], x['a'], x['c']) for x in grp_de(SUMA, nombres=nombres)]
    R['ok_Q3_archivo_con_signos_los_nombres_quedan_vacios'] = len(quedo) == 5 and all(n == '' for _, n, _, _ in quedo)
    # mezcla: se limpia solo el nombre malo; el bueno, con «&», comillas o tildes, se queda (se escapa al dibujar, regla 6)
    mezcla = {'casa': 'Mi casa', 'comida': '<b>x</b>', 'pasajes': 'Tom & Jerry', 'familia': 'a > b', 'gustos': 'Niñez "ok"'}
    await restaurar_archivo(pg, {'pro': {'on': True, 'g': g2, 'q': {'on': False, 'a': 0}, 'grp': grp_de(SUMA, nombres=mezcla)}, 'essentials': 800000})
    quedo = await pg.evaluate("()=>(S.pro.grp||[]).map(x=>x.n)")
    R['ok_Q3_archivo_mezcla_se_limpia_solo_el_nombre_malo'] = quedo == ['Mi casa', '', 'Tom & Jerry', '', 'Niñez "ok"']
    if quedo != ['Mi casa', '', 'Tom & Jerry', '', 'Niñez "ok"']:
        R['info_Q3_mezcla_quedo'] = quedo
    dif, m, rd, est = await revisar_actual(pg, RELOJ, D, etiqueta='[nombres limpios] ')
    R['ok_Q3_archivo_mezcla_dibuja_la_tarjeta'] = m['ok'] and not dif.d

    # ---------------- ejemplo (B1c)
    nom = {'casa': 'Mi casa', 'comida': 'El súper'}
    col = {'gustos': 'rosado', 'casa': 'violeta', 'familia': 'celeste'}
    e = est_base(grp=grp_de(SUMA, nombres=nom, colores=col), gastos=gastos_de(MAQUETA_S, '2026-10-26'))
    await aplicar_estado(pg, e, RELOJ)
    await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}shMore()}"); await esperar(pg, 500)
    clic = await pg.evaluate("()=>{const b=document.querySelector('[data-action=demo-load][data-k=base]');if(b){b.click();return true}return false}")
    await esperar(pg, 500)
    R['ok_ejemplo_se_pudo_tocar_el_ejemplo'] = clic
    pregunta = await pg.evaluate("()=>{const c=document.getElementById('confirm');return !!c&&c.classList.contains('open')}")
    R['ok_ejemplo_antes_pregunta_si_hay_gastos'] = pregunta      # R14 (H8)
    if pregunta:
        await confirmar(pg, 800)
    st = await estado_s(pg)
    pro = st['pro'] or {}
    got = [(x['id'], x.get('n', ''), x['a'], x['c']) for x in (pro.get('grp') or [])]
    esp = [(x['id'], x['n'], 0, x['c']) for x in grp_de(SUMA, nombres=nom, colores=col)]
    R['ok_ejemplo_deja_nombres_y_colores_y_montos_en_cero'] = got == esp
    if got != esp:
        R['info_ejemplo_quedo'] = got
    R['ok_ejemplo_la_lista_queda_vacia_y_el_PRO_prendido'] = (pro.get('g') or []) == [] and pro.get('on') is True
    dif, m, rd, est = await revisar_actual(pg, RELOJ, D, etiqueta='[ejemplo] ')
    R['ok_ejemplo_es_B0'] = m['b0'] and not dif.d
    R['ok_ejemplo_no_resta_nada'] = m['G'] == 0 and rd['queda']['big'] == din(abs(m['free']))
    # 80-Q4 (6u.5b): lo guardado en el teléfono con todos los montos en 0 (aquí, después del ejemplo, B1c) conserva nombres y colores al abrir la app otra vez
    ls_antes = await pg.evaluate("(k)=>localStorage.getItem(k)", KEY_POR_DEFECTO)
    await pg.reload(); await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}"); await esperar(pg, 700)
    ls_despues = await pg.evaluate("(k)=>localStorage.getItem(k)", KEY_POR_DEFECTO)
    st2 = await estado_s(pg)
    got2 = [(x['id'], x.get('n', ''), x['a'], x['c']) for x in ((st2['pro'] or {}).get('grp') or [])]
    R['ok_Q4_guardado_en_ceros_conserva_nombres_y_colores_al_abrir_otra_vez'] = got2 == esp and ls_antes is not None and ls_despues is not None
    if got2 != esp:
        R['info_Q4_quedo_asi'] = got2
    # y el mismo estado puesto como lo dejaría un teléfono (localStorage) en vez de una carga: sigue en B0 con los nombres y los colores
    dif, m, rd, est = await revisar_actual(pg, RELOJ, D, etiqueta='[Q4 recargado] ')
    R['ok_Q4_recargado_es_B0_y_cuadra_con_el_modelo'] = m['b0'] and not dif.d
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('c07-llegan', caso)
