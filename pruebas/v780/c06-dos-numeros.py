"""c06-dos-numeros · 6u.2 B0 y 6u.6 «Dos números de lo básico»: nunca hay dos números de lo básico, venga el cambio de donde venga.

Los grupos valen solo si están guardados, Σ a > 0 y Σ a = lo básico. Si no, la tarjeta dice solo «Repartí lo básico en grupos ›», sin cajitas,
la cuenta sigue con lo básico de Ajustes (G = 0: no se resta nada) y «Cuánto va a cada grupo» abre con los montos guardados y arriba «Hoy tenés
{ess} de lo básico.». Casos (cada uno termina comparando la pantalla con el modelo, con el S que quedó):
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
import os, sys, json, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v780 import *  # noqa: E402,F401,F403
from _rev780 import aplicar_estado, revisar_actual  # noqa: E402
from _ui780 import hoja, tocar, escribir, afuera, confirmar, estado_s  # noqa: E402

SUMA_ANTES = {'casa': 300000, 'comida': 250000, 'pasajes': 100000, 'familia': 60000, 'gustos': 90000}


def base_apagado(**k):
    """PRO apagado, grupos guardados que suman lo básico (₡800,000), gastos en el período incluida una «tele» de ₡300,000 en «Otros»."""
    g = gastos_de(MAQUETA_S, '2026-10-26') + [gasto(90, '2026-10-27', 300000, OTROS, 'TELE')]
    return est_base(grp=grp_de(SUMA_ANTES), gastos=g, on=False, **k)


async def b0_ok(pg, R, k, D, que, ess_esperada, hay_gastos=True):
    """Después de lo que se hizo: es B0 (no dos números): se compara con el modelo y se exige que lo básico de la cuenta sea el de Ajustes y que no se reste nada."""
    dif, m, rd, est = await revisar_actual(pg, RELOJ, D, etiqueta=f'[{k}] ')
    R[f'ok_{k}_{que}_pantalla_igual_al_modelo'] = not dif.d
    for asp, lst in dif.d.items():
        R[f'info_{k}_{que}_{asp}'] = lst[:3]
    R[f'ok_{k}_{que}_es_B0'] = m['on'] and m['b0'] and not m['ok']
    R[f'ok_{k}_{que}_lo_basico_es_{ess_esperada}'] = est['essentials'] == ess_esperada and m['ess'] == ess_esperada
    bs = await pg.evaluate("()=>bgState()")
    R[f'ok_{k}_{que}_bgState_ok_falso_y_G_cero'] = bs['ok'] is False and bs['G'] == 0
    R[f'ok_{k}_{que}_tarjeta_dice_solo_repartir'] = bool(rd['card']) and not rd['card']['cajas'] and norm(rd['card']['texto']).replace('›', '').strip().casefold() == (tx(D, 'es', 'bg_title') + ' ' + tx(D, 'es', 'bg_start')).casefold()
    R[f'ok_{k}_{que}_no_resta_nada'] = rd['queda'] and rd['queda']['big'] == din(abs(m['free'])) and rd['otros'] is None and (rd['mes'] or {}).get('bgMore') is None
    return m, rd, est


async def hoja_dividir(pg, R, k, D, ess_hoy):
    """Lo que dice «Cuánto va a cada grupo» en B0: título, la frase de lo básico de hoy y los montos guardados ya escritos."""
    h = await hoja(pg)
    R[f'ok_{k}_hoja_abierta'] = bool(h.get('abierta'))
    if not h.get('abierta'):
        return None
    R[f'ok_{k}_hoja_titulo'] = hay(tx(D, 'es', 'bg_split_t'), h['titulo'])
    R[f'ok_{k}_hoja_dice_hoy_tenes'] = hay(tx(D, 'es', 'bg_now', amount=din(ess_hoy)), h['texto'])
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
    R['ok_ajustes_con_PRO_apagado_cambia_lo_basico'] = st['ess'] == 750000 and st['pro']['on'] is False
    dif, m, rd, est = await revisar_actual(pg, RELOJ, D, etiqueta='[ajustes apagado] ')
    R['ok_ajustes_apagado_sin_tarjeta_ni_resta'] = rd['card'] is None and rd['queda']['big'] == din(abs(m['free'])) and not (rd['mes'] or {}).get('bgMore') and not dif.d
    await pg.evaluate("()=>{tab='savings';render(true);shPro()}"); await esperar(pg, 500)
    R['ok_ajustes_hoja_del_PRO_con_activar'] = await tocar(pg, T('pf_on'), exacto=True)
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
    await pg.evaluate("()=>{tab='savings';render(true);shPro()}"); await esperar(pg, 500)
    await tocar(pg, T('pf_on'), exacto=True)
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
        R['ok_cerrar_la_suma_se_mueve_mientras_escribis'] = 'Lo básico al mes' in h2['texto'] and din(123456 + 500000) in h2['texto']
        await afuera(pg)
    st = await estado_s(pg)
    d1 = await pg.evaluate("()=>bgState()")
    R['ok_cerrar_sin_guardar_no_cambia_nada'] = st['ess'] == 800000 and [x['a'] for x in st['pro']['grp']] == [SUMA_ANTES[i] for i in IDS] and d1 == d0
    dif, m, rd, est = await revisar_actual(pg, RELOJ, D, etiqueta='[cerrar] ')
    R['ok_cerrar_pantalla_igual_al_modelo'] = not dif.d and m['ok']

    # ---- activar: prender el PRO la primera vez (sin grupos guardados)
    e = est_base(on=False, gastos=gastos_de(MAQUETA_S, '2026-10-26'))
    await aplicar_estado(pg, e, RELOJ)
    await pg.evaluate("()=>{shPro()}"); await esperar(pg, 500)
    await tocar(pg, T('pf_on'), exacto=True)
    h = await hoja_dividir(pg, R, 'activar', D, 800000)
    R['ok_activar_se_abre_la_hoja_sola'] = bool(h)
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
    R['ok_subida_no_resta_lo_anotado'] = rd['queda']['big'] == din(m['free']) and m['G'] == 0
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
    # lo pegado se guarda y no resta nada hasta que haya grupos (B1d). El texto pegado sigue la regla R2 de 6q (marca ₡, número, « en » comercio).
    PEGAR = T('pf_paste')
    abajo_js = """(t)=>{const N=s=>String(s||'').replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();const vis=e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'};
      const c=document.getElementById('bgCard');if(!c)return {card:false};const rc=c.getBoundingClientRect();
      const bs=[...document.querySelectorAll('#view button,#view [role=button],#view [data-action]')].filter(b=>vis(b)&&N(b.textContent).includes(t));
      const b=bs.filter(x=>!bs.some(o=>o!==x&&x.contains(o)))[0];if(!b)return {card:true,boton:false};
      const rb=b.getBoundingClientRect(),o=document.getElementById('bgOther'),ro=o&&vis(o)?o.getBoundingClientRect():null;
      return {card:true,boton:true,debajo_de_la_tarjeta:rb.top>=rc.bottom-1,debajo_de_otros:!ro||rb.top>=ro.bottom-1,dentro_de_la_tarjeta:c.contains(b),r:[rb.left,rb.top,rb.right,rb.bottom],rc:[rc.left,rc.top,rc.right,rc.bottom]}}"""
    eq6 = base_apagado() | {'pro': {**base_apagado()['pro'], 'on': True}, 'essentials': 750000}       # Σ grupos 800,000 ≠ 750,000: B0
    await aplicar_estado(pg, eq6, RELOJ)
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
    R['ok_Q6_B0_lo_pegado_no_resta_nada_G_sigue_en_0'] = (await pg.evaluate("()=>bgState()"))['G'] == 0 and G0['G'] == 0
    dif, m, rd, est = await revisar_actual(pg, RELOJ, D, etiqueta='[B0 después de pegar] ')
    R['ok_Q6_B0_despues_de_pegar_la_pantalla_es_B0_y_cuadra_con_el_modelo'] = m['b0'] and m['G'] == 0 and not dif.d
    for asp, lst in dif.d.items():
        R[f'info_Q6_B0_{asp}'] = lst[:3]
    # con cajitas (no B0) el botón también va debajo de la tarjeta (6u.3, «Se quedan»)
    await aplicar_estado(pg, base_apagado() | {'pro': {**base_apagado()['pro'], 'on': True}}, RELOJ)
    ab2 = await pg.evaluate(abajo_js, PEGAR)
    R['ok_Q6_con_cajitas_Pegar_lo_del_banco_debajo_de_la_tarjeta_y_de_Otros'] = bool(ab2.get('boton')) and ab2.get('debajo_de_la_tarjeta') is True and ab2.get('debajo_de_otros') is True
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('c06-dos-numeros', caso)
