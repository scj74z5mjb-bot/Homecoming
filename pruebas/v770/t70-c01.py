"""t70-c01 · spec 6q.4 1, 2 y 12, 6q.3 N7, N9 y R13, al día con 6u.2, 6u.3 y 6u.4 (v7.80): lo que se ve en Tu plata con el PRO prendido y apagado.

Se lee la pantalla (no las funciones) y se compara con pro_ref (bg, queda, por_dia, quincena):
  - «Lo que te queda» (#moneyCard .big) es free − G (B7) y «Por día» (#mnDay) el de free − G entre los días del período; con free − G < 0 la tarjeta dice «No alcanza por {G − free}»
    y «Por día» no sale (C5);
  - la tarjeta de lo básico #bgCard (6u.4 punto 1), debajo de «Lo que te queda» y arriba de «Tu mes» (BG_ARRIBA = false): el título, X = M − Sg, «te quedan de {M}» o «te pasaste de {M}»,
    la barra azul, la frase, las 5 cajitas [data-g] en el orden de D1 con su r_i y «de {a_i}» o «te pasaste» (D5), la sexta «Lo básico al mes», y la fila #bgOther solo con O > 0;
  - sin grupos guardados (B0): 6ad.2 y 6ad.3 (v7.87; cambian 80-Q6 y B1d): el título, el número X = ess − Sg, «te quedan de {ess}», la barra azul,
    «Lo que anotaste · {Sg + O} ›» y «Repartí lo básico en grupos ›»; «Pegar lo del banco» debajo; G = máx(0, Sg − ess) + O resta;
  - «Pegar lo del banco», celeste (70-Q19), debajo de la tarjeta;
  - «Tu mes»: sin barras (6u.3, 1A) ni «Gastaste {G}»; la fila #bgMore «Otros y lo que te pasaste −{G}» justo encima del total solo con G > 0; el total con free − G (80-Q1);
    la frase del ✓ (#pfOkHint) justo debajo del total y, cuando no alcanza, antes de «Qué podés mover ›» (6u.3, 70-Q1);
  - la quincena: «Primera» / «Segunda» con el monto del modelo (B9), «queda» y la frase;
  - «Anotar a mano ›» y «Presupuesto PRO · Activo ›»; el primer consejo del recorrido con pp_ct_mn1_b;
  - PRO apagado: 6ad.1, 6ad.3 y 6ad.7 (v7.87; antes «nada del PRO, ni tarjeta»): la fila «PRO · Presupuesto por grupo ›» con la etiqueta de 44, y además
    la tarjeta de un número sin cajitas ni puerta, «Pegar lo del banco», «Anotar a mano ›», la quincena (gratis), la frase del ✓ y la fila −{G} de
    «Tu mes»; «Lo que te queda» y «Por día» con free − G; el consejo pp_ct_mn1_b. Sin lo básico (R13/B1b): solo la fila del PRO.
En español y en inglés, a 320 y 390.
Cambios con 6u: salen la cajita «Por semana» (mnWeek), «Esta semana», «Sin grupo» y las barras de «Tu mes»; entran la tarjeta #bgCard, la fila #bgMore y el total con free − G.
Los textos nuevos están copiados de la tabla de 6u.5 (no de la app); los que ya existían y 6u.5 dice que «se usan igual» se leen del diccionario.
Falla con la v7.70.4 (no hay #bgCard, ni #bgMore, y «Por día» no restaba nada). Mutantes: b10 (la tarjeta sin restar «Otros» en X), b11 (el total de «Tu mes» sin G),
b12 (la barra grande sin tope), b13 (el 3er cajita sin «te pasaste» en negrita).
El celeste de «Pegar» (70-Q19) falla con 0a2f2ed (era «btn wide», azul).
"""
import os as _o_pegar  # v7.100 (spec 6az.8): «Pegar lo del banco» escondido en la beta; esta prueba lo enciende con window.HC_PEGAR
for _k in ('V764_INIT', 'V780_INIT', 'V790_INIT'):
    _o_pegar.environ.setdefault(_k, _o_pegar.path.join(_o_pegar.path.dirname(_o_pegar.path.abspath(__file__)), *(['..'] if _o_pegar.path.basename(_o_pegar.path.dirname(_o_pegar.path.abspath(__file__))) != 'pruebas' else []), 'pegar_init.js'))
