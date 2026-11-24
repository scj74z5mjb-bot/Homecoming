"""c06-dos-numeros · 6u.2 B0 y 6u.6 «Dos números de lo básico»: nunca hay dos números de lo básico, venga el cambio de donde venga.

Los grupos valen solo si están guardados, Σ a > 0 y Σ a = lo básico. Si no, la tarjeta no tiene cajitas, la cuenta sigue con lo básico de Ajustes
y «Cuánto va a cada grupo» abre con los montos guardados y arriba «Hoy tenés {ess} de lo básico.».
6ad.2 y 6ad.3 (v7.87, «anotar gratis»; reemplazan B1d, 80-Q6 y 6u.6 «con ok falso, G = 0»): sin grupos válidos (B0, o el PRO apagado) y con salario y
lo básico, la tarjeta tiene un solo número X = ess − Sg y la barra azul (con el PRO prendido, además la puerta «Repartí lo básico en grupos ›»), y
G = máx(0, Sg − ess) + O resta de «Lo que te queda» (aquí la tele de ₡300,000 en «Otros» resta). Nunca hay dos números de lo básico: M = ess. Casos (cada uno termina comparando la pantalla con el modelo, con el S que quedó):
  ajustes        con el PRO apagado y los grupos guardados, cambiar lo básico en Ajustes; prender el PRO → se abre la hoja; B0
  hoja_basico    lo mismo desde la hoja «Lo básico» (con el PRO apagado)
  cerrar         con grupos buenos, abrir «Cambiar montos y colores», escribir otros montos y cerrar sin guardar: no cambia nada
  activar        prender el PRO por primera vez abre la hoja; cerrarla sin guardar deja B0 y lo básico como estaba
  archivo_cero   un archivo con grupos que suman 0: el S.pro.grp se descarta entero; B0
  archivo_distinto  un archivo con grupos buenos que no suman lo básico: B0 con los montos guardados escritos en la hoja
  subida         subir de la v7.70 con el PRO prendido (sin grupos, gastos con los grupos de antes): B0, los gastos se pasan (B3)
  respaldo       llega lo básico de otro teléfono (SH_KEYS lleva essentials y no S.pro): B0, y los gastos y los grupos siguen
Con la v7.70.4 falla: «bgState no existe».
"""
import os as _o_pegar  # v7.100 (spec 6az.8): «Pegar lo del banco» escondido en la beta; esta prueba lo enciende con window.HC_PEGAR
for _k in ('V764_INIT', 'V780_INIT', 'V790_INIT'):
    _o_pegar.environ.setdefault(_k, _o_pegar.path.join(_o_pegar.path.dirname(_o_pegar.path.abspath(__file__)), *(['..'] if _o_pegar.path.basename(_o_pegar.path.dirname(_o_pegar.path.abspath(__file__))) != 'pruebas' else []), 'pegar_init.js'))
import os, sys, json, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v780 import *  # noqa: E402,F401,F403
from _rev780 import aplicar_estado, revisar_actual  # noqa: E402
from _ui780 import hoja, tocar, escribir, afuera, confirmar, estado_s, abrir_lo_basico  # noqa: E402

# K134 (24 nov) · Sin PRO (spec 6v8.45; Wil 19 nov 23:26Z «ya el PRO como tal no existe»; la coordinadora lo pasó a prueba el 24 nov 14:18Z): la capa 69
# prende el PRO de todos y ya no hay «Activar el PRO». Lo que estos casos medían al tocar «Activar» (que se abre «Cuánto va a cada grupo» en B0, con su título,
# la cuenta de arriba y los montos guardados o en blanco) se mide igual, abriendo la hoja por donde llega la persona: Tu plata › «Lo básico» (la hoja de la
# fila 35) › «Repartí lo básico en grupos ›». Y se mide al revés lo que «Sin PRO» cambió: guardado apagado, se ve prendido; nada se abre solo; no hay «Activar».


async def repartir_por_toques(pg, T):
    """Tu plata › «Lo básico» › la hoja 'tpbg' › «Repartí lo básico en grupos ›». True solo si se tocaron las dos."""
    await abrir_lo_basico(pg)
    if await pg.evaluate("()=>!(sheetOpen()&&SHCUR&&SHCUR.k==='tpbg')"):
        return False
    return await tocar(pg, T('bg_start'), exacto=False, dentro='#sheet')


