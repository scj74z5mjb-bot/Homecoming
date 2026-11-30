"""p17 · P17 (LENGUAJE 29; spec propuesto 6m.13): «‹ Atrás» va arriba en la pantalla del respaldo. Queda detrás de SW_RESPALDO (U1).

Qué mide, con window.HC_RESPALDO=true puesto con add_init_script antes de cargar, a 390×844 y 320×568, en español y en inglés, de día:
Ajustes › «Tu respaldo» (data-action=sync-sheet) abre la pantalla del respaldo, y en ella:
  - hay un botón que se ve y que se puede tocar (lo que hay en su centro es el botón) cuyo texto es «‹ » + ob_back («‹ Atrás» / «‹ Back»);
  - está arriba: su borde de abajo queda por encima del título de la pantalla (el texto de set_sync_door, «Tu respaldo»), y su borde de arriba
    a 120 px o menos del borde de arriba de la pantalla del respaldo (o de la ventana, si es una pantalla entera);
  - tocarlo vuelve a Ajustes: el título del respaldo ya no se ve y la fila «Tu respaldo» de Ajustes sí.
Control: la fila «Tu respaldo» se ve en Ajustes con el respaldo encendido y abre algo cuyo título es set_sync_door. Sin HC_RESPALDO, la fila no
se ve (U1, como en v762test u1-4): eso se anota en info_* y no es lo que mide este caso.

Supuestos (el plan no los fija):
  - «La pantalla del respaldo» = la hoja abierta (#sheet.open) si la hay; si no, #view. El «‹ Atrás» de Ajustes que queda debajo, tapado por
    la hoja, no cuenta (por eso se exige que se pueda tocar).
  - El texto del botón: «‹» seguido del de ob_back, como el de Ajustes en la v7.62. No se exige que desaparezca el «Atrás» grande de abajo
    (info_*_atras_abajo dice si sigue).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v763 import EST, N_JS, RESPALDO_ON, VIS_JS, abrir_ajustes, esperar, solo_este  # noqa: E402

ATRAS_JS = "()=>{" + N_JS + VIS_JS + """const L=(S&&S.lang)||'es';const back=n(I18N[L].ob_back),tit=n(I18N[L].set_sync_door);const s=document.getElementById('sheet');
 const R=s&&s.classList.contains('open')?s:document.getElementById('view');const rr=R.getBoundingClientRect();const top0=Math.max(0,rr.top);
 const h=[...R.querySelectorAll('h1,h2,h3,.title,*')].find(e=>vis(e)&&![...e.children].length&&n(e.textContent)===tit);const hr=h?h.getBoundingClientRect():null;
 const toca=b=>{const r=b.getBoundingClientRect();const e=document.elementFromPoint((r.left+r.right)/2,(r.top+r.bottom)/2);return !!e&&(e===b||b.contains(e))};
 const bs=[...document.querySelectorAll('button,[role=button],a')].filter(b=>{if(!vis(b))return false;const t=n(b.textContent);return t.startsWith('\u2039')&&n(t.slice(1))===back});
 const abajo=[...R.querySelectorAll('button')].filter(b=>vis(b)&&n(b.textContent)===back).map(b=>Math.round(b.getBoundingClientRect().top));
 return {hoja:R.id,titulo:hr?Math.round(hr.top):null,atras:bs.map(b=>{const r=b.getBoundingClientRect();return {top:Math.round(r.top),bottom:Math.round(r.bottom),
   en_la_pantalla:R.contains(b),toca:toca(b),accion:b.dataset.action||''}}),atras_abajo:abajo,arriba_de_la_pantalla:Math.round(top0)}}"""
FILA_JS = "()=>{" + N_JS + VIS_JS + """const t=n(I18N[(S&&S.lang)||'es'].set_sync_door);return [...document.querySelectorAll('button,[role=button]')].some(b=>vis(b)&&n(b.textContent).startsWith(t))}"""
TITULO_VISIBLE_JS = "()=>{" + N_JS + VIS_JS + """const t=n(I18N[(S&&S.lang)||'es'].set_sync_door);const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return false;
 return [...s.querySelectorAll('h1,h2,h3,#sheetT')].some(e=>vis(e)&&n(e.textContent)===t)}"""


async def caso(nueva):
    R = {}
    for W, H in ((390, 844), (320, 568)):
        for lang in ('es', 'en'):
            k = f'{W}_{lang}'
            ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang), locale='es-CR' if lang == 'es' else 'en-US', init=[RESPALDO_ON])
            await abrir_ajustes(pg)
            await pg.click('#view .aj-grupo[data-g=datos] .reac-ir'); await esperar(pg, 400)  # fila 24 y 6v8.40: Ajustes › Tus datos
            R[f'ok_control_{k}_fila_tu_respaldo_se_ve'] = await pg.evaluate(FILA_JS)
            await pg.click('#sheet.open [data-action=sync-sheet]'); await esperar(pg, 700)
            d = await pg.evaluate(ATRAS_JS)
            R[f'info_{k}'] = d
            R[f'ok_control_{k}_abre_el_respaldo'] = d['titulo'] is not None
            arriba = [a for a in d['atras'] if a['toca'] and d['titulo'] is not None and a['bottom'] <= d['titulo'] + 1 and a['top'] - d['arriba_de_la_pantalla'] <= 120]
            R[f'ok_{k}_atras_arriba'] = len(arriba) >= 1
            R[f'info_{k}_atras_abajo'] = d['atras_abajo']
            if arriba:
                await pg.evaluate("""(t)=>{const L=(S&&S.lang)||'es';const back=I18N[L].ob_back.replace(/\\s+/g,' ').trim();
                  const b=[...document.querySelectorAll('button,[role=button],a')].find(x=>{const r=x.getBoundingClientRect();return r.width>0&&Math.round(r.top)===t&&x.textContent.replace(/\\s+/g,' ').trim().endsWith(back)});
                  if(b)b.setAttribute('data-v763','1')}""", arriba[0]['top'])
                await pg.click('[data-v763="1"]'); await esperar(pg, 700)
                R[f'ok_{k}_atras_vuelve_a_ajustes'] = (not await pg.evaluate(TITULO_VISIBLE_JS)) and await pg.evaluate("()=>!!document.querySelector('#view .set-scr')")
            else:
                R[f'ok_{k}_atras_vuelve_a_ajustes'] = False
            R[f'errores_{k}'] = errs; await ctx.close()
    ctx, pg, errs = await nueva(W=390, H=844, est=EST())
    await abrir_ajustes(pg)
    R['info_sin_HC_RESPALDO_fila_se_ve'] = await pg.evaluate(FILA_JS)
    R['errores_sin_respaldo'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('p17', caso)