import datetime, json
from _v770 import solo_este, est_pro, gasto, poner, reloj_de, leer_con, filas_peso, deuda, money, M

H = datetime.date(2026, 10, 20)
H15 = datetime.date(2026, 10, 10)   # K226: un día del 1 al 15
T = deuda('d1', 'Tarjeta', 'card', 500000, 50000, 20, apr=0)
G = [gasto(1, '2026-10-19', 35000, 'gustos', 'SODA'), gasto(2, '2026-10-20', 8000, 'otros'), gasto(3, '2026-10-02', 500000, 'casa')]
G15 = [gasto(1, '2026-10-02', 35000, 'gustos', 'SODA'), gasto(2, '2026-10-08', 8000, 'otros'), gasto(3, '2026-10-02', 500000, 'casa')]   # K226: los mismos gastos, antes del 10
FUND = {'balance': 100000, 'monthly': 60000, 'log': [{'id': 'f1', 'date': '2026-10-01', 'amount': 30000}]}

# 6u.5 (copiados del spec). v7.89 · 6ac.1: bg_edit cambió a propósito (antes «Cambiar montos y colores» / «Change amounts and colors»)
TX = {
    'es': {'bg_title': 'Lo básico hasta tu día de pago', 'bg_of': 'te quedan de {amount}', 'bg_over_of': 'te pasaste de {amount}',
           'bg_hint': 'Lo que te queda en cada grupo. Tocá uno para anotar ahí.', 'bg_over': 'te pasaste', 'bg_edit': 'Cambiar montos, colores y emojis', 'bg_none': 'sin monto',
           'bg_other_row': 'Otros, hasta tu día de pago', 'bg_start': 'Repartí lo básico en grupos', 'bg_more_row': 'Otros y lo que te pasaste', 'bg_de': 'de {amount}', 'bg_other': 'Otros', 'bg_over_row': 'Lo que te pasaste',
           'g_casa': 'Casa', 'g_familia': 'Familia y salud',
           'bg_all_row': 'Lo que anotaste'},   # 6ad.5
    'en': {'bg_title': 'Basics until payday', 'bg_of': 'left out of {amount}', 'bg_over_of': 'over your {amount}',
           'bg_hint': 'What you have left in each group. Tap one to log there.', 'bg_over': 'over', 'bg_edit': 'Change amounts, colors and emojis', 'bg_none': 'no amount',
           'bg_other_row': 'Other until payday', 'bg_start': 'Split your basics into groups', 'bg_more_row': 'Other and what you went over', 'bg_de': 'of {amount}', 'bg_other': 'Other', 'bg_over_row': 'What you went over',
           'g_casa': 'Home', 'g_familia': 'Family and health',
           'bg_all_row': 'What you logged'},   # 6ad.5
}

# 70-Q19 (corregido el 21 oct) · «Pegar lo del banco» es el botón ancho celeste de las fotos aprobadas: el fondo y la letra de un botón con
# background --accent-soft y color --cta (los tokens, leídos en la página), no el azul de «btn wide» (fondo --cta)
CELESTE = r"""window.pfCeleste=b=>{if(!b)return null;const s=getComputedStyle(b),x=document.createElement('i');x.style.cssText='background:var(--accent-soft);color:var(--cta)';document.body.appendChild(x);
  const k=getComputedStyle(x),o={bg:s.backgroundColor,fg:s.color,wantBg:k.backgroundColor,wantFg:k.color,w:Math.round(b.getBoundingClientRect().width)};x.remove();o.ok=o.bg===o.wantBg&&o.fg===o.wantFg;return o;};"""
