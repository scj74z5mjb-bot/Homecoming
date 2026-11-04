"""k16-franja-igual · spec 6r.11 (v7.66.5; Wilmer, 27 oct, 03:38:53Z: «por qué cada tarjeta tiene tamaño diferente a hoy?»).

Qué mide. En Hoy («Tu próximo pago», .focus-card.franja), Deudas («Debés en total», #totalCard) y Tu plata («Lo que te queda», #moneyCard),
a 440 × 956, 390 × 844, 360 × 640 y 320 × 568, de día y de noche: dónde empieza el texto de la tarjeta (borde de arriba del rótulo, .fr-body .eyebrow, menos
borde de arriba de la tarjeta). Las tres tienen que dar lo mismo (±1 px) en el mismo teléfono.
Controles: las tres tarjetas están en pantalla y tienen dibujo; el texto empieza debajo del borde de arriba (más de 20 px).
Con la v7.66.4 (d176837) falla: a 440 × 956, 103, 135 y 96 px.
Escrita por quien construye (regla 12): lo esperado sale del spec 6r.11 (la misma altura que Hoy), no del código de la app.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7662 import esperar, solo_este, EST  # noqa: E402

MIDE = r"""(sel)=>{const c=document.querySelector(sel);if(!c)return null;const r=c.getBoundingClientRect(),b=c.querySelector('.fr-body .eyebrow'),a=c.querySelector('.fr-art img');
 if(!b||!(r.height>0))return null;return {desde:Math.round((b.getBoundingClientRect().top-r.top)*10)/10,ancho:Math.round(r.width),dibujo:!!(a&&a.getAttribute('src'))}}"""

PANT = (('today', '#view .focus-card.franja', 'hoy'), ('debts', '#totalCard', 'deudas'), ('savings', '#moneyCard', 'tuplata'))


async def caso(nueva):
    R = {}
    for W, H in ((440, 956), (390, 844), (360, 640), (320, 568)):
        for tema in ('light', 'dark'):
            k = f'{W}x{H}_{tema}'
            ctx, pg, errs = await nueva(W=W, H=H, est=EST(theme=tema))
            # v7.91 · spec 6ai.3.1: con pagos pendientes la tarjeta de arriba de Hoy lleva la banda con el dibujo (.pila-top), no la ventana (.franja);
            # la ventana sigue en «Todo lo de este mes está pagado». Hoy se mide en ese estado: se anotan en la página los pagos de todas las filas de este mes.
            await pg.evaluate("()=>{loadDemo('base');S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,money:1,pro:1,progress:1,progress2:1};save(true);tab='today';render()}")
            await esperar(pg, 400)
            R[f'ok_control_{k}_con_pendientes_hoy_lleva_banda_no_ventana'] = await pg.evaluate("()=>!!document.querySelector('#view .focus-card.pila-top')&&!document.querySelector('#view .focus-card.franja')")
            await pg.evaluate("()=>{monthPayments().forEach((r,i)=>{S.payments.push({id:'k16p'+i,debt:r.d.id,date:localISO(),total:r.amount,interest:0,ins:0})});save(true);tab='today';render()}")
            await esperar(pg, 700)
            m = {}
            for tab, sel, nm in PANT:
                await pg.evaluate("(t)=>{tab=t;render();window.scrollTo(0,0)}", tab); await esperar(pg, 600)
                m[nm] = await pg.evaluate(MIDE, sel)
            R[f'info_{k}'] = m
            R[f'ok_control_{k}_las_tres_tarjetas'] = all(v and v['dibujo'] and v['desde'] > 20 for v in m.values())
            if R[f'ok_control_{k}_las_tres_tarjetas']:
                d = [v['desde'] for v in m.values()]
                R[f'ok_{k}_el_texto_empieza_igual_que_en_hoy'] = max(d) - min(d) <= 1
            R[f'errores_{k}'] = errs
            await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('k16-franja-igual', caso)
