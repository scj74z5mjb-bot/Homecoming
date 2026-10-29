"""c09-guardar · 6u.2 B8 y 6u.6 (`bgSave(montos)`): guardar los montos de «Cuánto va a cada grupo».

  escribe            bgSave({casa, comida, pasajes, familia, gustos}) deja S.essentials = M = Σ a, bgState().M igual y ok verdadero; los montos quedan en S.pro.grp;
                     los nombres y los colores que ya había no cambian; lo anotado (S.pro.g) y el resto del estado no se tocan; queda guardado en el teléfono (recargar)
  igual_que_ajustes  «Cambia lo mismo que hoy cuando se cambia lo básico en Ajustes»: con el mismo lo básico, la pantalla de Hoy entera, «Lo que te queda», «Por día»,
                     monthParts(), freeCash(), dayAmount(), fundStep(1..3) y aguiParts() son idénticos por los dos caminos (bgSave y la hoja de Ajustes), con la meta del
                     ahorro en 1, 2 y 3 meses, con aguinaldo, bajando y subiendo lo básico y en dólares. (Sin gastos anotados, porque con ellos la tarjeta sí cambia G.)
  de_cero            sin grupos guardados (B0) bgSave los crea: nombres de fábrica (n vacío) y los colores de fábrica de D4
  dolares            en otra moneda lo básico queda entero: $850.50 → $851; los montos de los grupos son enteros y su suma es S.essentials (si no, B0 volvería solo)
  suma_cero          «Guardar» no guarda si la suma da 0: bgSave con todo en 0 no cambia nada
  vuelve_a_pintar    después de bgSave y de render(), la tarjeta y «Lo que te queda» muestran lo nuevo (si la pantalla se pone al día sola, se anota; el spec no dice si bgSave dibuja)
Con la v7.70.4 falla: «bgSave no existe».
"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v780 import *  # noqa: E402,F401,F403
from _rev780 import aplicar_estado, revisar_actual  # noqa: E402
from _ui780 import estado_s  # noqa: E402

NUEVOS = {'casa': 200000, 'comida': 130000, 'pasajes': 40000, 'familia': 52000, 'gustos': 98900}   # Σ = 520,900
MAS = {'casa': 400000, 'comida': 300000, 'pasajes': 150000, 'familia': 80000, 'gustos': 70000}     # Σ = 1,000,000

OBS_JS = """()=>({mp:monthParts(),free:freeCash(),dia:dayAmount(),f1:fundStep(1),f2:fundStep(2),f3:fundStep(3),agui:(typeof aguiParts==='function'?aguiParts():null),
  ess:S.essentials})"""


async def observar(pg, reloj):
    """Todo lo que B8 dice que cambia, leído de la app (funciones que ya existían en la v7.70.4) y de las pantallas."""
    o = await pg.evaluate(OBS_JS)
    await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}tab='today';render(true)}"); await esperar(pg, 150)
    o['hoy'] = await pg.evaluate("()=>(document.getElementById('view')||{}).innerText||''")
    await pg.evaluate("()=>{tab='savings';render(true)}"); await esperar(pg, 150)
    o['plata'] = await pg.evaluate("""()=>{const N=s=>String(s==null?'':s).replace(/\\s+/g,' ').trim();const mc=document.getElementById('moneyCard'),dy=document.getElementById('mnDay');
      return {queda:mc?N(mc.innerText):null,dia:dy?N(dy.innerText):null}}""")
    return o


async def por_bgsave(pg, est, montos, reloj):
    await aplicar_estado(pg, est, reloj)
    await pg.evaluate("(m)=>{bgSave(m)}", montos)
    await esperar(pg, 200)
    return await observar(pg, reloj)


async def por_ajustes(pg, est, montos, reloj):
    """El camino de hoy: la hoja de Ajustes con la suma como número. (Con grupos guardados que ya no suman, la tarjeta pasa a B0; sin gastos, G = 0 igual.)"""
    await aplicar_estado(pg, est, reloj)
    v = sum(montos.values())
    await pg.evaluate("()=>shSettings('sEss')"); await esperar(pg, 500)
    await pg.fill('#sEss', str(v))
    await pg.click('[data-action=set-save][data-k=ess]'); await esperar(pg, 600)
    return await observar(pg, reloj)


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(est=est_base(grp=grp_de(MAQUETA_A)), arriba=False)
    D = await diccionario(pg)
    if not await requiere(pg, R, ('bgState', 'bgSave')):
        R['errores'] = errs
        return R

    # ---------------- escribe
    nombres = {'casa': 'Mi casa', 'gustos': 'Mis gustos'}
    colores = {'casa': 'violeta', 'comida': 'rosado', 'pasajes': 'dorado', 'familia': 'verde', 'gustos': 'celeste'}
    g0 = gastos_de({'casa': 50000, 'comida': 30000}, '2026-10-26') + [gasto(70, '2026-10-26', 9000, OTROS, 'cafe')]
    est = est_base(grp=grp_de(MAQUETA_A, nombres=nombres, colores=colores), gastos=g0)
    await aplicar_estado(pg, est, RELOJ)
    antes = await pg.evaluate("()=>JSON.parse(JSON.stringify(S))")
    await pg.evaluate("(m)=>{bgSave(m)}", NUEVOS); await esperar(pg, 250)
    S1 = await pg.evaluate("()=>JSON.parse(JSON.stringify(S))")
    bs = await pg.evaluate("()=>bgState()")
    R['ok_escribe_essentials_es_la_suma'] = S1['essentials'] == sum(NUEVOS.values())
    R['ok_escribe_bgState_M_y_ok'] = bs['ok'] is True and bs['M'] == sum(NUEVOS.values())
    R['ok_escribe_montos_en_los_grupos'] = {x['id']: x['a'] for x in (S1['pro'].get('grp') or [])} == NUEVOS
    R['ok_escribe_nombres_y_colores_iguales'] = [(x['id'], x.get('n', ''), x['c']) for x in S1['pro']['grp']] == [(x['id'], x.get('n', ''), x['c']) for x in antes['pro']['grp']]
    R['ok_escribe_lo_anotado_no_se_toca'] = S1['pro'].get('g') == antes['pro'].get('g')
    resto = lambda s: {k: v for k, v in s.items() if k not in ('essentials', 'pro', 'savedAt', 'upd', 'ts', 'v')}   # noqa: E731
    cambiaron = sorted(k for k in set(resto(antes)) | set(resto(S1)) if resto(antes).get(k) != resto(S1).get(k))
    R['ok_escribe_solo_cambia_lo_basico'] = cambiaron == []
    if cambiaron:
        R['info_escribe_cambiaron_ademas'] = cambiaron
    # guardado en el teléfono: recargar
    await pg.reload(); await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}"); await esperar(pg, 500)
    S2 = await pg.evaluate("()=>JSON.parse(JSON.stringify({e:S.essentials,g:(S.pro&&S.pro.grp)||null}))")
    R['ok_escribe_queda_guardado_al_recargar'] = S2['e'] == sum(NUEVOS.values()) and {x['id']: x['a'] for x in (S2['g'] or [])} == NUEVOS

    # ---------------- igual_que_ajustes
    def con(**k):
        e = est_base(grp=grp_de(MAQUETA_A), **k)
        return e
    escenarios = {
        'baja': (con(), NUEVOS),
        'sube': (con(), MAS),
        'ahorro_1_mes': (con(fund={'balance': 600000, 'monthly': 100000}), NUEVOS),       # 600k: 1 mes con 520,900, ninguno con 800,000
        'ahorro_2_meses': (con(fund={'balance': 1100000, 'monthly': 100000}), NUEVOS),    # 1,100,000 ≥ 2 × 520,900
        'ahorro_3_meses': (con(fund={'balance': 1600000, 'monthly': 100000}), NUEVOS),    # 1,600,000 ≥ 3 × 520,900
        'aguinaldo': (con(aguinaldo=600000, aguiYear=2026, fund={'balance': 300000, 'monthly': 100000}), MAS),
    }
    for nombre, (e, montos) in escenarios.items():
        a = await por_bgsave(pg, json.loads(json.dumps(e)), montos, RELOJ)
        b = await por_ajustes(pg, json.loads(json.dumps(e)), montos, RELOJ)
        difs = sorted(k for k in a if a[k] != b[k])
        R[f'ok_igual_que_ajustes_{nombre}'] = not difs
        if difs:
            R[f'info_igual_que_ajustes_{nombre}_difieren'] = {k: [str(a[k])[:120], str(b[k])[:120]] for k in difs[:4]}
    # los escalones del ahorro cambian de verdad (el caso no es vacío)
    f = [await por_bgsave(pg, json.loads(json.dumps(escenarios[n][0])), escenarios[n][1], RELOJ) for n in ('ahorro_1_mes', 'ahorro_2_meses', 'ahorro_3_meses')]
    R['ok_igual_que_ajustes_los_escalones_son_distintos'] = [(x['f1'], x['f2'], x['f3']) for x in f] == [(True, False, False), (True, True, False), (True, True, True)]
    # en dólares
    usd = est_base(grp=grp_de({'casa': 300, 'comida': 250, 'pasajes': 100, 'familia': 60, 'gustos': 90}), cur='$', salary=2500, essentials=800, fund={'balance': 0, 'monthly': 100})
    m_usd = {'casa': 200, 'comida': 130, 'pasajes': 40, 'familia': 52, 'gustos': 99}
    a = await por_bgsave(pg, json.loads(json.dumps(usd)), m_usd, RELOJ)
    b = await por_ajustes(pg, json.loads(json.dumps(usd)), m_usd, RELOJ)
    R['ok_igual_que_ajustes_dolares'] = a == b
    if a != b:
        R['info_igual_que_ajustes_dolares_difieren'] = {k: [str(a[k])[:120], str(b[k])[:120]] for k in a if a[k] != b[k]}

    # ---------------- de_cero (B0: no hay grupos guardados)
    e = est_base(grp=None)
    await aplicar_estado(pg, e, RELOJ)
    ok0 = await pg.evaluate("()=>bgState().ok")
    await pg.evaluate("(m)=>{bgSave(m)}", NUEVOS); await esperar(pg, 250)
    S3 = await estado_s(pg)
    R['ok_de_cero_estaba_en_B0'] = ok0 is False
    R['ok_de_cero_crea_los_cinco_grupos'] = [x['id'] for x in (S3['pro'] or {}).get('grp', [])] == IDS and {x['id']: x['a'] for x in S3['pro']['grp']} == NUEVOS
    R['ok_de_cero_nombres_de_fabrica_vacios'] = all((x.get('n') or '') == '' for x in S3['pro']['grp'])
    R['ok_de_cero_colores_de_fabrica_D4'] = {x['id']: x['c'] for x in S3['pro']['grp']} == COLOR_DE_FABRICA
    R['ok_de_cero_essentials'] = S3['ess'] == sum(NUEVOS.values())
    R['ok_de_cero_ahora_hay_tarjeta'] = await pg.evaluate("()=>bgState().ok") is True

    # ---------------- dólares: entero
    e = est_base(grp=grp_de({'casa': 300, 'comida': 250, 'pasajes': 100, 'familia': 60, 'gustos': 90}), cur='$', salary=2500, essentials=800, fund={'balance': 0, 'monthly': 100})
    await aplicar_estado(pg, e, RELOJ)
    await pg.evaluate("(m)=>{bgSave(m)}", {'casa': 300.5, 'comida': 300, 'pasajes': 250, 'familia': 0, 'gustos': 0}); await esperar(pg, 250)
    S4 = await estado_s(pg)
    R['ok_dolares_850_50_queda_851'] = S4['ess'] == 851
    R['ok_dolares_montos_enteros'] = all(isinstance(x['a'], int) or float(x['a']).is_integer() for x in S4['pro']['grp'])
    R['ok_dolares_la_suma_es_essentials'] = sum(x['a'] for x in S4['pro']['grp']) == S4['ess']
    R['ok_dolares_sigue_la_tarjeta'] = await pg.evaluate("()=>bgState().ok") is True
    # tres decimales que redondean distinto por grupo y en total: el spec no dice cuál; sí que no se rompe la igualdad
    await aplicar_estado(pg, e, RELOJ)
    await pg.evaluate("(m)=>{bgSave(m)}", {'casa': 100.4, 'comida': 100.4, 'pasajes': 100.4, 'familia': 0, 'gustos': 0}); await esperar(pg, 250)
    S5 = await estado_s(pg)
    R['info_dolares_100.4_x3_essentials'] = S5['ess']
    R['info_dolares_100.4_x3_montos'] = [x['a'] for x in S5['pro']['grp']]
    R['ok_dolares_100_4_x3_sigue_cuadrando'] = sum(x['a'] for x in S5['pro']['grp']) == S5['ess'] and await pg.evaluate("()=>bgState().ok") is True
    # colones con céntimos
    e = est_base(grp=grp_de(MAQUETA_A))
    await aplicar_estado(pg, e, RELOJ)
    await pg.evaluate("(m)=>{bgSave(m)}", {'casa': 200000.4, 'comida': 100000.4, 'pasajes': 0, 'familia': 0, 'gustos': 0}); await esperar(pg, 250)
    S6 = await estado_s(pg)
    R['ok_colones_con_centimos_cuadra'] = sum(x['a'] for x in S6['pro']['grp']) == S6['ess'] and float(S6['ess']).is_integer()

    # ---------------- suma_cero
    e = est_base(grp=grp_de(MAQUETA_A, nombres=nombres, colores=colores), gastos=g0)
    await aplicar_estado(pg, e, RELOJ)
    antes = await pg.evaluate("()=>JSON.parse(JSON.stringify(S))")
    await pg.evaluate("(m)=>{bgSave(m)}", {i: 0 for i in IDS}); await esperar(pg, 250)
    despues = await pg.evaluate("()=>JSON.parse(JSON.stringify(S))")
    R['ok_suma_cero_no_cambia_nada'] = despues == antes
    # y tampoco con nada (un objeto vacío) ni con números que no valen: no tumba la app y deja lo que había
    for nombre, valor in (('vacio', {}), ('texto', {i: 'abc' for i in IDS}), ('negativos', {i: -5 for i in IDS})):
        await aplicar_estado(pg, e, RELOJ)
        antes = await pg.evaluate("()=>JSON.parse(JSON.stringify(S))")
        r = await pg.evaluate("(m)=>{try{bgSave(m);return 'ok'}catch(e){return 'excepcion '+e.message}}", valor); await esperar(pg, 200)
        despues = await pg.evaluate("()=>JSON.parse(JSON.stringify(S))")
        R[f'info_suma_cero_{nombre}_responde'] = r        # el spec no dice qué pasa con montos que no son números
        R[f'ok_suma_cero_{nombre}_no_deja_B0_ni_mitad'] = (despues == antes) or (await pg.evaluate("()=>bgState().ok") is True and sum(x['a'] for x in despues['pro']['grp']) == despues['essentials'])

    # ---------------- vuelve_a_pintar
    e = est_base(grp=grp_de(MAQUETA_A), gastos=gastos_de({'casa': 50000}, '2026-10-26'))
    await aplicar_estado(pg, e, RELOJ)
    await pg.evaluate("(m)=>{bgSave(m)}", NUEVOS); await esperar(pg, 400)
    sola = await pg.evaluate("()=>{const b=document.querySelector('#bgCard .big');return b?b.textContent:null}")
    dif, m, rd, est2 = await revisar_actual(pg, RELOJ, D, etiqueta='[después de bgSave] ')
    R['ok_vuelve_a_pintar_todo_cuadra_con_el_modelo'] = m['ok'] and not dif.d
    if dif.d:
        R['info_vuelve_a_pintar_dif'] = {k: [str(x) for x in v[:2]] for k, v in dif.d.items()}
    R['info_vuelve_a_pintar_se_pone_al_dia_sola'] = (sola is not None and din(m['X']) in (sola or '').replace(' ', '')) if m['ok'] else None
    R['errores'] = errs
    return R


if __name__ == '__main__':
    solo_este('c09-guardar', caso)