LEE = r"""()=>{const v=document.getElementById('view'),q=s=>v.querySelector(s),tx=e=>e?e.innerText.replace(/\s+/g,' ').trim():null;
  const c=q('#mnTop .cajitas'),cs=c?[...c.querySelectorAll('.cajita')]:[];
  const card=q('#bgCard'),y=e=>e?Math.round(e.getBoundingClientRect().top+scrollY):null,bot=e=>e?Math.round(e.getBoundingClientRect().bottom+scrollY):null;
  const w=e=>{const i=e&&e.querySelector('i');return i?parseFloat(i.style.width):null;};
  const bold=e=>e?[...e.querySelectorAll('b,strong')].map(x=>x.textContent.trim()):[];
  const ok=q('#pfOkHint'),mv=q('.mv-row'),tot=q('#mnTot'),po=q('#payOrder');
  return {cajitas:cs.map(tx),ids:cs.map(x=>x.id),queda:tx(q('#moneyCard .big')),qEb:tx(q('#moneyCard .eyebrow')),
    card:card?{title:tx(card.querySelector('.eyebrow')),big:tx(card.querySelector('.big')),money:tx(card.querySelector('.money')),hint:tx(card.querySelector('.bg-hint')),
      door:tx(card.querySelector('.door')),bar:w(card.querySelector('.bg-big')),
      caj:[...card.querySelectorAll('[data-g]')].map(x=>({g:x.dataset.g,t:tx(x),bar:w(x.querySelector('.bg-b')),bold:bold(x),dot:!!x.querySelector('.bg-dot'),chev:/›/.test(x.innerText)})),
      edit:tx(card.querySelector('#bgEdit')),top:y(card),bottom:bot(card),texto:tx(card)}:null,
    other:tx(q('#bgOther')),otherAfter:q('#bgOther')&&card?y(q('#bgOther'))>=y(card.querySelector('.bg-caj'))+10:null,
    paste:!!q('[data-action=pf-paste]'),pasteC:pfCeleste(q('[data-action=pf-paste]')),pasteTop:y(q('[data-action=pf-paste]')),
    mnTopBottom:bot(q('#mnTop')),mnTopTop:y(q('#mnTop')),poTop:y(po),
    bars:v.querySelectorAll('#payOrder .pfbar,#payOrder .bar').length,tline:tx(q('#pfTLine')),gastaste:/Gastaste|You spent|Spent/.test(po?po.innerText:''),
    more:tx(q('#bgMore')),moreBottom:bot(q('#bgMore')),totTop:y(tot),tot:tx(tot),totAmt:tx(q('#mnTot .amt')),totName:tx(q('#mnTot .name')),
    okh:ok?{t:tx(ok),top:y(ok),antesMover:!mv||bot(ok)<=y(mv)+.5,trasTotal:!!tot&&y(ok)>=bot(tot)-.5,enTuMes:!!ok.closest('#payOrder')}:null,mover:!!mv,
    quin:[...v.querySelectorAll('#pfQuin .cajita')].map(tx),qph:tx(q('#pfQPh')),qeb:tx(q('#pfQuin > .eyebrow')),
    /* v7.95 · spec 6an: afuera hay una sola cajita (#pfQNow) y ni rótulo encima ni frase debajo; la frase vive en la hoja (shQuin): se abre, se lee y se cierra */
    qfrase:(()=>{if(!document.getElementById('pfQNow'))return null;const abrio=!sheetOpen();if(abrio)shQuin();const p=document.querySelector('#sheetBody p.body');const r=p?tx(p):'';if(abrio)closeSheet(true);return r})(),
    doors:[...v.querySelectorAll('.doors .door')].map(tx),seal:(()=>{const s=q('.door .pf-seal-44');return s?[Math.round(s.getBoundingClientRect().width),Math.round(s.getBoundingClientRect().height)]:null;})(),
    hand:!!q('[data-action=pf-hand]'),tour:(TIPS.savings()[0]||{}).b,
    T:{okh:t('mn_o_hint'),day:t('day_eb'),left:t('mn_left_eb'),short:t('mn_short'),q1s:t('pp_q1s'),q2s:t('pp_q2s'),qleft:t('pf_q_left'),qeb:t('pp_q_eb'),qn1:t('pf_qn1'),qn2:t('pf_qn2'),qfalta:t('pf_q_falta'),qqueda:t('pf_q_queda'),pro:t('pp_off_t'),act:t('pf_active'),
      row:t('pf_row'),tag:t('pf_tag'),hand:t('pf_hand'),paste:t('pf_paste'),com:t('pf_g_com'),pas:t('pf_g_pas'),gus:t('pf_g_gus')},
    ox:document.documentElement.scrollWidth-innerWidth};}"""


def sg(n, cur='₡'):
    return ('−' + money(-n, cur)) if n < 0 else money(n, cur)


def minus(s):
    return s.lower()