async def sin_activar(pg):
    """Sin PRO: ni la fila del PRO en Tu plata ni «Activar» en ninguna hoja que se abra desde ahí; el PRO prendido y ninguna hoja abierta sola."""
    return await pg.evaluate("()=>{tab='savings';render(true);return proOn()&&!document.getElementById('sheet').classList.contains('open')&&!document.querySelector('#view [data-action=pf-pro],[data-action=pf-toggle]')}")

SUMA_ANTES = {'casa': 300000, 'comida': 250000, 'pasajes': 100000, 'familia': 60000, 'gustos': 90000}


def base_apagado(**k):
    """PRO apagado, grupos guardados que suman lo básico (₡800,000), gastos en el período incluida una «tele» de ₡300,000 en «Otros»."""
    g = gastos_de(MAQUETA_S, '2026-10-26') + [gasto(90, '2026-10-27', 300000, OTROS, 'TELE')]
    return est_base(grp=grp_de(SUMA_ANTES), gastos=g, on=False, **k)


async def b0_ok(pg, R, k, D, que, ess_esperada, hay_gastos=True):
    """Después de lo que se hizo: es B0 (no dos números): se compara con el modelo y se exige que lo básico de la cuenta sea el de Ajustes (M = ess) y que
    lo que resta sea el G de 6ad.2 (antes: que no se restara nada, B1d)."""
    dif, m, rd, est = await revisar_actual(pg, RELOJ, D, etiqueta=f'[{k}] ')
    R[f'ok_{k}_{que}_pantalla_igual_al_modelo'] = not dif.d
    for asp, lst in dif.d.items():
        R[f'info_{k}_{que}_{asp}'] = lst[:3]
    R[f'ok_{k}_{que}_es_B0'] = m['on'] and m['b0'] and not m['ok']
    R[f'ok_{k}_{que}_lo_basico_es_{ess_esperada}'] = est['essentials'] == ess_esperada and m['ess'] == ess_esperada
    bs = await pg.evaluate("()=>bgState()")
    # 6ad.2: con ok falso y tarjeta, M = ess (un solo número de lo básico) y G = máx(0, Sg − M) + O (antes G = 0, 6u.6)
    R[f'ok_{k}_{que}_bgState_ok_falso_M_es_ess_y_G_de_6ad'] = bs['ok'] is False and bs['M'] == ess_esperada and bs['G'] == m['G'] == max(0, m['Sg'] - ess_esperada) + m['O']
    R[f'info_{k}_{que}_G'] = m['G']
    # 6ad.3 (cambia 80-Q6): «PRO prendido sin grupos: … la puerta «Repartí lo básico en grupos ›». La tarjeta ya no sale vacía»: número y puerta, sin cajitas
    R[f'ok_{k}_{que}_tarjeta_sin_cajitas_con_numero_y_repartir'] = (bool(rd['card']) and not rd['card']['cajas'] and rd['card']['big'] == sg(m['X'])
                                                                  and hay(tx(D, 'es', 'bg_start'), rd['card']['texto']))
    # 6ad.2: «Lo que te queda» es free − G y «Tu mes» lleva la fila −{G} solo con G > 0 (antes no se restaba nada)
    R[f'ok_{k}_{que}_resta_G_de_6ad'] = (bool(rd['queda']) and rd['queda']['big'] == din(abs(m['free'] - m['G'])) and rd['otros'] is None
                                         and (((rd['mes'] or {}).get('bgMore') is not None) == (m['G'] > 0)))
    return m, rd, est


async def como_en_el_recorrido(pg, R, k):
    """v8, fila 35 (spec 6v8.1 punto 1): #bgCard y «Pegar lo del banco» (que va debajo) salen de la pantalla juntos y solo se ven, como en la v7.114, en el
    recorrido del PRO. Exige que se escondan juntos y los deja como en el recorrido para medir Q6. Con la v7.114 no hace nada (devuelve None).
    OJO, para Diseño: fuera del recorrido «Pegar lo del banco» no tiene entrada en la v8; hoy no se nota porque 6az.8 lo apaga en la beta (HC_PEGAR)."""
    r = await pg.evaluate("""()=>{const b=document.getElementById('bgCard');if(!b||!b.classList.contains('tp-fuera'))return null;
      const p=b.nextElementSibling&&b.nextElementSibling.classList.contains('pf-paste')?b.nextElementSibling:null;const junto=!!p&&p.classList.contains('tp-fuera');
      b.classList.remove('tp-fuera');if(p)p.classList.remove('tp-fuera');return {junto,hay_pegar:!!p}}""")
    if r is not None:
        R[f'ok_{k}_v8_fila35_Pegar_sale_de_la_pantalla_con_la_tarjeta'] = r['junto']
    return r


