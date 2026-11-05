"""k9-anual · spec 6r.4 f: en la hoja de un gasto del año, «Si empezás hoy de cero: …» (yv_start, 6p.8) va a 12 px de las cajitas, no pegado (0 px).
v7.101 (spec 6ba.9 1 c): «Sus datos» son filas (#yvRows .runway); la medida va desde la última fila (con su raya) hasta la frase. El spec 6ba no cambia esos 12 px, así que se pide igual. Con la v7.101 FALLA: la frase queda a 0 px, pegada bajo la raya de «Apartá al mes» (error del código, no de la prueba; ver el informe).

Estado: EST de _v764 (Marchamo, ₡210,000, en diciembre; reloj 2 oct 2026: faltan 2 meses, se reparte en 3: ⌈210,000 ÷ 3⌉ = ₡70,000 al mes).
Qué pide, a 320×568, 390×844 y 440×956 en español y a 390×844 en inglés:
  - la frase de 6p.8, sin cambios: «Si empezás hoy de cero: ₡70,000 al mes durante 3 meses, hasta diciembre.» (EN «If you start from zero today: ₡70,000
    a month for 3 months, until December.»);
  - de la última fila a la frase hay 12 px (±1);
  - «Ya lo pagué» sigue debajo, sin tocar la frase;
  - control: la medida de la distancia ve 4 px si se le ponen 4 px de margen a la frase.
Con la v7.66.1 (19f379c) falla: 0 px (pegado).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7662 import EST, esperar, solo_este  # noqa: E402

TX = {'es': 'Si empezás hoy de cero: ₡70,000 al mes durante 3 meses, hasta diciembre.',
      'en': 'If you start from zero today: ₡70,000 a month for 3 months, until December.'}
MIDE = r"""(txt)=>{const n=s=>String(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();const b=document.getElementById('sheetBody');
 const p=[...b.querySelectorAll('p')].find(e=>n(e.textContent)===txt);const c=[...b.querySelectorAll('#yvRows .runway')];const btn=b.querySelector('.btnrow .btn');
 if(!p||!c.length)return {hay_frase:!!p,hay_cajitas:c.length};const pr=p.getBoundingClientRect(),cb=Math.max(...c.map(x=>x.getBoundingClientRect().bottom));
 return {hay_frase:true,hueco:Math.round((pr.top-cb)*10)/10,boton:btn?Math.round((btn.getBoundingClientRect().top-pr.bottom)*10)/10:null}}"""


async def caso(nueva):
    R = {}
    for W, H, lang in ((320, 568, 'es'), (390, 844, 'es'), (440, 956, 'es'), (390, 844, 'en')):
        k = f'{W}_{lang}'
        ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang))
        await pg.evaluate("()=>shYearlyView('y1')"); await esperar(pg, 900)
        m = await pg.evaluate(MIDE, TX[lang])
        R[f'info_{k}'] = m
        R[f'ok_{k}_la_frase_de_6p8_sin_cambios'] = bool(m) and m.get('hay_frase') is True
        R[f'ok_{k}_a_12_px_de_las_filas'] = bool(m) and m.get('hueco') is not None and abs(m['hueco'] - 12) <= 1
        R[f'ok_{k}_el_boton_debajo_sin_tocarla'] = bool(m) and m.get('boton') is not None and m['boton'] >= 8
        await pg.evaluate("(t)=>{const p=[...document.querySelectorAll('#sheetBody p')].find(e=>e.textContent.replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim()===t);if(p)p.style.marginTop='4px'}", TX[lang])
        c = await pg.evaluate(MIDE, TX[lang])
        R[f'ok_control_{k}_con_4_px_la_medida_lo_ve'] = bool(c) and c.get('hueco') is not None and abs(c['hueco'] - 4) <= 1
        R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('k9-anual', caso)
