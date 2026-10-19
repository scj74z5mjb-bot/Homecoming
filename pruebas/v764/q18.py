"""q18 · L32 7c-a y 7c-b (8f 8 B; C31; Q13, Q14): el aguinaldo pasa a la hoja «Lo que te llega al mes» (f_salary), y el paso «Tu aguinaldo» de Hoy
abre esa hoja con el foco en su campo.

Qué mide (390 y 320 en español, 375 y 440×956 en inglés, 390 de noche):
  - Ajustes › «Lo que te llega al mes» abre la hoja (título f_salary) y, de arriba abajo: el campo del ingreso, sal_hint, una raya, «Tu aguinaldo»
    (agui_t), agui_sub, el campo del aguinaldo (el de la etiqueta agui_amount) y, con monto, la sugerencia agui_plan;
  - la hoja no trae el arte de las alas (el dibujo que la v7.63 usa en la tarjeta del aguinaldo, art('wings'));
  - la sugerencia es la misma que la v7.63 con los mismos datos. Se escribe aquí la de la v7.63 (corrida el 19 oct sobre d36e0d2, Tu plata) y mi
    modelo del spec (8f 8: «la cuenta no cambia»: a tu ahorro lo menor entre lo que falta para 3 meses de lo básico y la mitad; a la deuda que
    toca lo menor entre su saldo y el 70 % del resto; lo demás para vos), y las dos coinciden:
      A: ₡500,000 con ₡150,000 ahorrados → ₡250,000 / ₡150,000 a Visa / ₡100,000 · B: ₡1,000,000 con ₡1,100,000 → ₡100,000 / ₡150,000 / ₡750,000;
  - escribir otro monto y salir del campo lo guarda sin tocar «Guardar» (el estado guardado cambia) y la hoja muestra la sugerencia nueva;
  - «Atrás» (ob_back) después de eso cierra la hoja sin preguntar, y el monto queda guardado;
  - en noviembre (reloj: 10 nov 2026), sin aguinaldo, el paso «Tu aguinaldo» (st_agui_t) de Hoy abre esa hoja con el foco en el campo del aguinaldo.
Control: la hoja de f_salary abre con su campo y sal_hint; el paso «Tu aguinaldo» está en Hoy en noviembre; el modelo da lo mismo que la v7.63
(assert al cargar el archivo).
Con la v7.63 falla: la hoja de f_salary no trae el aguinaldo, y el paso lleva a Tu plata. «sin_las_alas» pasa en la v7.63 porque la hoja no tiene
nada del aguinaldo; una maqueta con las alas en la hoja la hace fallar.

Supuestos: «la deuda que toca» es Visa en EST con los dos caminos (es la de menor saldo y la de tasa más alta), así que el modelo no depende del
camino; la raya es un <hr>, un elemento de 3 px o menos de alto y de la mitad del ancho o más, o el borde de arriba del bloque del aguinaldo,
entre sal_hint y agui_t; el foco se lee en document.activeElement después de 800 ms.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import (EST, abierta, a_pestana, abrir_ajustes, cerrar_hoja, confirmacion_abierta, esperar, estado_app, js, money, solo_este, t,  # noqa: E402
                   texto_hoja, titulo_hoja, tocar_marcado)

V763 = {('es', 'A'): 'Con ₡500,000, te sugiero: ₡250,000 a tu ahorro, ₡150,000 a Visa, y ₡100,000 para vos. Diciembre también es para vivir.',
        ('es', 'B'): 'Con ₡1,000,000, te sugiero: ₡100,000 a tu ahorro, ₡150,000 a Visa, y ₡750,000 para vos. Diciembre también es para vivir.',
        ('en', 'A'): 'With ₡500,000, I suggest: ₡250,000 to your savings, ₡150,000 to Visa, and ₡100,000 for you. December is for living too.',
        ('en', 'B'): 'With ₡1,000,000, I suggest: ₡100,000 to your savings, ₡150,000 to Visa, and ₡750,000 for you. December is for living too.'}
FONDO_B = {'balance': 1100000, 'monthly': 20000, 'log': [{'id': 'f1', 'date': '2026-09-10', 'amount': 1100000}]}


def sugerencia(est, ag):
    r = lambda x: math.floor(x + 0.5)
    e, f = est['essentials'], est['fund']['balance']
    vivas = [d for d in est['debts'] if d['balance'] > .005 and d['type'] != 'cuotas']
    bola, ava = min(vivas, key=lambda d: d['balance']), max(vivas, key=lambda d: d['apr'])
    assert bola['id'] == ava['id']
    fondo = min(max(0, 3 * e - f), r(ag * .5))
    deuda = min(bola['balance'], r((ag - fondo) * .7))
    return {'amount': money(ag), 'fund': money(fondo), 'debt': money(deuda), 'name': bola['name'], 'you': money(ag - fondo - deuda)}


_PL = {'es': 'Con {amount}, te sugiero: {fund} a tu ahorro, {debt} a {name}, y {you} para vos. Diciembre también es para vivir.',
       'en': 'With {amount}, I suggest: {fund} to your savings, {debt} to {name}, and {you} for you. December is for living too.'}
for (_l, _c), _v in V763.items():
    _e = EST(fund=FONDO_B) if _c == 'B' else EST()
    assert _PL[_l].format(**sugerencia(_e, 1000000 if _c == 'B' else 500000)) == _v, (_l, _c)

HOJA_JS = r"""
const [hint,aT,aS,aL,plan]=arg;const S_=document.getElementById('sheet');if(!S_||!S_.classList.contains('open'))return null;const W=S_.getBoundingClientRect().width;
const uno=k=>{const L=busca(S_,k,'igual');return L[0]||null};const h=uno(hint),at=uno(aT),as=uno(aS),al=uno(aL);
let ai=null;if(al){ai=al.htmlFor?document.getElementById(al.htmlFor):null;if(!ai){const ins=[...S_.querySelectorAll('input')];ai=ins.find(i=>al.compareDocumentPosition(i)&Node.DOCUMENT_POSITION_FOLLOWING)||null}}
const ins=[...S_.querySelectorAll('input')].filter(vis);const sal=ins.find(i=>i!==ai&&h&&(h.compareDocumentPosition(i)&Node.DOCUMENT_POSITION_PRECEDING))||null;
const pl=plan?(busca(S_,plan,'igual')[0]||busca(S_,plan,'contiene')[0]||null):null;
let raya=false;if(h&&at){const y0=h.getBoundingClientRect().bottom-1,y1=at.getBoundingClientRect().top+1;
  for(const x of S_.querySelectorAll('*')){const r=x.getBoundingClientRect();if(r.top<y0||r.top>y1)continue;
    if(x.tagName==='HR'){raya=true;break}if(r.height<=3&&r.width>=.5*W&&r.width>0&&(conFondo(x)||conBorde(x)||parseFloat(getComputedStyle(x).borderTopWidth)>0)){raya=true;break}
    if(x.contains(at)&&!x.contains(h)&&parseFloat(getComputedStyle(x).borderTopWidth)>0&&getComputedStyle(x).borderTopStyle!=='none'){raya=true;break}}}
