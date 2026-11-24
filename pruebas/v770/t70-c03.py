"""t70-c03 · spec 6q.4 3, 8–11 y 70-Q5, 70-Q6, 70-Q11, al día con 6u.4 (v7.80): la hoja del PRO, la del ingreso con la quincena, «Lo básico» y la quincena.

Cambios con 6u: al activar el PRO sin grupos guardados se abre «Cuánto va a cada grupo» (6u.4 pantalla 5, B0) en vez de dejar la pantalla sola; «Lo básico» con el PRO apagado
sigue abriendo la hoja del PRO (pantalla 6: «con el PRO apagado, todo queda como hoy») y con el PRO prendido y lo básico anotado lleva a la tarjeta (pantalla 6 y 80-Q5: la
puerta de la hoja «Lo básico» y la fila «Lo básico» de «Tu mes»); la hoja «Por semana» (N3) salió (6u.3): ya no hay `pf-week` y la cajita no existe. La quincena y la hoja de la
quincena siguen (B9), con un gasto en «Otros» para que «Lo gastado» no sea 0.

  - La hoja del PRO: la etiqueta de 72, «Presupuesto PRO», una frase, el precio gris, «Activar el PRO» y «Ahora no» del mismo ancho y alto;
    «Activar» la prende y deja Tu plata; abierta otra vez dice «Apagar el PRO»; apagar deja los gastos guardados (R14).
  - «Lo básico» tiene la puerta «Anotá lo que gastás ›» y abre la hoja del PRO.
  - El ingreso, con el PRO: «Cambiar» pregunta «¿Cada cuánto te pagan?»; «Por quincena» con ₡0, con lo de todo el mes o más no guarda (se
    sacude y sigue abierto); con ₡700,000 guarda y la hoja cerrada tiene 4 cajitas («Del 1 al 15 · ₡700,000») sin «Si te pagan por quincena…»;
    «Una vez al mes» apaga la quincena y deja el monto.
  - (retirado, 6u.3) La hoja «Por semana» (N3): ya no hay; en su lugar, que no haya ninguna puerta `pf-week` ni `pf-wk` en Tu plata.
  - La hoja de la quincena (N8): Entra − Sale − Lo gastado = Queda = la cajita, en las dos cajas.
v7.112 (7 nov): la fila «Lo básico» de «Tu mes» quedaba debajo del recorrido del PRO (6az.4), que sale solo; se cierra con «Saltar» antes de
tocarla (ok_toques estaba en rojo desde la v7.100 por eso: `#payOrder [data-action=ess]` sí existe, pero la página estaba quieta).
Falla con la v7.70.4 (al activar no se abre «Cuánto va a cada grupo» y «Lo básico» no lleva a la tarjeta). Mutantes: m50 (la quincena guarda aunque a ≥ lo de todo el mes), m51 (sin la cuarta cajita).
"""
import datetime
from _v770 import solo_este, est_pro, gasto, poner, reloj_de, money, cerrar_recorrido

H = datetime.date(2026, 10, 10)
# v7.101 · spec 6ba.9 1 d: en `caj` entran también las filas de la hoja del ingreso (#ingRows .runway: «Cada mes», «Día de pago», «Del 1 al 15», «Aguinaldo»), que antes eran cajitas; el texto es el mismo (rótulo y monto)
HOJA = r"""()=>{const b=document.getElementById('sheetBody');return {open:document.getElementById('sheet').classList.contains('open'),h3:(b.querySelector('h3')||{}).textContent,txt:b.innerText.replace(/\s+/g,' ').trim(),
  caj:[...b.querySelectorAll('.cajita,#ingRows .runway')].map(x=>x.innerText.replace(/\s+/g,' ').trim()),seal:!!b.querySelector('.pf-seal-72'),
  btns:[...b.querySelectorAll('.pf-two .btn')].map(x=>{const r=x.getBoundingClientRect();return [x.textContent,Math.round(r.width),Math.round(r.height),x.className];}),
  shake:!!b.querySelector('.shake'),pro:S.pro?JSON.parse(JSON.stringify(S.pro)):null,tab,
  /* v8 · spec 6v8.32 (fila 42, Wil 17 nov 04:39Z): la hoja del PRO se titula «Homecoming PRO» (pp_all_t); sin esa clave, pp_off_t como antes */
  T:{on:t('pf_on'),off:t('pf_off'),no:t('pp_off_no'),t:(typeof I18N!=='undefined'&&I18N.es&&I18N.es.pp_all_t)?t('pp_all_t'):t('pp_off_t'),q1:t('pp_q1'),quin:t('ing_quin'),ask:t('pp_q_ask'),spent:t('pp_spent_k')}};}"""


PERDIDOS = []


