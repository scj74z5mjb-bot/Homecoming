"""q06 · 6m.1 h (8f 3; W10; PM4; Q5): la línea de la tasa supuesta, debajo de las cajitas, solo con el 20 % de la bienvenida.

Qué mide (390 y 320 en español, 375 y 440×956 en inglés; de día, y a 390 de noche):
  - después de la bienvenida hecha con clics (deuda, pago, lo que te llega; la deuda queda al 20 % supuesto), Hoy dice
    apr_note con rate 20 («Supuse un 20 % de interés al año…»), una sola vez:
      · debajo de las cuatro cajitas (empieza después de que termina la de más abajo);
      · sin tarjeta: ningún antepasado dentro de la pantalla tiene fondo o borde con esquinas redondas;
      · letra gris: el color del texto es el de var(--muted) o var(--faint); letra de 14 px o más;
  - con «No la sé» (una deuda con aprUnknown, al tope legal 36,48) la línea no sale (ni con 20 ni con 36,48);
  - con la tasa escrita (EST) no sale.
v7.114 · spec 6bq.5b 2 (M2, Wilmer 11 nov 04:47:55Z): Hoy lleva 2 cajitas (eb_hours y eb_until); «Ahorro de emergencia» y «Se va primero» se
quitaron. «Debajo de las cajitas» es debajo de esas dos, y se pide que las otras dos no estén (con la v7.113 falla: están).
Control: la bienvenida terminó (Hoy dice «Tu próximo pago» o hay una deuda guardada al 20 %).
Con la v7.63 falla: la línea va dentro de la tarjeta de las horas (no hay cajitas), y con «No la sé» también sale (aprAssumed cuenta aprUnknown).

Supuestos (el spec no los fija):
  - «No la sé» se guarda como la guarda la v7.63 (aprUnknown: true y la tasa del tope); si la v7.64 lo guarda de otra forma, este estado no lo
    representa (decirlo al correrlo).
  - «Gris» = --muted o --faint (los dos tokens grises de la interfaz).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import EST, a_pestana, color_token, deuda, estado_app, js, mismo_color, solo_este, t  # noqa: E402
from _comun import bienvenida  # noqa: E402

LINEA_JS = r"""
const [txt,rots,quit]=arg;const L=busca(view(),txt,'igual');const cj=rots.map(r=>busca(view(),r,'empieza')[0]).filter(Boolean).map(e=>(botonDe(e)||e).getBoundingClientRect());
const quitadas=quit.filter(r=>busca(view(),r,'empieza').length>0);
if(!L.length)return {cuantas:0,cajitas:cj.length,quitadas};const e=L[0],r=e.getBoundingClientRect();
let enCaja=null;for(let x=e;x&&x.id!=='view';x=x.parentElement){const q=getComputedStyle(x);if((conFondo(x)||conBorde(x))&&parseFloat(q.borderTopLeftRadius)>=6){enCaja=x.tagName+'.'+x.className;break}}
return {cuantas:L.length,cajitas:cj.length,quitadas,top:r.top,abajo_de_cajitas:cj.length===rots.length?Math.max(...cj.map(q=>q.bottom)):null,en_caja:enCaja,color:getComputedStyle(e).color,letra:tamLetra(e)}"""


async def medir(pg, rate):
    rots = [await t(pg, k) for k in ('eb_hours', 'eb_until')]   # v7.114 · spec 6bq.5b 2: las dos cajitas que quedan
    quit = [await t(pg, k) for k in ('eb_fund', 'hoy_first')]   # las que se quitaron (v7.82 · spec 6w.7: la cuarta era «Se va primero»)
    return await pg.evaluate(js(LINEA_JS), [await t(pg, 'apr_note', rate=rate), rots, quit])


async def caso(nueva):
    R = {}
    for W, H, lang, tema in ((390, 844, 'es', 'light'), (390, 844, 'es', 'dark'), (320, 568, 'es', 'light'), (375, 667, 'en', 'light'), (440, 956, 'en', 'light')):
        k = f'{W}_{lang}_{tema}'
        ctx, pg, errs = await nueva(W=W, H=H, tema=tema, locale='es-CR' if lang == 'es' else 'en-US')
        await bienvenida(pg, debt='1500000', pay='60000', sal='900000', ingles=lang == 'en')
        await pg.evaluate("(th)=>{try{S.theme=th;save(true);applyTheme();render();}catch(e){}}", tema)
        await a_pestana(pg, 'today')
        est = await estado_app(pg)
        R[f'ok_control_{k}_bienvenida_al_20'] = bool(est and est.get('debts') and est['debts'][0].get('apr') == 20)
        d = await medir(pg, 20)
        R[f'info_{k}_bienvenida'] = d
        R[f'ok_{k}_sale_una_vez'] = d['cuantas'] == 1
        R[f'ok_{k}_debajo_de_las_cajitas'] = d['cuantas'] == 1 and d['abajo_de_cajitas'] is not None and d['top'] >= d['abajo_de_cajitas'] - 0.5
        R[f'ok_{k}_solo_las_dos_cajitas'] = d['cajitas'] == 2 and d['quitadas'] == []   # v7.114 · spec 6bq.5b 2
        R[f'ok_{k}_sin_tarjeta'] = d['cuantas'] == 1 and d['en_caja'] is None
        gris = [await color_token(pg, '--muted'), await color_token(pg, '--faint')]
        R[f'ok_{k}_letra_gris'] = d['cuantas'] == 1 and any(mismo_color(d['color'], g) for g in gris)
        R[f'ok_{k}_letra_14_o_mas'] = d['cuantas'] == 1 and d['letra'] >= 13.5
        R[f'errores_{k}'] = errs; await ctx.close()
        for var, debts in (('no_la_se', [deuda('a', 'Tarjeta', 'card', 500000, 25000, 5, apr=36.48, aprUnknown=True)]), ('tasa_escrita', None)):
            kk = f'{k}_{var}'
            est = EST(lang=lang, theme=tema) if debts is None else EST(lang=lang, theme=tema, debts=debts, payments=[])
            ctx, pg, errs = await nueva(W=W, H=H, est=est)
            await a_pestana(pg, 'today')
            sale = [(await medir(pg, r))['cuantas'] for r in (20, 36.48)]
            R[f'info_{kk}'] = sale
            R[f'ok_{kk}_no_sale'] = sale == [0, 0]
            R[f'errores_{kk}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q06', caso)
