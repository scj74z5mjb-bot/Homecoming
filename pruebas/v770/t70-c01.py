"""t70-c01 · spec 6q.4 1, 2 y 12, 6q.3 N2, N4, N5, N7, N9 y R13: lo que se ve en Tu plata con el PRO prendido y apagado.

Se lee la pantalla (no las funciones) y se compara con pro_ref:
  - la cajita de la izquierda: «Por semana» / «Hasta el {día}» / «No alcanza por», el monto del modelo y «con lo anotado»; con «Hasta el…»
    la de los días sin «hasta el {día}» (3 A); los dos rótulos ocupan lo mismo y los números a la misma altura (25 B, 70-Q7);
  - «Pegar lo del banco», celeste (70-Q19: el botón ancho celeste de las fotos aprobadas), también en la hoja «Esta semana»; las barras de «Tu mes» (lo básico, deudas, ahorro y el total, con el ancho del modelo) y «Gastaste {G}» /
    «No alcanza por» debajo del total; «Esta semana · W» y «Sin grupo · n»; «Primera» / «Segunda» con el monto del modelo, «queda» y la frase;
  - la frase del ✓ debajo de «Lo que te queda» (cajitas 10 A; sin el PRO, no: 23 A);
  - «Anotar a mano ›» y «Presupuesto PRO · Activo ›»; el primer consejo del recorrido con pp_ct_mn1_b;
  - PRO apagado: la fila «PRO · Anotá lo que gastás» con la etiqueta de 44 y nada del PRO; sin lo básico (R13): solo la fila del PRO.
En español y en inglés, a 320 y 390.
Falla con la v7.66 (no hay nada del PRO). Mutantes: m44 (sin «con lo anotado»), m45 (la barra del total con --ring-1), m46 (la de hoy sin restar lo anotado).
El celeste de «Pegar» (70-Q19) falla con 0a2f2ed (era «btn wide», azul). La frase del ✓ con el PRO (10 A, 70-Q1 corregido) falla con 0a2f2ed.
"""
import datetime, json
from _v770 import solo_este, est_pro, gasto, poner, reloj_de, leer_con, filas_peso, deuda, money, M

H = datetime.date(2026, 10, 20)
T = deuda('d1', 'Tarjeta', 'card', 500000, 50000, 20, apr=0)
G = [gasto(1, '2026-10-19', 35000, 'gus', 'SODA'), gasto(2, '2026-10-20', 8000, ''), gasto(3, '2026-10-02', 500000, 'com')]
FUND = {'balance': 100000, 'monthly': 60000, 'log': [{'id': 'f1', 'date': '2026-10-01', 'amount': 30000}]}

# 70-Q19 (corregido el 21 oct) · «Pegar lo del banco» es el botón ancho celeste de las fotos aprobadas: el fondo y la letra de un botón con
# background --accent-soft y color --cta (los tokens, leídos en la página), no el azul de «btn wide» (fondo --cta)
CELESTE = r"""window.pfCeleste=b=>{if(!b)return null;const s=getComputedStyle(b),x=document.createElement('i');x.style.cssText='background:var(--accent-soft);color:var(--cta)';document.body.appendChild(x);
  const k=getComputedStyle(x),o={bg:s.backgroundColor,fg:s.color,wantBg:k.backgroundColor,wantFg:k.color,w:Math.round(b.getBoundingClientRect().width)};x.remove();o.ok=o.bg===o.wantBg&&o.fg===o.wantFg;return o;};"""
