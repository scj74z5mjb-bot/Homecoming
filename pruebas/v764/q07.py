"""q07 · 6m.1 j (PF4 B y Q1 A, 13 oct; 8f 5; Q4): el consejo del día sale siempre al final de Hoy, arriba de «¿Cómo funciona…?», y no en Tu plata.

Qué mide (390 en español y en inglés, 320 en español, 440×956 en inglés; de día y, a 390 en español, de noche):
  - en Hoy, sin haber pagado nada en esta visita, se ve un consejo (uno de los 56 tipNN del diccionario), una sola vez;
  - es la pieza justo anterior a «¿Cómo funciona esta pantalla?» (ct_help): termina antes de que empiece la ayuda y entre los dos no hay otra
    pieza de la pantalla; la ayuda sigue de última (6m.11);
  - en Tu plata no hay ningún consejo (ningún tipNN a la vista);
  - después de «Ya pagué» (el de la tarjeta del pago, con «pay-confirm» en su hoja), Hoy trae un solo consejo (la tarjeta de la taza «en su lugar»,
    sin repetir el consejo) y sigue justo arriba de la ayuda.
Control: Hoy y Tu plata se abren (sus títulos h1), y el pago se anota (el estado guardado trae un pago más).
Con la v7.63 falla: sin «Ya pagué», Hoy no trae consejo, y Tu plata sí lo trae (la tarjeta #moneyTip).

Supuestos (el spec no los fija):
  - «Pieza» = cada hijo del contenedor de la pantalla (el elemento que trae el h1 y la ayuda); el consejo y la ayuda son dos piezas seguidas.
  - La tarjeta de la taza es «un consejo»: cualquiera de los 56 tipNN.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v764 import EST, a_pestana, esperar, estado_app, js, solo_este, t, tocar_texto  # noqa: E402

CONSEJO_JS = r"""
const [tips,help]=arg;const vistos=[];for(const s of tips){const L=busca(view(),s,'contiene');if(L.length)vistos.push({s:s.slice(0,40),el:L[0]})}
const hl=busca(view(),help,'igual');const C=contenedor();const kids=[...C.children].filter(vis);
const bi=e=>{const b=bloque(e);return b?kids.indexOf(b):-1};
const out={consejos:vistos.length,textos:vistos.map(v=>v.s),ayudas:hl.length,piezas:kids.length};
if(vistos.length===1&&hl.length===1){const a=bi(vistos[0].el),b=bi(hl[0]);out.pieza_consejo=a;out.pieza_ayuda=b;
  out.consejo_bottom=vistos[0].el.getBoundingClientRect().bottom;out.ayuda_top=hl[0].getBoundingClientRect().top;out.ayuda_ultima=b===kids.length-1}
return out"""


async def consejo(pg):
    tips = [await t(pg, f'tip{i:02d}') for i in range(1, 57)]
    return await pg.evaluate(js(CONSEJO_JS), [tips, await t(pg, 'ct_help')])


def justo_arriba(d):
    return d['consejos'] == 1 and d['ayudas'] == 1 and d.get('pieza_consejo', -9) >= 0 and d['pieza_ayuda'] == d['pieza_consejo'] + 1 \
        and d['consejo_bottom'] <= d['ayuda_top'] + 1 and d['ayuda_ultima']


async def caso(nueva):
    R = {}
    for W, H, lang, tema in ((390, 844, 'es', 'light'), (390, 844, 'es', 'dark'), (390, 844, 'en', 'light'), (320, 568, 'es', 'light'), (440, 956, 'en', 'light')):
        k = f'{W}_{lang}_{tema}'
        ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang, theme=tema))
        await a_pestana(pg, 'today')
        d = await consejo(pg)
        R[f'info_{k}_hoy'] = d
        R[f'ok_{k}_hoy_trae_un_consejo'] = d['consejos'] == 1
        R[f'ok_{k}_hoy_consejo_justo_arriba_de_la_ayuda'] = justo_arriba(d)
        await a_pestana(pg, 'savings')
        R[f'ok_control_{k}_tu_plata'] = await pg.evaluate("()=>!!document.querySelector('#view h1')")
        dp = await consejo(pg)
        R[f'info_{k}_tu_plata'] = dp['textos']
        R[f'ok_{k}_tu_plata_sin_consejo'] = dp['consejos'] == 0
        await a_pestana(pg, 'today')
        n0 = len((await estado_app(pg))['payments'])
        await tocar_texto(pg, await t(pg, 'paid_btn'), donde='view')
        conf = pg.locator('#sheet [data-action=pay-confirm]')
        if await conf.count():
            await conf.first.click(); await esperar(pg, 1200)
        n1 = len((await estado_app(pg))['payments'])
        R[f'ok_control_{k}_se_anoto_el_pago'] = n1 == n0 + 1
        await pg.evaluate("()=>window.scrollTo(0,0)")
        d2 = await consejo(pg)
        R[f'info_{k}_despues_de_pagar'] = d2
        R[f'ok_{k}_despues_de_pagar_un_solo_consejo'] = d2['consejos'] == 1
        R[f'ok_{k}_despues_de_pagar_justo_arriba_de_la_ayuda'] = justo_arriba(d2)
        R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('q07', caso)
