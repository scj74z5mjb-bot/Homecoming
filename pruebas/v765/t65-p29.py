"""t65-p29 · spec 6n.7 a–c (P29; L32 6b; 8f 14 A; maqueta O, l. 878 y 893): «Qué podés mover ›» cuando no alcanza.

6n.7 d (que se vaya el consejo corto r_short_b de arriba, #mnShortTip) es [aparte] de 6l T6 y espera: aquí solo se informa si sigue.

Qué mide, en español y en inglés, a 320 y 390 px:
  - sin alcanzar (lo que te llega 500,000; lo que te queda da −37,500: «No alcanza por»): en «Tu mes», debajo del total (#mnTot), una fila
    tocable «Qué podés mover ›» (mv_h + «›»), dentro de la pantalla;
  - al tocarla abre una hoja titulada «Qué podés mover» con tres puertas, en este orden: «Bajar el ahorro al mes», «Bajar lo de más», «Revisar lo
    básico», y al final la frase «Si ni así alcanza, hablá con quien te prestó antes de atrasarte.» (mv_talk);
  - las tres salen siempre (65-Q9): también con el ahorro al mes en 0;
  - cada puerta abre lo suyo: la del ahorro, Ajustes en el campo del ahorro al mes (#sFund); la de lo de más, «Cuánto pago al mes» (#bAmt);
    la de lo básico, la hoja de lo básico (#eEss);
  - alcanzando (EST: te quedan ₡362,500): no hay fila.
Control: «No alcanza por» se ve con el estado corto y no con el normal.
Con la v7.64 falla: no hay fila.
Mutantes que tiene que agarrar: una puerta que abre otra hoja; la fila también cuando alcanza.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v765 import solo_este, EST, a_pestana, esperar, js, t, cerrar_hoja, texto_hoja, titulo_hoja  # noqa: E402

TX = {'es': {'mv_h': 'Qué podés mover', 'mv_fund': 'Bajar el ahorro al mes', 'mv_budget': 'Bajar lo de más', 'mv_ess': 'Revisar lo básico',
             'mv_talk': 'Si ni así alcanza, hablá con quien te prestó antes de atrasarte.'},
      'en': {'mv_h': 'What you can move', 'mv_fund': 'Lower monthly savings', 'mv_budget': 'Lower what you add on top', 'mv_ess': 'Review your essentials',
             'mv_talk': 'If it still falls short, talk to whoever lent you the money before you fall behind.'}}
FILA_JS = r"""
const L=arg;const tot=document.getElementById('mnTot');const els=busca(view(),L,'empieza');const f=els.map(e=>botonDe(e)||e)[0]||null;
if(!f)return {fila:null,tot:tot?R(tot):null};const r=f.getBoundingClientRect();
return {fila:R(f),es_boton:!!botonDe(els[0]),texto:n(f.textContent),tot:tot?R(tot):null,debajo:!!tot&&r.top>=tot.getBoundingClientRect().bottom-1,
  dentro:r.left>=-0.5&&r.right<=innerWidth+0.5,flecha:n(f.textContent).endsWith('›')}"""
PUERTAS_JS = r"""
const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return null;const B=[...s.querySelectorAll('button,[role=button]')].filter(vis);
return B.map(b=>n(b.textContent).replace(/›/g,'').trim()).filter(x=>x)"""


async def abrir_mover(pg, lang):
    await a_pestana(pg, 'savings')
    loc = None
    ok = await pg.evaluate(js("const els=busca(view(),arg,'empieza');const b=els.map(e=>botonDe(e)).find(x=>x);if(!b)return false;b.setAttribute('data-t65','1');return true"), TX[lang]['mv_h'])
    if not ok:
        return False
    loc = pg.locator('[data-t65="1"]').first
    await loc.scroll_into_view_if_needed(); await loc.click(); await esperar(pg, 700)
    return True


async def caso(nueva):
    R = {}
    for lang in ('es', 'en'):
        for W, H in ((320, 568), (390, 844)):
            k = f'{lang}_{W}'
            for fondo in ('con_ahorro', 'ahorro_0'):
                est = EST(lang=lang, salary=500000)
                if fondo == 'ahorro_0':
                    est['fund'] = dict(est['fund'], monthly=0)
                kk = f'{k}_{fondo}'
                ctx, pg, errs = await nueva(W, H, est=est)
                await a_pestana(pg, 'savings')
                corto = await t(pg, 'mn_short')
                R[f'ok_control_{kk}_no_alcanza'] = await pg.evaluate(js("return busca(view(),arg,'igual').length>0"), corto)
                f = await pg.evaluate(js(FILA_JS), TX[lang]['mv_h'])
                R[f'info_{kk}_fila'] = f
                R[f'ok_{kk}_fila_debajo_del_total'] = bool(f.get('fila')) and f['es_boton'] and f['debajo'] and f['dentro'] and f['flecha']
                R[f'info_{kk}_consejo_corto_sigue'] = await pg.evaluate("()=>!!document.getElementById('mnShortTip')")
                abre = await abrir_mover(pg, lang)
                R[f'ok_{kk}_la_fila_abre_la_hoja'] = abre and await pg.evaluate("()=>document.getElementById('sheet').classList.contains('open')")
                if abre:
                    R[f'info_{kk}_hoja'] = await texto_hoja(pg)
                    R[f'ok_{kk}_titulo'] = await titulo_hoja(pg) == TX[lang]['mv_h']
                    p = await pg.evaluate(js(PUERTAS_JS))
                    R[f'info_{kk}_puertas'] = p
                    tres = [TX[lang]['mv_fund'], TX[lang]['mv_budget'], TX[lang]['mv_ess']]
                    R[f'ok_{kk}_tres_puertas_en_orden'] = bool(p) and [x for x in p if x in tres] == tres
                    R[f'ok_{kk}_frase_final'] = (await texto_hoja(pg)).endswith(TX[lang]['mv_talk'])
                    if W == 390 and fondo == 'con_ahorro':
                        for puerta, campo in (('mv_fund', 'sFund'), ('mv_budget', 'bAmt'), ('mv_ess', 'eEss')):
                            await cerrar_hoja(pg)
                            await abrir_mover(pg, lang)
                            await pg.evaluate(js("const s=document.getElementById('sheet');const b=[...s.querySelectorAll('button')].find(x=>vis(x)&&n(x.textContent).replace(/›/g,'').trim()===arg);if(b)b.setAttribute('data-t65p','1')"), TX[lang][puerta])
                            if await pg.locator('[data-t65p="1"]').count():
                                await pg.locator('[data-t65p="1"]').first.click(); await esperar(pg, 800)
                            otros = [c for c in ('sFund', 'bAmt', 'eEss') if c != campo]
                            vis = await pg.evaluate("([c,o])=>{const v=id=>{const e=document.getElementById(id);if(!e)return false;const r=e.getBoundingClientRect();return r.width>0&&r.height>0};return {este:v(c),otros:o.filter(v)}}", [campo, otros])
                            R[f'info_{kk}_{puerta}'] = vis
                            R[f'ok_{kk}_{puerta}_abre_{campo}'] = vis['este'] and not vis['otros']
                R[f'errores_{kk}'] = errs; await ctx.close()
        # alcanzando: no hay fila
        ctx, pg, errs = await nueva(390, 844, est=EST(lang=lang))
        await a_pestana(pg, 'savings')
        R[f'ok_control_{lang}_alcanza'] = await pg.evaluate(js("return busca(view(),arg,'igual').length>0"), await t(pg, 'mn_left_eb'))
        f = await pg.evaluate(js(FILA_JS), TX[lang]['mv_h'])
        R[f'ok_{lang}_alcanza_sin_fila'] = not f.get('fila')
        R[f'errores_{lang}_alcanza'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('t65-p29', caso)