LEE = r"""()=>{const v=document.getElementById('view'),q=s=>v.querySelector(s),tx=e=>e?e.innerText.replace(/\s+/g,' ').trim():null;
  const c=q('#mnTop .cajitas'),cs=c?[...c.querySelectorAll('.cajita')]:[];
  const ey=cs.map(x=>x.querySelector('.eyebrow').getBoundingClientRect()),nu=cs.map(x=>{const n=x.querySelector('.num');return n?n.getBoundingClientRect().top:null;});
  const bars={};v.querySelectorAll('#payOrder .pfbar').forEach(b=>{const r=b.closest('.row-btn,.mn-tot');const k=r.id==='mnTot'?'tot':(r.getAttribute('data-action')||'')+(r.dataset.scroll||'');bars[k]={w:parseFloat(b.querySelector('i').style.width),c:b.getAttribute('style')};});
  return {cajitas:cs.map(tx),ids:cs.map(x=>x.id),eyeH:ey.map(r=>Math.round(r.height)),eyeT:ey.map(r=>Math.round(r.top)),numT:nu.map(x=>x==null?null:Math.round(x)),
    paste:!!q('[data-action=pf-paste]'),pasteC:pfCeleste(q('[data-action=pf-paste]')),bars,tline:tx(q('#pfTLine')),okh:(h=>h?{t:tx(h),trasTotal:(e=>!!e&&e.getBoundingClientRect().bottom<=h.getBoundingClientRect().top+.5)(q('#pfTLine')||q('#mnTot')),antesSemana:(e=>!e||h.getBoundingClientRect().bottom<=e.getBoundingClientRect().top+.5)(q('#pfWkC')),enTuMes:!!h.closest('#payOrder')}:null)(q('#pfOkHint')),wk:[...v.querySelectorAll('#pfWkC .cajita')].map(tx),
    quin:[...v.querySelectorAll('#pfQuin .cajita')].map(tx),qph:tx(q('#pfQPh')),qeb:tx(q('#pfQuin > .eyebrow')),
    doors:[...v.querySelectorAll('.doors .door')].map(tx),seal:(()=>{const s=q('.door .pf-seal-44');return s?[Math.round(s.getBoundingClientRect().width),Math.round(s.getBoundingClientRect().height)]:null;})(),
    hand:!!q('[data-action=pf-hand]'),tour:(TIPS.savings()[0]||{}).b,
    T:{okh:t('mn_o_hint'),wk:t('px_wk_eb'),log:t('pp_logged'),q1s:t('pp_q1s'),q2s:t('pp_q2s'),left:t('pf_q_left'),qeb:t('pp_q_eb'),wh:t('pf_wk_h'),nog:t('pf_nog'),hand:t('pf_hand'),pro:t('pp_off_t'),act:t('pf_active'),row:t('pf_row'),tag:t('pf_tag'),short:t('mn_short')},
    ox:document.documentElement.scrollWidth-innerWidth};}"""


