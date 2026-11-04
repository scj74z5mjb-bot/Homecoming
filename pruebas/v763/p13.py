"""p13 · P13 (LENGUAJE 13; W9 «a»; L32 15a; spec propuesto 6m.11): «¿Cómo funciona esta pantalla?» va al final de las cuatro pestañas.

Qué mide: en Hoy, Deudas, Tu plata y Progreso, a 390×844 y 320×568, en español y en inglés, la fila cuyo texto empieza con ct_help:
  - está una sola vez en la pestaña y se ve;
  - es lo último de la pestaña: ningún otro texto, botón o imagen que se ve dentro de #view termina más abajo que el borde de arriba de la fila
    (±2 px), y en el orden del documento no viene nada visible después;
  - tocarla sigue abriendo el recorrido de esa pestaña (aparece #tourSkip o el texto de tour_skip), como en la v7.62.
Control: la fila se encuentra en las cuatro pestañas y hay contenido arriba de ella (si la pestaña estuviera vacía, «al final» no diría nada).

Supuestos (el plan no los fija):
  - «Al final» = lo de más abajo de la pestaña, medido con la página entera (no lo que se ve sin bajar). Las pestañas de abajo (nav) y la
    píldora «Más abajo» no son parte de la pestaña.
  - Con el estado de EST (plan hecho, ahorro, un gasto del año). Una pestaña con otras tarjetas (las de U3, el consejo después de pagar) también
    tiene que dejarla al final; aquí no se prueban esas variantes.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v763 import EST, N_JS, VIS_JS, a_pestana, cerrar_hoja, esperar, solo_este  # noqa: E402
from _comun import cerrar_recorrido  # noqa: E402

FINAL_JS = "()=>{" + N_JS + VIS_JS + """const V=document.getElementById('view');const help=n(I18N[(S&&S.lang)||'es'].ct_help);
 const filas=[...V.querySelectorAll('button,[role=button],a')].filter(b=>vis(b)&&n(b.textContent).startsWith(help));if(filas.length!==1)return {cuantas:filas.length};
 const f=filas[0];const fr=f.getBoundingClientRect();const sy=scrollY;const abajo=[];let arriba=0;let despues=false;
 const todos=[...V.querySelectorAll('*')];const i=todos.indexOf(f);
 for(const [j,e] of todos.entries()){if(f.contains(e)||e.contains(f))continue;if(e.closest('#moreCue,nav,.tabs'))continue;if(!vis(e))continue;
   const hoja=!e.children.length&&n(e.textContent)||e.matches('img,svg,button,input,canvas');if(!hoja)continue;const r=e.getBoundingClientRect();
   if(r.bottom>fr.top+2)abajo.push([n(e.textContent).slice(0,30)||e.tagName,Math.round(r.bottom+sy)]);else arriba++;
   if(j>i)despues=true}
 return {cuantas:1,top:Math.round(fr.top+sy),abajo:abajo.slice(0,8),arriba,despues}}"""


async def caso(nueva):
    R = {}
    for W, H in ((390, 844), (320, 568)):
        for lang in ('es', 'en'):
            ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang), locale='es-CR' if lang == 'es' else 'en-US')
            for tab in ('today', 'debts', 'savings', 'progress'):
                k = f'{W}_{lang}_{tab}'
                await a_pestana(pg, tab)
                d = await pg.evaluate(FINAL_JS)
                R[f'info_{k}'] = d
                R[f'ok_control_{k}_una_fila_de_ayuda'] = d['cuantas'] == 1
                R[f'ok_control_{k}_hay_contenido_arriba_o_abajo'] = d['cuantas'] == 1 and d['arriba'] + len(d['abajo']) >= 3
                R[f'ok_{k}_al_final'] = d['cuantas'] == 1 and d['abajo'] == [] and not d['despues']
                if W == 390 and d['cuantas'] == 1:
                    await pg.evaluate("""(h)=>{const b=[...document.querySelectorAll('#view button,#view [role=button]')].find(x=>x.textContent.replace(/\\s+/g,' ').trim().startsWith(h));if(b)b.setAttribute('data-v763','1')}""",
                                      await pg.evaluate("()=>I18N[(S&&S.lang)||'es'].ct_help"))
                    loc = pg.locator('[data-v763="1"]')
                    if await loc.count() == 1:
                        await loc.scroll_into_view_if_needed(); await loc.click(); await esperar(pg, 700)
                        R[f'ok_control_{k}_abre_el_recorrido'] = await pg.locator('#tourSkip').count() > 0 and await pg.locator('#tourSkip').first.is_visible()
                    else:
                        R[f'ok_control_{k}_abre_el_recorrido'] = False
                        R[f'info_{k}_no_se_pudo_tocar'] = 'la fila cambió antes del toque'
                    for _ in range(3):
                        await cerrar_recorrido(pg)
                    await cerrar_hoja(pg)
                    await pg.evaluate("()=>{try{S.tips={today:true,debts:true,money:true,pro:true,savings:true,progress:true,progress2:true};S.toured=true;save(true);}catch(e){}}")
                    await pg.evaluate("()=>document.querySelectorAll('[data-v763]').forEach(e=>e.removeAttribute('data-v763'))")
            R[f'errores_{W}_{lang}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('p13', caso)