async def poner_y_leer(pg, est):
    await poner(pg, est)
    await pg.evaluate("()=>{tab='savings';render();}"); await pg.wait_for_timeout(700)
    await pg.evaluate('()=>{' + CELESTE + '}')
    a = await pg.evaluate(LEE)
    app = await leer_con(pg, est, H)        # las partes que ya prueban otras (monthParts, monthPayments)
    await pg.evaluate("()=>render()"); await pg.wait_for_timeout(500)
    return a, app


def comprobar_tarjeta(a, app, est, lang, R, p):
    """B6 y 6u.4 punto 1: todo lo de la tarjeta contra el modelo."""
    tx_, parts = TX[lang], app['parts']
    m = M.bg(est, H, parts)
    c = a['card']
    nom = {'casa': tx_['g_casa'], 'comida': a['T']['com'], 'pasajes': a['T']['pas'], 'familia': tx_['g_familia'], 'gustos': a['T']['gus']}
    R[f'ok_{p}tarjeta_hay'] = bool(c) and m['ok']
    if not (c and m['ok']):
        return
    R[f'ok_{p}tarjeta_titulo'] = minus(c['title']) == minus(tx_['bg_title'])
    R[f'ok_{p}tarjeta_X'] = c['big'] == sg(m['X'])
    R[f'ok_{p}tarjeta_de'] = c['money'] == tx_['bg_over_of' if m['X'] < 0 else 'bg_of'].replace('{amount}', money(m['M']))
    R[f'ok_{p}tarjeta_barra'] = c['bar'] is not None and abs(c['bar'] - round(min(1, m['Sg'] / m['M']) * 100, 1)) < .06
    R[f'ok_{p}tarjeta_frase'] = c['hint'] == tx_['bg_hint']
    R[f'ok_{p}tarjeta_orden'] = [x['g'] for x in c['caj']] == list(M.BG_IDS)
    mal = []
    for x in c['caj']:
        g = x['g']
        a_i = next(y['a'] for y in est['pro']['grp'] if y['id'] == g)
        r_i, s_i = m['r'][g], m['s'][g]
        if a_i > 0:
            num, sub = sg(r_i), (tx_['bg_over'] if r_i < 0 else tx_['bg_de'].replace('{amount}', money(a_i)))
            barra = round(min(1, s_i / a_i) * 100, 1)
        else:
            num, sub = (sg(-s_i) if s_i > 0 else tx_['bg_none']), None
            barra = 100.0 if s_i > 0 else 0.0
        t_ = x['t']
        bien = (nom[g] in t_ and num in t_ and (sub is None or sub in t_) and x['dot'] and x['chev'] and x['bar'] is not None and abs(x['bar'] - barra) < .06
                and ((r_i < 0 and a_i > 0) == (tx_['bg_over'] in x['bold'])))      # D5: «te pasaste» en negrita solo cuando se pasó
        if not bien:
            mal.append([g, t_, num, sub, x['bar'], barra, x['bold']])
    R[f'info_{p}cajitas'] = [x['t'] for x in c['caj']]
    R[f'ok_{p}tarjeta_cajitas'] = mal == []
    if mal:
        R[f'info_{p}tarjeta_cajitas_mal'] = mal
    R[f'ok_{p}tarjeta_sexta'] = bool(c['edit']) and money(m['M']) in c['edit'] and tx_['bg_edit'] in c['edit']
    R[f'ok_{p}tarjeta_otros'] = (a['other'] is None) if m['O'] == 0 else (a['other'] is not None and tx_['bg_other_row'] in a['other'] and money(m['O']) in a['other'])