let alas=null;try{const d=document.createElement('div');d.innerHTML=art('wings');const i=d.querySelector('img,image');const src=i?(i.getAttribute('src')||i.getAttribute('href')||''):'';
  if(src)alas=[...S_.querySelectorAll('img,image')].some(x=>(x.getAttribute('src')||x.getAttribute('href')||'').slice(0,400)===src.slice(0,400))}catch(e){alas=null}
if(ai)ai.setAttribute('data-q18','agui');
const top=e=>e?Math.round(e.getBoundingClientRect().top*10)/10:null;
return {sal:top(sal),hint:top(h),raya,aT:top(at),aS:top(as),ai:top(ai),plan:top(pl),alas,foco_en_agui:!!ai&&document.activeElement===ai,foco:document.activeElement&&(document.activeElement.id||document.activeElement.tagName)}"""


async def hoja_salario(pg):
    await abrir_ajustes(pg)
    return await tocar_marcado(pg, "const L=busca(view(),arg,'empieza');for(const e of L){const b=botonDe(e);if(b)return b}return null", await t(pg, 'f_salary'))


async def leer(pg, plan):
    return await pg.evaluate(js(HOJA_JS), [await t(pg, 'sal_hint'), await t(pg, 'agui_t'), await t(pg, 'agui_sub'), await t(pg, 'agui_amount'), plan])


async def caso(nueva):
    R = {}
    for W, H, lang, tema in ((390, 844, 'es', 'light'), (390, 844, 'es', 'dark'), (320, 568, 'es', 'light'), (375, 667, 'en', 'light'), (440, 956, 'en', 'light')):
        for c, extra in (('A', {}), ('B', {'fund': FONDO_B})):
            if c == 'B' and (W, tema) != (390, 'light'):
                continue
            k = f'{W}_{lang}_{tema}_{c}'
            ag = 500000 if c == 'A' else 1000000
            est = EST(lang=lang, theme=tema, aguinaldo=ag, aguiYear=2026, **extra)
            ctx, pg, errs = await nueva(W=W, H=H, est=est)
            ok = await hoja_salario(pg)
            R[f'ok_control_{k}_abre_f_salary'] = ok and await abierta(pg) and await titulo_hoja(pg) == await t(pg, 'f_salary')
            d = await leer(pg, V763[(lang, c)])
            R[f'info_{k}'] = d
            d = d or {}
            R[f'ok_control_{k}_campo_y_sal_hint'] = d.get('sal') is not None and d.get('hint') is not None
            orden = [d.get(x) for x in ('sal', 'hint', 'aT', 'aS', 'ai', 'plan')]
            R[f'ok_{k}_esta_el_aguinaldo'] = all(x is not None for x in orden[2:5])
            R[f'ok_{k}_raya_entre_el_ingreso_y_el_aguinaldo'] = bool(d.get('raya'))
            R[f'ok_{k}_en_orden'] = all(x is not None for x in orden) and all(a < b for a, b in zip(orden, orden[1:]))
            R[f'ok_{k}_misma_sugerencia_que_la_v763'] = d.get('plan') is not None
            R[f'ok_{k}_sin_las_alas'] = d.get('alas') is False
            R[f'info_{k}_texto'] = (await texto_hoja(pg))[:400]
            if c == 'A' and d.get('ai') is not None:
                # otro monto: se guarda al salir del campo
                nuevo = 1000000
                await pg.fill('#sheet [data-q18=agui]', '1,000,000')
                await pg.locator('#sheet [data-q18=agui]').press('Tab'); await esperar(pg, 700)
                st = await estado_app(pg)
                R[f'ok_{k}_se_guarda_al_salir_del_campo'] = bool(st) and round(st.get('aguinaldo') or 0) == nuevo
                esp = (await t(pg, 'agui_plan', **sugerencia(EST(**{x: est[x] for x in ('debts', 'essentials')}, fund=est['fund']), nuevo)))
                R[f'info_{k}_sugerencia_nueva'] = esp
                R[f'ok_{k}_sugerencia_nueva_en_la_hoja'] = await abierta(pg) and esp in (await texto_hoja(pg))
                atras = await t(pg, 'ob_back')
                await tocar_marcado(pg, "const L=busca(document.getElementById('sheet'),arg,'igual').map(e=>botonDe(e)||e).filter(vis);return L[L.length-1]||null", atras, espera=650)
                st = await estado_app(pg)
                R[f'ok_{k}_atras_sin_preguntar'] = not await confirmacion_abierta(pg) and not await abierta(pg)
                R[f'ok_{k}_queda_guardado'] = bool(st) and round(st.get('aguinaldo') or 0) == nuevo
            await cerrar_hoja(pg)
            R[f'errores_{k}'] = errs; await ctx.close()
        # el paso «Tu aguinaldo» de Hoy, en noviembre
        k = f'{W}_{lang}_{tema}_paso'
        ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang, theme=tema), reloj='2026-11-10T10:00:00-06:00')
        await a_pestana(pg, 'today')
        paso = await t(pg, 'st_agui_t')
        hay = await pg.evaluate(js("return busca(view(),arg,'empieza').some(e=>botonDe(e))"), paso)
        R[f'ok_control_{k}_esta_el_paso'] = hay
        if hay:
            await tocar_marcado(pg, "const L=busca(view(),arg,'empieza');for(const e of L){const b=botonDe(e);if(b)return b}return null", paso, espera=900)
            tit = await titulo_hoja(pg)
            d = await leer(pg, None)
            R[f'info_{k}'] = {'titulo': tit, 'hoja': d}
            R[f'ok_{k}_abre_la_hoja_del_ingreso'] = await abierta(pg) and tit == await t(pg, 'f_salary')
            R[f'ok_{k}_foco_en_el_aguinaldo'] = bool(d and d.get('foco_en_agui'))
        await cerrar_hoja(pg)
        R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q18', caso)
