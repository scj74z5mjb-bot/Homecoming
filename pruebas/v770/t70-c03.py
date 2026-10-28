"""t70-c03 · spec 6q.4 3, 8–11 y 70-Q5, 70-Q6, 70-Q11: la hoja del PRO, la del ingreso con la quincena, «Lo básico», «Por semana» y la quincena.

  - La hoja del PRO: la etiqueta de 72, «Presupuesto PRO», una frase, el precio gris, «Activar el PRO» y «Ahora no» del mismo ancho y alto;
    «Activar» la prende y deja Tu plata; abierta otra vez dice «Apagar el PRO»; apagar deja los gastos guardados (R14).
  - «Lo básico» tiene la puerta «Anotá lo que gastás ›» y abre la hoja del PRO.
  - El ingreso, con el PRO: «Cambiar» pregunta «¿Cada cuánto te pagan?»; «Por quincena» con ₡0, con lo de todo el mes o más no guarda (se
    sacude y sigue abierto); con ₡700,000 guarda y la hoja cerrada tiene 4 cajitas («Del 1 al 15 · ₡700,000») sin «Si te pagan por quincena…»;
    «Una vez al mes» apaga la quincena y deja el monto.
  - La hoja «Por semana» (N3): con d ≥ 7, 2 × 2 («Lo gastado», «Te queda hoy», «Por día · entre {d} días», «Redondeado») y la última = la cajita.
  - La hoja de la quincena (N8): Entra − Sale − Lo gastado = Queda = la cajita, en las dos cajas.
Falla con la v7.66. Mutantes: m50 (la quincena guarda aunque a ≥ lo de todo el mes), m51 (sin la cuarta cajita).
"""
import datetime
from _v770 import solo_este, est_pro, gasto, poner, reloj_de, money

H = datetime.date(2026, 10, 10)
HOJA = r"""()=>{const b=document.getElementById('sheetBody');return {open:document.getElementById('sheet').classList.contains('open'),h3:(b.querySelector('h3')||{}).textContent,txt:b.innerText.replace(/\s+/g,' ').trim(),
  caj:[...b.querySelectorAll('.cajita')].map(x=>x.innerText.replace(/\s+/g,' ').trim()),seal:!!b.querySelector('.pf-seal-72'),
  btns:[...b.querySelectorAll('.pf-two .btn')].map(x=>{const r=x.getBoundingClientRect();return [x.textContent,Math.round(r.width),Math.round(r.height),x.className];}),
  shake:!!b.querySelector('.shake'),pro:S.pro?JSON.parse(JSON.stringify(S.pro)):null,tab,
  T:{on:t('pf_on'),off:t('pf_off'),no:t('pp_off_no'),t:t('pp_off_t'),q1:t('pp_q1'),quin:t('ing_quin'),ask:t('pp_q_ask'),spent:t('pp_spent_k'),today:t('pp_today'),round:t('day_round'),day:t('day_eb')}};}"""


async def tocar(pg, sel, ms=600):
    await pg.click(sel); await pg.wait_for_timeout(ms)


async def caso(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844, reloj=reloj_de(H))
    est = est_pro([gasto(1, '2026-10-05', 35000, 'gus')], on=False, salary=1000000, essentials=400000, payday=30)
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
    R['ok_prende'] = (not b['open']) and b['pro']['on'] is True and b['tab'] == 'savings' and len(b['pro']['g']) == 1
    await tocar(pg, '#view [data-action=pf-pro]')
    c = await pg.evaluate(HOJA)
    R['ok_dice_apagar'] = c['btns'][0][0] == c['T']['off']
    await tocar(pg, '[data-action=sheet-back]', 500)
    # «Lo básico» abre la hoja del PRO
    await pg.evaluate("()=>shEss()"); await pg.wait_for_timeout(500)
    await tocar(pg, '#sheetBody [data-action=pf-pro]')
    d = await pg.evaluate(HOJA)
    R['ok_lo_basico'] = d['h3'] == d['T']['t']
    await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(400)
    # el ingreso
    await pg.evaluate("()=>shIng(true)"); await pg.wait_for_timeout(500)
    e = await pg.evaluate(HOJA)
    R['ok_pregunta'] = e['T']['ask'] in e['txt'] and await pg.evaluate("()=>document.getElementById('sQ1w').hidden")
    await tocar(pg, '#sheetBody [data-action=pf-qm][data-v=q]', 300)
    malos = []
    for v in ('0', '1000000', '1500000'):
        await pg.fill('#sQ1', v)
        await tocar(pg, '#sheetBody [data-action=ing-save]', 400)
        x = await pg.evaluate(HOJA)
        if not (x['open'] and x['shake'] and x['pro']['q']['on'] is False):
            malos.append(v)
    R['info_no_guarda'] = malos
    R['ok_no_guarda'] = not malos
    await pg.fill('#sQ1', '700000')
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
    # «Por semana» (hoy 10, día de pago 30: d = 20)
    await tocar(pg, '#view [data-action=pf-week]')
    h = await pg.evaluate(HOJA)
    caja = await pg.evaluate("()=>{const b=proBox();return [b.n,b.per,b.r,b.G,b.d];}")
    R['info_semana'] = {'hoja': h['caj'], 'box': caja}
    T = h['T']
    R['ok_semana'] = h['caj'] == [f"{T['spent']} −{money(caja[3])}", f"{T['today']} {money(caja[2])}", f"{T['day']} {money(caja[1])} " + await pg.evaluate("(n)=>t('pp_over',{n})", caja[4]), f"{T['round']} {money(caja[0])}"]
    await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(400)
    # la quincena: Entra − Sale − Lo gastado = Queda = la cajita
    await tocar(pg, '#view [data-action=pf-quin]')
    q = await pg.evaluate("""()=>{const n=s=>{s=s.replace(/[^0-9−-]/g,'').replace('−','-');return +s;};return [...document.querySelectorAll('#sheetBody .pf-qbox')].map(b=>[...b.querySelectorAll('.runway strong')].map(x=>n(x.textContent)));}""")
    cj = await pg.evaluate("""()=>[...document.querySelectorAll('#view #pfQuin .cajita .num')].map(x=>+x.textContent.replace(/[^0-9−-]/g,'').replace('−','-'))""")
    R['info_quin'] = {'hoja': q, 'cajitas': cj}
    R['ok_quin'] = len(q) == 2 and all(sum(r[:-1]) == r[-1] for r in q) and [q[0][-1], q[1][-1]] == cj and len(q[0]) == 4 and len(q[1]) == 3
    # apagar deja los gastos
    await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(300)
    await tocar(pg, '#view [data-action=pf-pro]'); await tocar(pg, '#sheetBody [data-action=pf-toggle]', 700)
    k = await pg.evaluate(HOJA)
    R['ok_apaga_guarda'] = k['pro']['on'] is False and len(k['pro']['g']) == 1
    R['errores'] = errs
    await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t70-c03', caso)