async def tocar(pg, sel, ms=600):
    # un toque o un campo que no está (la pantalla no quedó como debía) se anota en ok_toques en vez de tumbar el caso: un mutante lo agarra por un valor, no por una excepción
    try:
        await pg.click(sel, timeout=4000)
    except Exception:
        PERDIDOS.append(sel)
    await pg.wait_for_timeout(ms)


async def llenar(pg, sel, v):
    try:
        await pg.fill(sel, v, timeout=4000)
    except Exception:
        PERDIDOS.append(sel)


async def caso(nueva):
    R = {}
    del PERDIDOS[:]
    ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(H))
    est = est_pro([gasto(1, '2026-10-05', 35000, 'otros')], on=False, salary=1000000, essentials=400000, payday=30)
    await poner(pg, est)
    if not await pg.evaluate("()=>typeof shPro==='function'"):
        R['ok_hay'] = False; await ctx.close(); return R
    await pg.evaluate("()=>{tab='savings';render();}"); await pg.wait_for_timeout(500)
    await tocar(pg, '#view [data-action=pf-pro]')
    a = await pg.evaluate(HOJA)
    R['info_pro'] = a['btns']
    R['ok_pro_hoja'] = (a['seal'] and a['h3'] == a['T']['t'] and [x[0] for x in a['btns']] == [a['T']['on'], a['T']['no']]
                        and a['btns'][0][1:3] == a['btns'][1][1:3] and a['btns'][0][3] == a['btns'][1][3])
    await tocar(pg, '#sheetBody [data-action=pf-toggle]', 800)
    b = await pg.evaluate(HOJA)
    # 6u.4 pantalla 5 (B0): al activar sin grupos guardados se abre «Cuánto va a cada grupo» con «Hoy tenés {ess} de lo básico.» (6u.5, copiado del spec)
    R['info_prende'] = {'h3': b['h3'], 'txt': b['txt'][:160], 'tab': b['tab'], 'on': b['pro']['on']}
    R['ok_prende'] = b['pro']['on'] is True and b['tab'] == 'savings' and len(b['pro']['g']) == 1 and 'grp' not in b['pro']
    R['ok_prende_abre_los_grupos'] = b['open'] and b['h3'] == 'Cuánto va a cada grupo' and 'Te falta repartir' in b['txt'] and 'de ' + money(400000) + '.' in b['txt']  # 6v8.68 (P204): antes «Hoy tenés {ess} de lo básico.»
    await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(400)
    await tocar(pg, '#view [data-action=pf-pro]')
    c = await pg.evaluate(HOJA)
    R['ok_dice_apagar'] = c['btns'][0][0] == c['T']['off']
    await tocar(pg, '[data-action=sheet-back]', 500)
    # con el PRO apagado «Lo básico» sigue abriendo la hoja del PRO (6u.4 pantalla 6: «todo queda como hoy»)
    await pg.evaluate("()=>{S.pro.on=false;save();render();}"); await pg.wait_for_timeout(400)
    await pg.evaluate("()=>shEss()"); await pg.wait_for_timeout(500)
    await tocar(pg, '#sheetBody [data-action=pf-pro]')
    d = await pg.evaluate(HOJA)
    R['ok_lo_basico_apagado'] = d['open'] and d['h3'] == d['T']['t']
    await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(400)
    # con el PRO prendido y lo básico repartido (bgSave de 6u.6), la puerta de la hoja «Lo básico» y la fila «Lo básico» de «Tu mes» llevan a la tarjeta (80-Q5)
    await pg.evaluate("()=>{S.pro.on=true;bgSave({casa:150000,comida:100000,pasajes:50000,familia:40000,gustos:60000});save();tab='savings';render();}"); await pg.wait_for_timeout(500)
    puertas = {}
    for nom, abrir, sel in (('hoja', "()=>{tab='today';render();shEss();}", '#sheetBody .doors .door'), ('tumes', "()=>{tab='savings';render();}", '#payOrder [data-action=ess]')):
        await pg.evaluate(abrir); await pg.wait_for_timeout(500)
        # v7.112 · desde la v7.100 (spec 6az.4) la tarjeta con grupos abre sola el recorrido del PRO la primera vez que se ve en Tu plata: la
        # página queda quieta (body.touring) y la fila «Lo básico» de «Tu mes» no se puede tocar. Se cierra como la cierra la persona
        # («Saltar», #tourSkip) y después se toca la fila. No cambia lo que se mide.
        await cerrar_recorrido(pg)
        await tocar(pg, sel, 900)
        puertas[nom] = await pg.evaluate("()=>({sheet:document.getElementById('sheet').classList.contains('open'),tab,card:!!document.getElementById('bgCard'),ess:S.essentials})")
        await pg.evaluate("()=>{closeSheet(true);tab='today';render();}"); await pg.wait_for_timeout(400)
    R['info_puertas'] = puertas
    R['ok_lo_basico_prendido'] = all((not v['sheet']) and v['tab'] == 'savings' and v['card'] and v['ess'] == 400000 for v in puertas.values())
    await pg.evaluate("()=>{tab='savings';render();}"); await pg.wait_for_timeout(400)
    R['ok_sin_por_semana'] = await pg.evaluate("()=>!document.querySelector('#view [data-action=pf-week],#view [data-action=pf-wk],#mnWeek')")
    # el ingreso
    await pg.evaluate("()=>shIng(true)"); await pg.wait_for_timeout(500)
    e = await pg.evaluate(HOJA)
    R['ok_pregunta'] = e['T']['ask'] in e['txt'] and await pg.evaluate("()=>document.getElementById('sQ1w').hidden")
    await tocar(pg, '#sheetBody [data-action=pf-qm][data-v=q]', 300)
    malos = []
    for v in ('0', '1000000', '1500000'):
        await llenar(pg, '#sQ1', v)
        await tocar(pg, '#sheetBody [data-action=ing-save]', 400)
        x = await pg.evaluate(HOJA)
        if not (x['open'] and x['shake'] and x['pro']['q']['on'] is False):
            malos.append(v)
            if not x['open']:       # guardó y cerró la hoja (lo que no debe): se vuelve a abrir para que el caso siga y diga cuál falló, no que se caiga
                await pg.evaluate("()=>shIng(true)"); await pg.wait_for_timeout(500)
                await tocar(pg, '#sheetBody [data-action=pf-qm][data-v=q]', 300)
    R['info_no_guarda'] = malos
    R['ok_no_guarda'] = not malos
    await llenar(pg, '#sQ1', '700000')
    await tocar(pg, '#sheetBody [data-action=ing-save]', 700)
    f = await pg.evaluate(HOJA)
    R['info_guarda'] = f['caj']
    R['ok_guarda'] = (f['pro']['q'] == {'on': True, 'a': 700000} and len(f['caj']) == 4 and f['caj'][2] == f"{f['T']['q1']} {money(700000)}"
                      and f['T']['quin'] not in f['txt'])
    await pg.evaluate("()=>shIng(true)"); await pg.wait_for_timeout(400)
    await tocar(pg, '#sheetBody [data-action=pf-qm][data-v=m]', 300)
    await tocar(pg, '#sheetBody [data-action=ing-save]', 700)
    g = await pg.evaluate(HOJA)
    R['ok_una_vez'] = g['pro']['q'] == {'on': False, 'a': 700000} and len(g['caj']) == 3 and g['T']['quin'] in g['txt']
    await pg.evaluate("()=>{S.pro.q={on:true,a:700000};save();closeSheet(true);render();}"); await pg.wait_for_timeout(400)
    # la quincena: Entra − Sale − Lo gastado = Queda = la cajita
    await tocar(pg, '#view [data-action=pf-quin]')
    q = await pg.evaluate("""()=>{const n=s=>{s=s.replace(/[^0-9−-]/g,'').replace('−','-');return +s;};return [...document.querySelectorAll('#sheetBody .pf-qbox')].map(b=>[...b.querySelectorAll('.runway strong')].map(x=>n(x.textContent)));}""")
    cj = await pg.evaluate("""()=>[...document.querySelectorAll('#view #pfQuin .cajita .num')].map(x=>+x.textContent.replace(/[^0-9−-]/g,'').replace('−','-'))""")
    R['info_quin'] = {'hoja': q, 'cajitas': cj}
    # v7.95 · spec 6an: afuera queda una sola cajita, la de la quincena de hoy (el 10, la primera); las dos siguen en la hoja
    R['ok_quin'] = (len(q) == 2 and all(sum(r[:-1]) == r[-1] for r in q) and cj == [q[0][-1]] and len(q[0]) == 4 and len(q[1]) == 3
                    and q[0][2] == -35000)      # B9: hoy 10, lo gastado desde el 1 = «Otros» ₡35,000 (los grupos, 0): «Lo gastado −₡35,000»
    # apagar deja los gastos
    await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(300)
    await tocar(pg, '#view [data-action=pf-pro]'); await tocar(pg, '#sheetBody [data-action=pf-toggle]', 700)
    k = await pg.evaluate(HOJA)
    R['ok_apaga_guarda'] = k['pro']['on'] is False and len(k['pro']['g']) == 1
    R['ok_toques'] = PERDIDOS == []
    if PERDIDOS:
        R['info_toques_perdidos'] = PERDIDOS[:6]
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t70-c03', caso)