async def una(nueva, lang, W, R, pref):
    ctx, pg, errs = await nueva(W, 844, reloj=reloj_de(H))
    est = est_pro(G, q={'on': True, 'a': 700000}, debts=[T], budget=50000, payday=24, fund=FUND, lang=lang, salary=1650000)
    await poner(pg, est)
    await pg.evaluate("()=>{tab='savings';render();}"); await pg.wait_for_timeout(700)
    has = await pg.evaluate("()=>typeof proBox==='function'")
    R[f'ok_{pref}hay'] = has
    if not has:
        await ctx.close(); return errs
    await pg.evaluate('()=>{' + CELESTE + '}')
    a = await pg.evaluate(LEE)
    app = await leer_con(pg, est, H)        # las partes que ya prueban otras (monthParts, monthPayments)
    await pg.evaluate("()=>render()"); await pg.wait_for_timeout(500)
    Tt = a['T']; parts = app['parts']
    cur = est.get('cur', '₡')
    m = M.caja(est, H, parts)
    R[f'info_{pref}cajitas'] = a['cajitas']
    lab = {'week': Tt['wk'], 'short': Tt['short']}.get(m[0])
    R[f'ok_{pref}caja'] = (m is not None and a['ids'][0] == 'mnWeek' and money(m[1], cur) in a['cajitas'][0] and Tt['log'] in a['cajitas'][0]
                           and (lab is None or a['cajitas'][0].startswith(lab)))
    R[f'ok_{pref}dias_sin_hasta'] = (m[0] != 'until') or ('24' not in a['cajitas'][1].split(' ', 3)[-1])
    R[f'ok_{pref}simetria'] = W < 360 or (a['eyeT'][0] == a['eyeT'][1] and a['eyeH'][0] == a['eyeH'][1] and a['numT'][0] == a['numT'][1])
    R[f'ok_{pref}pegar'] = a['paste']
    R[f'info_{pref}pegar_celeste'] = a['pasteC']
    R[f'ok_{pref}pegar_celeste'] = bool(a['pasteC'] and a['pasteC']['ok'])
    await pg.evaluate("()=>shWeek()"); await pg.wait_for_timeout(500)
    sw = await pg.evaluate("()=>pfCeleste(document.querySelector('#sheetBody [data-action=pf-paste]'))")
    R[f'info_{pref}pegar_celeste_semana'] = sw
    R[f'ok_{pref}pegar_celeste_semana'] = bool(sw and sw['ok'])
    await pg.evaluate("()=>closeSheet(true)"); await pg.wait_for_timeout(300)
    b = M.barras(est, H, parts, sum(x['paidTotal'] + x['part'] for x in app['rows']))
    R[f'info_{pref}barras'] = a['bars']
    want = {'ess': b[0], 'month': b[1], 'tabfundCard': b[2], 'tot': b[3]}
    ok = True
    for k, w in want.items():
        g = a['bars'].get(k)
        ok = ok and (g is not None and abs(g['w'] - round(w * 100, 1)) < .06)
    colores = {'ess': '--ring-1', 'month': '--ring-2', 'tabfundCard': '--ring-3', 'tot': '--ring-4'}
    ok = ok and all(colores[k] in a['bars'][k]['c'] for k in colores if k in a['bars']) and len(a['bars']) == 4
    R[f'ok_{pref}barras'] = ok
    ln = b[4]
    R[f'ok_{pref}linea_total'] = ln is not None and a['tline'] is not None and money(ln[1], cur) in a['tline']
    W_, n = M.semana(est, H)
    R[f'ok_{pref}semana'] = a['wk'] == [f"{Tt['wh']} {money(W_, cur)} ›", f"{Tt['nog']} {n} ›"]
    Q = M.quincena(est, H, parts, filas_peso(app))
    sg = lambda x: ('−' + money(-x, cur)) if x < 0 else money(x, cur)
    R[f'info_{pref}quin'] = {'app': a['quin'], 'frase': a['qph'], 'modelo': Q and [Q['q1'], Q['qhp'], Q['move'], Q['short']]}
    R[f'ok_{pref}quin'] = (Q is not None and a['qeb'] == Tt['qeb'].upper() or a['qeb'] == Tt['qeb']) and a['quin'] == [
        f"{Tt['q1s']} {sg(Q['q1'])} {Tt['left']} ›", f"{Tt['q2s']} {sg(Q['qhp'])} {Tt['left']} ›"] and (
        (Q['move'] is not None and money(Q['move'], cur) in (a['qph'] or '')) or (Q['move'] is None and Q['short'] is None and a['qph'] is None))
    R[f'ok_{pref}filas'] = a['hand'] and any(Tt['pro'] in d and Tt['act'] in d for d in a['doors']) and a['seal'] is None
    R[f'ok_{pref}recorrido'] = a['tour'] == 'pp_ct_mn1_b'
    # cajitas 10 A (con el PRO): la frase del ✓ justo debajo de «Lo que te queda» (y de su línea «Gastaste…»), antes de «Esta semana»
    R[f'info_{pref}10a'] = a['okh']
    R[f'ok_{pref}10a'] = bool(a['okh']) and a['okh']['t'] == Tt['okh'] and a['okh']['trasTotal'] and a['okh']['antesSemana'] and a['okh']['enTuMes']
    R[f'ok_{pref}sin_desborde'] = a['ox'] <= 0
    # PRO apagado: la fila con la etiqueta de 44 y nada más del PRO
    await pg.evaluate("()=>{S.pro.on=false;save();render();}"); await pg.wait_for_timeout(500)
    o = await pg.evaluate(LEE)
    R[f'info_{pref}apagado'] = {'cajitas': o['cajitas'], 'doors': o['doors'], 'seal': o['seal']}
    R[f'ok_{pref}apagado'] = (o['seal'] == [44, 44] and any(d == f"{Tt['tag']} {Tt['row']} ›" for d in o['doors']) and not o['paste'] and not o['bars']
                              and not o['wk'] and not o['quin'] and o['tline'] is None and o['okh'] is None and not o['hand'] and o['ids'][0] == 'mnDay' and o['tour'] == 'ct_mn1_b')
    # R13: sin lo básico, solo la fila «Presupuesto PRO · Activo»
    await pg.evaluate("()=>{S.pro.on=true;S.essentials=0;save();render();}"); await pg.wait_for_timeout(500)
    z = await pg.evaluate(LEE)
    R[f'info_{pref}r13'] = z['doors']
    R[f'ok_{pref}r13'] = (not z['paste'] and not z['bars'] and not z['wk'] and not z['quin'] and not z['hand'] and 'mnWeek' not in z['ids']
                          and any(Tt['pro'] in d and Tt['act'] in d for d in z['doors']))
    await ctx.close()
    return errs


async def caso(nueva):
    R = {}
    errs = []
    for lang in ('es', 'en'):
        for W in (320, 390):
            errs += await una(nueva, lang, W, R, f'{lang}{W}_')
    R['errores'] = errs
    return R


if __name__ == '__main__':
    solo_este('t70-c01', caso)