async def una(nueva, lang, W, R, pref):
    ctx, pg, errs = await nueva(W, 844, reloj=reloj_de(H))
    cur = '₡'
    est = est_pro(G, q={'on': True, 'a': 700000}, debts=[T], budget=50000, payday=24, fund=FUND, lang=lang, salary=1650000, grp='auto')
    await poner(pg, est)
    has = await pg.evaluate("()=>typeof bgState==='function'&&document.getElementById('view')!==null")
    R[f'ok_{pref}hay'] = has
    if not has:
        await ctx.close(); return errs
    a, app = await poner_y_leer(pg, est)
    Tt, parts = a['T'], app['parts']
    m = M.bg(est, H, parts)
    R[f'info_{pref}cajitas_arriba'] = a['cajitas']
    # B7: «Lo que te queda» = free − G; «Por día» entre los días del período
    queda = M.queda(parts, m['G'])
    R[f'ok_{pref}queda'] = a['queda'] == money(queda, cur) and m['G'] == 8000 and queda == parts['free'] - 8000
    pd = M.por_dia(parts, m['G'], H, est['payday'])
    R[f'ok_{pref}por_dia'] = a['ids'][:1] == ['mnDay'] and a['cajitas'][0].startswith(Tt['day']) and money(pd, cur) in a['cajitas'][0]
    R[f'ok_{pref}simetria_arriba'] = len(a['cajitas']) == 2
    # la tarjeta (6u.4 punto 1) y su lugar: debajo de «Lo que te queda» y arriba de «Tu mes» (BG_ARRIBA = false, 6u.1)
    comprobar_tarjeta(a, app, est, lang, R, pref)
    R[f'ok_{pref}tarjeta_lugar'] = bool(a['card']) and a['mnTopBottom'] <= a['card']['top'] + 1 and a['card']['bottom'] <= a['poTop'] + 1
    R[f'ok_{pref}pegar'] = a['paste']
    R[f'ok_{pref}pegar_debajo'] = a['paste'] and bool(a['card']) and a['pasteTop'] >= a['card']['bottom'] - 1 and a['pasteTop'] <= a['poTop']
    R[f'info_{pref}pegar_celeste'] = a['pasteC']
    R[f'ok_{pref}pegar_celeste'] = bool(a['pasteC'] and a['pasteC']['ok'])
    # sin «Por semana», «Esta semana», «Sin grupo» ni barras (6u.3, 1A)
    R[f'ok_{pref}sin_lo_retirado'] = ('mnWeek' not in a['ids'] and a['bars'] == 0 and a['tline'] is None and not a['gastaste']
                                       and not any(x in ' '.join(a['cajitas']).lower() for x in ('por semana', 'per week', 'sin grupo', 'no group')))
    # «Tu mes»: la fila de G justo encima del total, el total con free − G (80-Q1) y la frase del ✓ justo debajo (70-Q1)
    # 3B (Wilmer 29 oct 03:38:12Z, spec 6u B7): el nombre de la fila es por lo que trae: «Otros» (solo O), «Lo que te pasaste» (solo lo de más)
    # u «Otros y lo que te pasaste» (los dos). Antes (2B/3B no decididos): siempre bg_more_row.
    clave_G = 'bg_more_row' if m['O'] > .004 and m['G'] - m['O'] > .004 else 'bg_other' if m['O'] > .004 else 'bg_over_row'
    R[f'info_{pref}fila_G_clave'] = clave_G
    R[f'ok_{pref}fila_G'] = bool(a['more']) and TX[lang][clave_G] in a['more'] and ('−' + money(m['G'])) in a['more'] and a['moreBottom'] <= a['totTop'] + 1
    R[f'ok_{pref}total'] = a['totAmt'] == sg(queda) and a['totName'] == Tt['left']
    R[f'info_{pref}10a'] = a['okh']
    R[f'ok_{pref}10a'] = bool(a['okh']) and a['okh']['t'] == Tt['okh'] and a['okh']['trasTotal'] and a['okh']['antesMover'] and a['okh']['enTuMes']
    # la quincena (B9): Primera y Segunda con el monto del modelo, «queda» y la frase
    Q = M.quincena(est, H, parts, filas_peso(app))
    primera = Q['q1p']   # 6ad.2 nota E: la Primera es q1' todos los días
    segunda = Q['q2p']
    R[f'info_{pref}quin'] = {'app': a['quin'], 'frase': a['qfrase'], 'modelo': Q and [Q['q1'], Q['qhp'], Q['move'], Q['short']]}
    # v7.95 · spec 6an: una sola cajita, la de hoy («Esta quincena · …», el número de q1' o q2' de hoy, «te falta» / «te queda»), sin rótulo encima ni frase debajo; la frase, en la hoja
    hoy_q = primera + min(0, segunda) if Q['h'] == 1 else queda   # spec 6bl.1, v7.113: del 16 al fin de mes la cajita es «Lo que te queda» (free − G, el mismo `queda` del modelo que compara el total); v7.95 · spec 6an.4.1 era segunda + mín(0, primera)   # spec 6an.5: del 1 al 15, q1' + mín(0, q2'); v7.95 · spec 6an.4.1 (Wilmer, 3 nov 14:29:15Z): del 16 en adelante arrastra lo que faltó en la primera
    R[f'ok_{pref}quin'] = (Q is not None and a['qeb'] is None and a['qph'] is None and a['quin'] == [
        f"{Tt['qn1'] if Q['h'] == 1 else Tt['qn2']} {sg(hoy_q)} {Tt['qfalta'] if hoy_q < 0 else Tt['qqueda']} ›"] and (
        (Q['move'] is not None and money(Q['move'], cur) in (a['qfrase'] or '')) or (Q['move'] is None and Q['short'] is None and not a['qfrase'])))
    # 20 nov (spec 6v8.45 punto 3, sin PRO): la fila «Presupuesto PRO · Activo» salió de Tu plata; antes se pedía que estuviera
    R[f'ok_{pref}filas'] = a['hand'] and not any(Tt['pro'] in d for d in a['doors']) and a['seal'] is None
    R[f'ok_{pref}recorrido'] = a['tour'] == 'pp_ct_mn1_b'
    R[f'ok_{pref}sin_desborde'] = a['ox'] <= 0
    # sin grupos guardados (B0). 6ad.2 y 6ad.3 (cambian 80-Q6 y B1d; antes «solo la puerta y nada se resta»): la tarjeta tiene el número
    # X = ess − Sg = ₡800,000 − ₡535,000 = ₡265,000, «te quedan de ₡800,000», la barra azul, «Lo que anotaste · ₡543,000 ›» y la puerta «Repartí…»;
    # G = máx(0, ₡535,000 − ₡800,000) + ₡8,000 = ₡8,000 resta de «Lo que te queda», «Por día» y «Tu mes» (la fila «Otros −₡8,000»)
    e0 = est_pro(G, q={'on': True, 'a': 700000}, debts=[T], budget=50000, payday=24, fund=FUND, lang=lang, salary=1650000)
    b0, app0 = await poner_y_leer(pg, e0)
    free0 = app0['parts']['free']
    m0 = M.bg(e0, H, app0['parts'])
    R[f'info_{pref}b0'] = {'card': b0['card'], 'queda': b0['queda'], 'modelo': {k: m0[k] for k in ('ok', 'card', 'M', 'X', 'Sg', 'O', 'G')}}
    R[f'ok_{pref}b0_tarjeta'] = (bool(b0['card']) and minus(b0['card']['title']) == minus(TX[lang]['bg_title'])
                                 and b0['card']['door'] is not None and TX[lang]['bg_start'] in b0['card']['door'] and not b0['card']['caj']
                                 and m0['ok'] is False and (m0['M'], m0['Sg'], m0['O'], m0['G']) == (800000, 535000, 8000, 8000)
                                 and b0['card']['big'] == sg(m0['X'])
                                 and b0['card']['money'] == TX[lang]['bg_of'].replace('{amount}', money(m0['M']))
                                 and b0['card']['bar'] is not None and abs(b0['card']['bar'] - round(min(1, m0['Sg'] / m0['M']) * 100, 1)) < .06
                                 and TX[lang]['bg_all_row'] in b0['card']['texto'] and money(m0['Sg'] + m0['O']) in b0['card']['texto'])
    R[f'ok_{pref}b0_pegar_debajo'] = b0['paste'] and b0['pasteTop'] >= b0['card']['bottom'] - 1
    q0 = M.queda(app0['parts'], m0['G'])
    R[f'ok_{pref}b0_resta_G_6ad'] = (b0['queda'] == money(q0, cur) and bool(b0['more']) and TX[lang]['bg_other'] in b0['more'] and ('−' + money(m0['G'])) in b0['more']
                                     and b0['other'] is None and b0['totAmt'] == sg(q0))
    R[f'ok_{pref}b0_por_dia'] = money(M.por_dia(app0['parts'], m0['G'], H, e0['payday']), cur) in b0['cajitas'][0]
    # la tele de la maqueta (B7): lo que sube G baja «Lo que te queda»; si pasa de free, «No alcanza por {G − free}» y «Por día» no sale (C5)
    e1 = est_pro(G + [gasto(9, '2026-10-20', 900000, 'otros')], q={'on': True, 'a': 700000}, debts=[T], budget=50000, payday=24, fund=FUND, lang=lang, salary=1650000, grp='auto')
    c1, app1 = await poner_y_leer(pg, e1)
    m1 = M.bg(e1, H, app1['parts'])
    free1 = app1['parts']['free']
    R[f'info_{pref}no_alcanza'] = {'queda': c1['queda'], 'eb': c1['qEb'], 'tot': c1['tot'], 'G': m1['G'], 'free': free1}
    R[f'ok_{pref}no_alcanza'] = (m1['G'] > free1 > 0 and c1['qEb'].lower() == c1['T']['short'].lower() and c1['queda'] == money(m1['G'] - free1, cur)
                                 and 'mnDay' not in c1['ids'] and c1['totAmt'] == money(m1['G'] - free1, cur) and c1['totName'] == c1['T']['short'])   # 80-Q1 con 4A (Wilmer 29 oct 08:14:42Z): con free − G < 0 el total dice «No alcanza por {G − free}» también con free ≥ 0 (antes «Lo que te queda −x»)
    # el plan en rojo (free < 0): el total dice «No alcanza por {G − free}» y la frase del ✓ va antes de «Qué podés mover ›» (6u.3, 70-Q1)
    # (con Comida ₡400,000 más: lo anotado en los grupos pasa de lo básico, X < 0 «te pasaste de {M}» y la barra grande queda en 100 %, B6)
    e2 = est_pro(G + [gasto(8, '2026-10-05', 400000, 'comida')], q={'on': True, 'a': 700000}, debts=[T], budget=50000, payday=24, fund=FUND, lang=lang, salary=700000, grp='auto')
    c2, app2 = await poner_y_leer(pg, e2)
    m2_ = M.bg(e2, H, app2['parts'])
    R[f'ok_{pref}rojo_X_negativo'] = m2_['X'] < 0 and m2_['Sg'] > m2_['M']
    comprobar_tarjeta(c2, app2, e2, lang, R, pref + 'rojo_')
    m2 = M.bg(e2, H, app2['parts'])
    f2 = app2['parts']['free']
    R[f'info_{pref}plan_rojo'] = {'free': f2, 'G': m2['G'], 'tot': c2['tot'], 'ok': c2['okh']}
    R[f'ok_{pref}plan_rojo'] = (f2 < 0 and c2['totName'] == c2['T']['short'] and c2['totAmt'] == money(m2['G'] - f2, cur) and c2['mover']
                                and bool(c2['okh']) and c2['okh']['antesMover'] and c2['okh']['trasTotal'])
    # PRO apagado: la fila con la etiqueta de 44 (6ad.5: «PRO · Presupuesto por grupo ›»). 6ad.1, 6ad.3 y 6ad.7 (antes: nada más del PRO, sin tarjeta,
    # sin resta, sin quincena, sin la frase del ✓ y el consejo ct_mn1_b): hay tarjeta de un número (sin cajitas ni puerta), «Pegar lo del banco»,
    # «Anotar a mano ›», la quincena, la frase del ✓ y la fila −{G}; G = ₡8,000 (lo de «Otros»; Sg = ₡535,000 no pasa de ₡800,000); el consejo
    # del recorrido es pp_ct_mn1_b (depende de que haya tarjeta, no del PRO)
    await poner_y_leer(pg, est)
    await pg.evaluate("()=>{S.pro.on=false;save();render();}"); await pg.wait_for_timeout(500)
    o = await pg.evaluate(LEE)
    eo = json.loads(json.dumps(est)); eo['pro']['on'] = False
    mo = M.bg(eo, H, parts)
    qo = M.queda(parts, mo['G'])
    Qo = M.quincena(eo, H, parts, filas_peso(app))
    R[f'info_{pref}apagado'] = {'cajitas': o['cajitas'], 'doors': o['doors'], 'seal': o['seal'], 'card': o['card'], 'more': o['more'], 'quin': o['quin'],
                                'modelo': {k: mo[k] for k in ('ok', 'on', 'card', 'M', 'X', 'Sg', 'O', 'G')}}
    hoy_o = Qo['q1p'] + min(0, Qo['q2p']) if Qo and Qo['h'] == 1 else qo if Qo else None   # spec 6bl.1, v7.113: del 16 al fin de mes es «Lo que te queda» (qo del modelo); antes q2' + mín(0, q1')   # spec 6an.5: del 1 al 15, q1' + mín(0, q2'); v7.95 · spec 6an: una sola cajita, la de hoy; 6an.4.1: del 16 en adelante, q2' + mín(0, q1')
    quin_o = Qo is not None and o['quin'] == [f"{Tt['qn1'] if Qo['h'] == 1 else Tt['qn2']} {sg(hoy_o)} {Tt['qfalta'] if hoy_o < 0 else Tt['qqueda']} ›"]
    R[f'ok_{pref}apagado'] = (o['seal'] == [44, 44] and any(d == f"{Tt['tag']} {Tt['row']} ›" for d in o['doors']) and o['paste']
                              and mo['ok'] is False and mo['on'] is False and mo['card'] is True and mo['G'] == 8000
                              and o['card'] is not None and not o['card']['caj'] and o['card']['door'] is None and o['card']['big'] == sg(mo['X'])
                              and bool(o['more']) and ('−' + money(mo['G'])) in o['more'] and o['other'] is None and quin_o
                              and o['okh'] is not None and o['hand'] and o['ids'][0] == 'mnDay'
                              and o['queda'] == money(qo, cur) and money(M.por_dia(parts, mo['G'], H, est['payday']), cur) in o['cajitas'][0]
                              and o['tour'] == 'pp_ct_mn1_b')
    # R13 / B1b: sin lo básico, nada del PRO (20 nov, spec 6v8.45 punto 3: antes quedaba solo la fila «Presupuesto PRO · Activo», que salió)
    await pg.evaluate("()=>{S.pro.on=true;S.essentials=0;save();render();}"); await pg.wait_for_timeout(500)
    z = await pg.evaluate(LEE)
    R[f'info_{pref}r13'] = z['doors']
    R[f'ok_{pref}r13'] = (not z['paste'] and z['card'] is None and z['more'] is None and not z['quin'] and not z['hand'] and 'mnWeek' not in z['ids']
                          and not any(Tt['pro'] in d for d in z['doors']))
    await ctx.close()
    # K226 (Revisión, revision/2026-11-30-k198-high/INFORME.md punto 1): un día entre el 1 y el 15. Con el reloj del 20 oct la cajita de hoy es
    # «Lo que te queda» y m46 (q1 en vez de q1' del 1 al 15) no se ve. El 10 oct, con ₡8,000 en «Otros» el 8 oct (G1 > 0, así q1' ≠ q1),
    # la cajita «Esta quincena · del 1 al 15» tiene que decir q1' + mín(0, q2') (spec 6an.5, 6bl.1; 6ad.2 nota E).
    ctx1, pg1, errs1 = await nueva(W, 844, reloj=reloj_de(H15))
    e15 = est_pro(G15, q={'on': True, 'a': 700000}, debts=[T], budget=50000, payday=24, fund=FUND, lang=lang, salary=1650000, grp='auto')
    await poner(pg1, e15)
    a15, app15 = await poner_y_leer(pg1, e15)
    T15 = a15['T']
    Q15 = M.quincena(e15, H15, app15['parts'], filas_peso(app15))
    hoy15 = Q15['q1p'] + min(0, Q15['q2p']) if Q15 else None
    R[f'info_{pref}quin_1a15'] = {'app': a15['quin'], 'modelo': Q15 and {k: Q15[k] for k in ('h', 'q1', 'q1p', 'q2p')}}
    R[f'ok_{pref}quin_1a15'] = (Q15 is not None and Q15['h'] == 1 and abs(Q15['q1p'] - Q15['q1']) > .5 and a15['qeb'] is None
                                and len(a15['quin']) == 1 and a15['quin'][0].lower().startswith(T15['qn1'].lower())
                                and f" {sg(hoy15)} " in a15['quin'][0] and (T15['qfalta'] if hoy15 < 0 else T15['qqueda']) in a15['quin'][0])
    # el rótulo se compara sin mayúsculas: desde la fila 35 la app lo escribe en mayúsculas (por eso *_quin es VIEJA por regla, LEEME «Pieza C»); aquí cuenta el número
    await ctx1.close()
    return errs + errs1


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
