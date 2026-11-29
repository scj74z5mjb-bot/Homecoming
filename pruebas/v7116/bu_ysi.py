"""bu_ysi.py · v7.116, spec 6bu.21, 6bu.22 y 6bu.23 (b2-8, b2-9, b2-10): ¿Y si…? sin monto pide el monto, «Me entra más» de 1% a 100%,
y «Gasto sorpresa» culpa al gasto. Usa assert.

Regla 12: lo escribió un agente que NO escribió el spec ni escribe el código, desde 6bu.21 a 6bu.23. Reloj fijo: 13 nov 2026, 10:00 de Costa Rica.
La hoja se abre con shWhatIf('extra'|'raise'|'surprise'); el campo es #wAmt y el resultado #wRes; «sin cajitas» = ningún .wi-caj en #wRes.

Casos (SOLO=caso):
 Fallan con la v7.115:
  y21_vacio        borrar el campo en «Pongo un pago extra» y en «Gasto sorpresa» → #wRes dice exactamente `wi_amt_hint`, sin cajitas; en ES y EN.
  y21_cero         «0» y «0,50» → lo mismo.
  y21_pegar        pegar «150 mil» sobre «300,000» → el campo sigue en «300,000» y #wRes dice `num_bad`.
  y22_decimales    salario ₡1,450,000: «12,125» y «12.125» → #wRes trae money(1450000×12.125÷100) y no ₡175,812,500.
  y22_fuera        «150», «100.5», «0», «0,5», vacío, «-5», «1.000,5» y «diez» → #wRes dice exactamente `wi_raise_hint`, sin cajitas.
  y23_nunca        con el plan que termina (comprobado en la página: plan().ok y simulate con oneTime ₡50,000,000 da ok falso), ₡50,000,000 de
                   gasto sorpresa → #wRes dice exactamente `wi_surprise_never` (la v7.115: `wi_no_plan`); en ES y EN.
 Controles (pasan con la v7.115 y con la v7.116):
  y21_iguales      «1» y «300,000» en «Pongo un pago extra» dan el mismo #wRes que la v7.115.            Mutante: el monto ÷ 10.
  y21_corto        con el pago por debajo de los mínimos sale `wi_short`, también con el campo vacío.  Mutante: wi_short solo con monto.
  y21_S_igual      S no cambia (JSON igual antes y después de usar la hoja).                           Mutante: la hoja guarda S.budget.
  y21_320          a 320 px, con el campo vacío, nada se sale (scrollWidth ≤ ancho).                    Mutante: #wRes con 400 px de ancho.
  y22_iguales      «1», «10», «12,5», «12.5», «10 %» y «100» → #wRes igual que la v7.115.               Mutante: 100 fuera del rango.
  y23_iguales      un gasto con el que el plan termina (₡1,000,000), un plan que ya no termina (wi_no_plan sigue) y un ahorro que cubre el
                   gasto → #wRes igual que la v7.115.                                                  Mutante: wi_no_plan cambiado por otro texto.

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/bu_ysi.py   (APPDIR=copia; V115=carpeta)
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402
import _campos as K  # noqa: E402

# Revisión 23 nov (informe 2026-11-23-p038-p141, igual3.py): además de las palabras, cada rótulo con su cifra («rótulo | cifra | línea»)
RES = r"""()=>{const r=document.getElementById('wRes');if(!r)return null;
const vis=e=>e.getClientRects().length>0, tx=e=>e?e.textContent.replace(/\s+/g,' ').trim():'', PS='.cajita,.ys-g,.runway';
const pares=[...r.querySelectorAll(PS)].filter(vis).map(e=>{const sub=e.querySelector('.sub,.ys-s,.mx-sub');
 const lab=e.querySelector('.eyebrow')||e.querySelector(':scope>span'); let l=tx(lab); if(sub&&lab&&lab.contains(sub)) l=l.replace(tx(sub),'').trim();
 return [l,tx(e.querySelector('.num,.ys-n,:scope>strong')),tx(sub)].join(' | ')});
const w=document.createTreeWalker(r,NodeFilter.SHOW_TEXT),f=[];let n;
while(n=w.nextNode()){const el=n.parentElement;if(el&&vis(el)&&!el.closest(PS))f.push(n.nodeValue)}
return {t:r.innerText,caj:r.querySelectorAll('.wi-caj,.cajita').length,pares:pares,fuera:f.join(' ')}}"""


def foto(**k):   # 6bu.23: el plan termina con ₡520,000 (lo comprueba la página)
    e = C.estado([C.deuda('p', 'Préstamo del banco', 'loan', 6000000, 215000, 20, apr=18), C.deuda('r', 'Tarjeta Roja', 'card', 1500000, 90500, 5, apr=30)],
                 budget=520000, salary=1450000, essentials=400000)
    e.update(k)
    return e


async def hoja(pg, k, valor=None):
    await K.ev(pg, f"()=>{{closeSheet(true);shWhatIf('{k}')}}", 600)
    if valor is not None:
        await pg.fill('#wAmt', valor); await C.esperar(pg, 400)
    r = await pg.evaluate(RES)
    return {'t': C.norm(r['t']), 'caj': r['caj'], 'pares': sorted(C.norm(x) for x in r['pares']), 'fuera': C.norm(r['fuera'])} if r else None


def igual(a, v):
    """v8 · fila 33 («¿Y si…?» «Deslizar y ver», Wil): la respuesta va arriba y las cajitas se ordenan según el alto, así que el orden de #wRes no es el de
    la v7.115. Igual = el mismo número de cajitas y las mismas palabras y cifras, cada una las mismas veces, sin importar el orden."""
    # 6v8.94 (B090, Wil 29 nov 05:55:37Z, «Queda en cero»): la v8 dice «queda en cero» / «Quedan en cero» donde la v7.115 dice
    # «queda pagada» / «Quedan pagadas»; ninguna cifra cambia. El texto de la app se pasa a las palabras de la v7.115 (K175, 29 nov).
    if a:
        b090 = lambda t: t.replace('queda en cero', 'queda pagada').replace('Quedan en cero', 'Quedan pagadas')
        a = dict(a, t=b090(a['t']), fuera=b090(a['fuera']))
    palabras = bool(a) and bool(v) and a['caj'] == v['caj'] and sorted(a['t'].split()) == sorted(v['t'].split())
    # igual3 (Revisión, 23 nov): las mismas parejas rótulo|cifra|línea sin importar el orden, y el texto de afuera igual y en orden;
    # sin esto una cifra en el rótulo equivocado pasaba (mutante m1 de Revisión, abdb918e)
    pares = palabras and a['caj'] == v['caj'] and bool(a['pares']) == bool(v['pares']) and a['pares'] == v['pares'] and a['fuera'] == v['fuera']
    return palabras and pares


async def c_vacio(b):
    R = {}
    for lang in ('es', 'en'):
        ctx, pg, errs = await C.abrir(b, K.base(), lang=lang)
        for k in ('extra', 'surprise'):
            r = await hoja(pg, k, '')
            C.ok(R, f'{lang}_{k}_vacio_dice_wi_amt_hint', r and r['t'] == C.tx('wi_amt_hint', lang), r)
            C.ok(R, f'{lang}_{k}_vacio_sin_cajitas', r and r['caj'] == 0, r)
        R['errores_' + lang] = errs; await ctx.close()
    return R


async def c_cero(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, K.base())
    for k in ('extra', 'surprise'):
        for x in ('0', '0,50'):
            r = await hoja(pg, k, x)
            C.ok(R, f'{k}_{x}_dice_wi_amt_hint_sin_cajitas', r and r['t'] == C.tx('wi_amt_hint') and r['caj'] == 0, r)
    R['errores'] = errs; await ctx.close()
    return R


async def c_pegar(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, K.base())
    await hoja(pg, 'extra')
    v0 = await C.valor(pg, '#wAmt')
    v = await C.pegar(pg, '#wAmt', '150 mil', todo=True); await C.esperar(pg, 400)
    r = await pg.evaluate(RES)
    C.ok(R, 'el_campo_sigue_en_300000', v == '300,000' and v0 == '300,000', {'antes': v0, 'despues': v})
    C.ok(R, 'wRes_dice_num_bad', r and C.tx('num_bad') in C.norm(r['t']), r)
    R['errores'] = errs; await ctx.close()
    return R


async def comparar(b, est, pasos, lang='es'):
    """pasos: [(k, valor)] → {(k, valor): (app, v115)}"""
    out = {}
    for quien, carpeta in (('app', C.APPDIR), ('v115', C.v115())):
        ctx, pg, errs = await C.abrir(b, est, lang=lang, carpeta=carpeta)
        for k, x in pasos:
            out.setdefault((k, x), {})[quien] = await hoja(pg, k, x)
        out.setdefault('errores', {})[quien] = errs
        await ctx.close()
    return out


async def c_iguales(b):
    R = {}
    o = await comparar(b, K.base(), [('extra', '1'), ('extra', '300,000')])
    for (k, x) in [('extra', '1'), ('extra', '300,000')]:
        C.ok(R, f'control_{k}_{x}_igual_a_la_v7115', igual(o[(k, x)]['app'], o[(k, x)]['v115']), o[(k, x)])
    return R


async def c_corto(b):
    R = {}
    e = K.base()
    e['budget'] = 200000   # mínimos ₡315,000
    ctx, pg, errs = await C.abrir(b, e)
    corto = C.norm(await pg.evaluate("()=>{const d=document.createElement('div');d.innerHTML=t('wi_short',{gap:money(mins()-S.budget)});return d.innerText}"))
    for x in ('', '300,000'):
        r = await hoja(pg, 'extra', x)
        C.ok(R, f'control_wi_short_con_{x or "vacio"}', r and corto in r['t'], {'wRes': r, 'wi_short': corto})
    R['errores'] = errs; await ctx.close()
    return R


async def c_s_igual(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, K.base())
    s0 = await pg.evaluate("()=>{const o=JSON.parse(JSON.stringify(S));delete o.bkAt;delete o.nudge;return JSON.stringify(o)}")
    for k, x in (('extra', ''), ('extra', '1'), ('raise', '150'), ('raise', '12,125'), ('surprise', '0'), ('surprise', '50,000,000')):
        await hoja(pg, k, x)
    await K.ev(pg, "()=>closeSheet(true)", 400)
    s1 = await pg.evaluate("()=>{const o=JSON.parse(JSON.stringify(S));delete o.bkAt;delete o.nudge;return JSON.stringify(o)}")
    C.ok(R, 'control_S_no_cambia', s0 == s1)
    R['errores'] = errs; await ctx.close()
    return R


async def c_320(b):
    R = {}
    for tema in ('light', 'dark'):
        ctx, pg, errs = await C.abrir(b, K.base(), W=320, H=700, tema=tema)
        await hoja(pg, 'extra', '')
        m = await pg.evaluate("()=>({sw:document.documentElement.scrollWidth,w:innerWidth,r:(()=>{const r=document.getElementById('wRes');if(!r)return null;const b=r.getBoundingClientRect();return [b.left,b.right]})()})")
        C.ok(R, f'control_{tema}_320_sin_desborde', m['sw'] <= m['w'] and m['r'] and m['r'][0] >= 0 and m['r'][1] <= m['w'] + .5, m)
        R['errores_' + tema] = errs; await ctx.close()
    return R


async def c_dec(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, foto())
    quiero = await pg.evaluate("()=>money(1450000*12.125/100)")
    R['info_quiero'] = quiero
    for x in ('12,125', '12.125'):
        r = await hoja(pg, 'raise', x)
        C.ok(R, f'{x}_mas_al_mes_{quiero}', r and quiero in r['t'] and '175,812,500' not in r['t'], r)
    R['errores'] = errs; await ctx.close()
    return R


async def c_fuera(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, foto())
    for x in ('150', '100.5', '0', '0,5', '', '-5', '1.000,5', 'diez'):
        r = await hoja(pg, 'raise', x)
        C.ok(R, f'{x or "vacio"}_dice_wi_raise_hint_sin_cajitas', r and r['t'] == C.tx('wi_raise_hint') and r['caj'] == 0, r)
    R['errores'] = errs; await ctx.close()
    return R


async def c_raise_iguales(b):
    R = {}
    xs = ['1', '10', '12,5', '12.5', '10 %', '100']
    o = await comparar(b, foto(), [('raise', x) for x in xs])
    for x in xs:
        C.ok(R, f'control_{x}_igual_a_la_v7115', igual(o[('raise', x)]['app'], o[('raise', x)]['v115']), o[('raise', x)])
    return R


PRE = "()=>{const P=plan(),G=simulate(S.debts,S.budget,S.method,{oneTime:-(%s-S.fund.balance)});return {P:P.ok,meses:P.months,G:G.ok}}"   # como la hoja: oneTime = −(gasto − ahorro)


async def c_nunca(b):
    R = {}
    for lang in ('es', 'en'):
        ctx, pg, errs = await C.abrir(b, foto(), lang=lang)
        pre = await pg.evaluate(PRE % '50000000')
        C.ok(R, f'{lang}_precondicion_el_plan_termina_y_con_el_gasto_no', pre['P'] is True and pre['G'] is False, pre)
        r = await hoja(pg, 'surprise', '50,000,000')
        C.ok(R, f'{lang}_dice_wi_surprise_never', r and r['t'] == C.tx('wi_surprise_never', lang), r)
        R['errores_' + lang] = errs; await ctx.close()
    return R


async def c_sorpresa_iguales(b):
    R = {}
    o = await comparar(b, foto(), [('surprise', '1,000,000')])
    C.ok(R, 'control_gasto_con_el_que_termina_igual', igual(o[('surprise', '1,000,000')]['app'], o[('surprise', '1,000,000')]['v115']), o[('surprise', '1,000,000')])
    no_termina = C.estado([C.deuda('g', 'Préstamo Grande', 'loan', 10000000, 100000, 20, apr=36)], budget=100000, salary=1450000, essentials=400000)
    o = await comparar(b, no_termina, [('surprise', '450,000')])
    ap = o[('surprise', '450,000')]
    C.ok(R, 'control_plan_que_no_termina_sigue_wi_no_plan', igual(ap['app'], ap['v115']) and C.norm(await _txt(b, 'wi_no_plan')) in ap['app']['t'], ap)
    o = await comparar(b, foto(fund={'balance': 1000000, 'monthly': 0}), [('surprise', '500,000')])
    C.ok(R, 'control_ahorro_que_cubre_igual', igual(o[('surprise', '500,000')]['app'], o[('surprise', '500,000')]['v115']), o[('surprise', '500,000')])
    return R


async def _txt(b, k):
    ctx, pg, errs = await C.abrir(b, None, carpeta=C.v115())
    s = await pg.evaluate(f"()=>{{const d=document.createElement('div');d.innerHTML=I18N.es.{k};return d.innerText}}")
    await ctx.close()
    return s


CASOS = [('y21_vacio', c_vacio), ('y21_cero', c_cero), ('y21_pegar', c_pegar), ('y22_decimales', c_dec), ('y22_fuera', c_fuera), ('y23_nunca', c_nunca),
         ('y21_iguales', c_iguales), ('y21_corto', c_corto), ('y21_S_igual', c_s_igual), ('y21_320', c_320), ('y22_iguales', c_raise_iguales),
         ('y23_iguales', c_sorpresa_iguales)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/bu_ysi.py (spec 6bu.21, 6bu.22 y 6bu.23)')