async def hoja_dividir(pg, R, k, D, ess_hoy):
    """Lo que dice «Cuánto va a cada grupo» en B0: título, la frase de lo básico de hoy y los montos guardados ya escritos."""
    h = await hoja(pg)
    R[f'ok_{k}_hoja_abierta'] = bool(h.get('abierta'))
    if not h.get('abierta'):
        return None
    R[f'ok_{k}_hoja_titulo'] = hay(tx(D, 'es', 'bg_split_t'), h['titulo'])
    # 6v8.68 (P204): la frase de arriba lleva la cuenta contra lo básico de hoy (antes bg_now «Hoy tenés {amount} de lo básico.»)
    # la rama «Son {x} más que lo básico.» también con su monto: lo escrito en los campos menos lo básico de hoy (H4 de Revisión, 24 nov)
    suma = await pg.evaluate("()=>[...document.querySelectorAll('#sheetBody input[id^=bgA_]')].reduce((a,i)=>a+(Math.round(Number(String(i.value).replace(/,/g,'')))||0),0)")
    R[f'ok_{k}_hoja_dice_hoy_tenes'] = (hay('Te falta repartir', h['texto']) and hay('de ' + din(ess_hoy) + '.', h['texto'])) or (suma > ess_hoy and hay('Son ' + din(suma - ess_hoy) + ' más que lo básico.', h['texto']))
    return h


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(est=base_apagado(), arriba=False)
    D = await diccionario(pg)
    if not await requiere(pg, R, ('bgState',)):
        R['errores'] = errs
        return R
    T = lambda kk, **v: tx(D, 'es', kk, **v)   # noqa: E731

    # ---- ajustes: PRO apagado, cambiar lo básico en Ajustes
    await aplicar_estado(pg, base_apagado(), RELOJ)
    await pg.evaluate("()=>shSettings('sEss')"); await esperar(pg, 500)
    await pg.fill('#sEss', '750000')
    await pg.click('[data-action=set-save][data-k=ess]'); await esperar(pg, 600)
    st = await estado_s(pg)
    R['ok_ajustes_con_PRO_apagado_cambia_lo_basico'] = st['ess'] == 750000 and st['pro']['on'] is True   # K134 · guardado apagado, la capa 69 lo prende (antes: is False)
    dif, m, rd, est = await revisar_actual(pg, RELOJ, D, etiqueta='[ajustes apagado] ')
    # 6ad.2 (antes: sin tarjeta y sin resta con el PRO apagado, B1d): con el PRO apagado hay tarjeta de un solo número, sin cajitas ni puerta, y la tele
    # de ₡300,000 en «Otros» resta: G = máx(0, ₡520,900 − ₡750,000) + ₡300,000 = ₡300,000
    R['ok_ajustes_apagado_tarjeta_sin_grupos_y_resta_G'] = (rd['card'] is not None and not rd['card']['cajas'] and m['G'] == 300000
                                                            and rd['queda']['big'] == din(abs(m['free'] - m['G'])) and bool((rd['mes'] or {}).get('bgMore')) and not dif.d)
    R['ok_ajustes_sin_activar'] = await sin_activar(pg)   # K134 · antes ok_ajustes_hoja_del_PRO_con_activar: «Activar» en la hoja del PRO
    R['ok_ajustes_repartir_por_toques'] = await repartir_por_toques(pg, T)
    h = await hoja_dividir(pg, R, 'ajustes', D, 750000)
    if h:
        R['ok_ajustes_hoja_con_los_montos_guardados'] = [c['valor'].replace(',', '') for c in h['campos'] if c['amt']] == [str(SUMA_ANTES[i]) for i in IDS]
        await afuera(pg)
    await b0_ok(pg, R, 'ajustes', D, 'despues_de_cerrar', 750000)

    # ---- hoja_basico: la hoja «Lo básico» con el PRO apagado
    await aplicar_estado(pg, base_apagado(), RELOJ)
    await pg.evaluate("()=>shEss()"); await esperar(pg, 500)
    await pg.fill('#eEss', '700000')
    await pg.click('[data-action=ess-save]'); await esperar(pg, 600)
    st = await estado_s(pg)
    R['ok_hoja_basico_cambia_lo_basico'] = st['ess'] == 700000
    R['ok_hoja_basico_sin_activar'] = await sin_activar(pg)   # K134 · antes se tocaba «Activar» en la hoja del PRO
    R['ok_hoja_basico_repartir_por_toques'] = await repartir_por_toques(pg, T)
    h = await hoja_dividir(pg, R, 'hoja_basico', D, 700000)
    if h:
        await afuera(pg)
    await b0_ok(pg, R, 'hoja_basico', D, 'despues_de_cerrar', 700000)

    # ---- cerrar: con grupos buenos, escribir otros montos y cerrar sin guardar
    await aplicar_estado(pg, base_apagado() | {'pro': {**base_apagado()['pro'], 'on': True}}, RELOJ)
    d0 = await pg.evaluate("()=>bgState()")
    R['ok_cerrar_antes_hay_tarjeta'] = d0['ok'] is True
    R['ok_cerrar_se_abre_con_Cambiar_montos'] = await tocar(pg, T('bg_edit'), exacto=False, dentro='#bgCard') or await tocar(pg, T('bg_edit'), exacto=False, dentro='body')
    h = await hoja(pg)
    R['ok_cerrar_hoja_abierta_con_titulo'] = bool(h.get('abierta')) and hay(T('bg_split_t'), h.get('titulo', ''))
    R['ok_cerrar_hoja_abierta'] = bool(h.get('abierta'))
    R['info_cerrar_sale_hoy_tenes'] = hay(T('bg_now', amount='₡800,000'), h['texto'])   # el spec (línea 3629) la pide en B0; con grupos buenos no dice nada
    if h.get('abierta'):
        await escribir(pg, [c['amt'] for c in h['campos']].index(True), '123456')
        h2 = await hoja(pg)
        R['ok_cerrar_la_suma_se_mueve_mientras_escribis'] = hay('Te falta repartir ' + din(d0['M'] - (123456 + 500000)) + ' de ' + din(d0['M']) + '.', h2['texto'])   # 6v8.68 (antes «Lo básico al mes» con la suma abajo)
        await afuera(pg)
    st = await estado_s(pg)
    d1 = await pg.evaluate("()=>bgState()")
    R['ok_cerrar_sin_guardar_no_cambia_nada'] = st['ess'] == 800000 and [x['a'] for x in st['pro']['grp']] == [SUMA_ANTES[i] for i in IDS] and d1 == d0
    dif, m, rd, est = await revisar_actual(pg, RELOJ, D, etiqueta='[cerrar] ')
    R['ok_cerrar_pantalla_igual_al_modelo'] = not dif.d and m['ok']

    # ---- activar: prender el PRO la primera vez (sin grupos guardados)
    e = est_base(on=False, gastos=gastos_de(MAQUETA_S, '2026-10-26'))
    await aplicar_estado(pg, e, RELOJ)
    # K134 · Sin PRO: prenderlo ya no abre la hoja (lo prende la capa 69 sin abrir nada; 6v8.45 punto 1). Antes ok_activar_se_abre_la_hoja_sola; ahora al revés,
    # y la hoja se abre por los toques de la persona con los montos en blanco
    R['ok_activar_nada_se_abre_solo'] = await sin_activar(pg)
    R['ok_activar_repartir_por_toques'] = await repartir_por_toques(pg, T)
    h = await hoja_dividir(pg, R, 'activar', D, 800000)
    R['ok_activar_se_abre_la_hoja'] = bool(h)
    if h:
        R['ok_activar_montos_en_blanco'] = all(c['valor'] in ('', '0') for c in h['campos'] if c['amt']) and len([c for c in h['campos'] if c['amt']]) == 5
        await afuera(pg)
    await b0_ok(pg, R, 'activar', D, 'cerrando_sin_guardar', 800000)

    # ---- archivos: grupos que suman 0; grupos buenos que no suman lo básico
    async def restaurar(pro, ess=800000, nombre='archivo'):
        await aplicar_estado(pg, est_base(on=False), RELOJ)
        d = await pg.evaluate("()=>{const d=sample();d.onboarded=true;d.toured=true;d.tips={today:1,debts:1,money:1,progress:1,savings:1};return d}")
        d['essentials'] = ess; d['salary'] = 1150000; d['payday'] = 24; d['budget'] = 0; d['debts'] = []; d['payments'] = []
        d['fund'] = {'balance': 0, 'monthly': 100000, 'log': []}; d['yearly'] = []
        d['pro'] = pro
        f = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False, encoding='utf-8'); json.dump(d, f, ensure_ascii=False); f.close()
        await pg.evaluate("()=>shSettings()"); await esperar(pg, 400)
        await pg.set_input_files('#restoreFile', f.name); await esperar(pg, 500)
        try:
            await confirmar(pg, 700)
        except Exception as ex:
            R[f'info_{nombre}_sin_confirmacion'] = str(ex)[:100]
        os.unlink(f.name)
        return await estado_s(pg)

    gastos = gastos_de(MAQUETA_S, '2026-10-26')
    st = await restaurar({'on': True, 'g': gastos, 'q': {'on': False, 'a': 0}, 'grp': grp_de({i: 0 for i in IDS})}, 800000, 'archivo_cero')
    R['ok_archivo_cero_el_grp_se_descarta_entero'] = st['ess'] == 800000 and st['pro'] is not None and st['pro'].get('grp') is None
    await b0_ok(pg, R, 'archivo_cero', D, 'B0', 800000)
    parcial = {'casa': 200000, 'comida': 100000, 'pasajes': 50000, 'familia': 50000, 'gustos': 100000}   # Σ = 500,000 ≠ 800,000
    st = await restaurar({'on': True, 'g': gastos, 'q': {'on': False, 'a': 0}, 'grp': grp_de(parcial)}, 800000, 'archivo_distinto')
    R['ok_archivo_distinto_lo_basico_no_cambia'] = st['ess'] == 800000
    await b0_ok(pg, R, 'archivo_distinto', D, 'B0', 800000)
    await pg.evaluate("()=>{tab='savings';render(true)}"); await esperar(pg, 300)
    await tocar(pg, T('bg_start'), exacto=False, dentro='#bgCard') or await tocar(pg, T('bg_start'), exacto=False, dentro='body')
    h = await hoja_dividir(pg, R, 'archivo_distinto', D, 800000)
    if h:
        R['ok_archivo_distinto_hoja_con_los_montos_guardados'] = [c['valor'].replace(',', '') for c in h['campos'] if c['amt']] == [str(parcial[i]) for i in IDS]
        await afuera(pg)

    # ---- subida: lo que guardó la v7.70 con el PRO prendido (gastos con com / pas / rec / gus / ''; sin grupos)
    viejo = est_base(on=True)
    viejo['pro'] = {'on': True, 'g': [
        {'id': 'v1', 'd': '2026-10-26', 'a': 40000, 'k': 'com', 'g': 'b', 'm': '', 'src': 'mano'},
        {'id': 'v2', 'd': '2026-10-26', 'a': 25000, 'k': 'pas', 'g': 'b', 'm': '', 'src': 'mano'},
        {'id': 'v3', 'd': '2026-10-26', 'a': 300000, 'k': 'rec', 'g': 'b', 'm': '', 'src': 'mano'},
        {'id': 'v4', 'd': '2026-10-27', 'a': 18000, 'k': 'gus', 'g': 'q', 'm': '', 'src': 'pegado'},
        {'id': 'v5', 'd': '2026-10-27', 'a': 9000, 'k': '', 'g': 'q', 'm': '', 'src': 'mano'}], 'q': {'on': False, 'a': 0}}
    ctx2, pg2, errs2 = await nueva(est=viejo, arriba=False)
    await pg2.click('.tabs [data-tab=savings]'); await esperar(pg2, 600)
    g = await pg2.evaluate("()=>JSON.parse(JSON.stringify((S.pro||{}).g||[]))")
    R['ok_subida_los_gastos_se_pasan'] = [x['k'] for x in g] == ['comida', 'pasajes', 'casa', 'gustos', 'otros']
    dif, m, rd, est = await revisar_actual(pg2, RELOJ, D, etiqueta='[subida] ')
    R['ok_subida_es_B0_y_la_pantalla_igual_al_modelo'] = m['b0'] and not dif.d
    R['ok_subida_tarjeta_pide_repartir'] = bool(rd['card']) and not rd['card']['cajas'] and hay(T('bg_start'), rd['card']['texto'])
    # 6ad.2 (antes no restaba nada en B0): lo de los grupos (₡383,000) no pasa de lo básico; lo que no traía grupo (₡9,000, k '' → «Otros», B3) resta
    R['ok_subida_resta_lo_de_Otros_6ad'] = rd['queda']['big'] == din(abs(m['free'] - 9000)) and m['G'] == 9000
    R['ok_subida_lo_basico_sigue_igual'] = est['essentials'] == 800000
    R['errores_subida'] = errs2
    await ctx2.close()

    # ---- respaldo: llega lo básico de otro teléfono (essentials viaja en SH_KEYS, S.pro no)
    e = base_apagado() | {'pro': {**base_apagado()['pro'], 'on': True}}
    await aplicar_estado(pg, e, RELOJ)
    pre = await pg.evaluate("()=>bgState()")
    R['ok_respaldo_antes_hay_tarjeta'] = pre['ok'] is True
    res = await pg.evaluate("""()=>{const p=shared();p.essentials=900000;if(!okShared(p))return 'okShared dijo que no';applyShared(p);save(true);render(true);return 'ok'}""")
    R['ok_respaldo_el_plan_de_afuera_entra'] = res == 'ok'
    st = await estado_s(pg)
    R['ok_respaldo_grupos_y_gastos_se_quedan'] = st['pro'] is not None and [x['a'] for x in st['pro']['grp']] == [SUMA_ANTES[i] for i in IDS] and len(st['pro']['g']) == 6
    await b0_ok(pg, R, 'respaldo', D, 'despues_de_llegar', 900000)
    # y si llega el mismo plan (lo básico igual), la tarjeta sigue con cajitas
    res = await pg.evaluate("""()=>{const p=shared();p.essentials=800000;applyShared(p);save(true);render(true);return 'ok'}""")
    d2 = await pg.evaluate("()=>bgState()")
    R['ok_respaldo_con_lo_basico_igual_sigue_la_tarjeta'] = d2['ok'] is True and d2['G'] == pre['G']

    # ---- 80-Q6 (6u.5b, línea «80-Q6»; 6u.3 «Se quedan»): en B0 la tarjeta trae su título y la puerta, y «Pegar lo del banco» va debajo;
    # lo pegado se guarda. 6ad.2 (reemplaza B1d): lo pegado cuenta como en cualquier tarjeta sin grupos: en «Otros» resta entero. El texto pegado sigue la regla R2 de 6q (marca ₡, número, « en » comercio).
    PEGAR = T('pf_paste')
    abajo_js = """(t)=>{const N=s=>String(s||'').replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();const vis=e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'};
      const c=document.getElementById('bgCard');if(!c)return {card:false};const rc=c.getBoundingClientRect();
      const bs=[...document.querySelectorAll('#view button,#view [role=button],#view [data-action]')].filter(b=>vis(b)&&N(b.textContent).includes(t));
      const b=bs.filter(x=>!bs.some(o=>o!==x&&x.contains(o)))[0];if(!b)return {card:true,boton:false};
      const rb=b.getBoundingClientRect(),o=document.getElementById('bgOther'),ro=o&&vis(o)?o.getBoundingClientRect():null;
      return {card:true,boton:true,debajo_de_la_tarjeta:rb.top>=rc.bottom-1,debajo_de_otros:!ro||rb.top>=ro.bottom-1,dentro_de_la_tarjeta:c.contains(b),r:[rb.left,rb.top,rb.right,rb.bottom],rc:[rc.left,rc.top,rc.right,rc.bottom]}}"""
    eq6 = base_apagado() | {'pro': {**base_apagado()['pro'], 'on': True}, 'essentials': 750000}       # Σ grupos 800,000 ≠ 750,000: B0
    await aplicar_estado(pg, eq6, RELOJ)
    await como_en_el_recorrido(pg, R, 'Q6_B0')
    ab = await pg.evaluate(abajo_js, PEGAR)
    R['ok_Q6_B0_la_tarjeta_tiene_titulo_y_puerta_sin_cajitas'] = bool(ab.get('card')) and (await pg.evaluate("()=>{const c=document.getElementById('bgCard');return c?c.querySelectorAll('[data-g]').length:-1}")) == 0
    R['ok_Q6_B0_Pegar_lo_del_banco_esta_debajo_de_la_tarjeta'] = bool(ab.get('boton')) and ab.get('debajo_de_la_tarjeta') is True and ab.get('dentro_de_la_tarjeta') is False
    if not ab.get('boton'):
        R['info_Q6_B0_pegar_no_esta'] = ab
    G0 = await pg.evaluate("()=>bgState()")
    n0 = len(((await estado_s(pg))['pro'] or {}).get('g') or [])
    ab_ok = False
    if ab.get('boton'):
        await tocar(pg, PEGAR, exacto=False, dentro='#view', espera=700)
        hp = await hoja(pg)
        # el teléfono de la prueba no deja leer lo copiado: se abre la hoja con el cuadro (70-Q9)
        R['ok_Q6_B0_Pegar_abre_su_hoja_con_un_cuadro'] = bool(hp.get('abierta')) and len(hp.get('campos', [])) >= 1
        if hp.get('abierta') and hp.get('campos'):
            await escribir(pg, 0, 'Compra por ₡15,000 en FERRETERIA UNICA')
            ab_ok = await tocar(pg, T('pp_add'), exacto=True, espera=700)
    R['ok_Q6_B0_Pegar_anota'] = ab_ok
    st6 = await estado_s(pg)
    g6 = (st6['pro'] or {}).get('g') or []
    nuevo = [x for x in g6 if x.get('a') == 15000 and 'FERRETERIA' in str(x.get('m', '')).upper()]
    R['ok_Q6_B0_lo_pegado_se_guarda'] = len(g6) == n0 + 1 and len(nuevo) == 1
    G1 = await pg.evaluate("()=>bgState()")
    # 6ad.2: antes G = 0 en B0 (B1d). Ahora, con lo básico ₡750,000: G0 = máx(0, ₡520,900 − ₡750,000) + ₡300,000 (la tele) = ₡300,000, y lo pegado
    # (₡15,000) suma entero porque un comercio nuevo pegado cae en «Otros» (6ad.1): si cae en un grupo, la prueba falla (antes aceptaba los dos)
    sube = 15000
    R['ok_Q6_B0_lo_pegado_va_a_otros'] = bool(nuevo) and nuevo[0].get('k') == OTROS
    R['info_Q6_B0_pegado_k'] = nuevo[0].get('k') if nuevo else None
    R['ok_Q6_B0_lo_pegado_resta_como_dice_6ad'] = G0['G'] == 300000 and G1['G'] == G0['G'] + sube
    dif, m, rd, est = await revisar_actual(pg, RELOJ, D, etiqueta='[B0 después de pegar] ')
    R['ok_Q6_B0_despues_de_pegar_la_pantalla_es_B0_y_cuadra_con_el_modelo'] = m['b0'] and m['G'] == G1['G'] and not dif.d
    for asp, lst in dif.d.items():
        R[f'info_Q6_B0_{asp}'] = lst[:3]
    # con cajitas (no B0) el botón también va debajo de la tarjeta (6u.3, «Se quedan»)
    await aplicar_estado(pg, base_apagado() | {'pro': {**base_apagado()['pro'], 'on': True}}, RELOJ)
    await como_en_el_recorrido(pg, R, 'Q6_con_cajitas')
    ab2 = await pg.evaluate(abajo_js, PEGAR)
    R['ok_Q6_con_cajitas_Pegar_lo_del_banco_debajo_de_la_tarjeta_y_de_Otros'] = bool(ab2.get('boton')) and ab2.get('debajo_de_la_tarjeta') is True and ab2.get('debajo_de_otros') is True
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('c06-dos-numeros', caso)
