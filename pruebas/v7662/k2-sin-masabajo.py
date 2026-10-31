"""k2-sin-masabajo · spec 6r.2: la píldora flotante «Más abajo» no sale nunca, en ninguna pantalla (Wilmer, 26 oct, 09:13:09Z: «quiero que
quitemos la opción de mas abajo»; 09:37:05Z: «Léelo como el pill flotador que dice mas abajo o algo así, está de más»).

Qué mide, durante ~7 s desde que se abre cada pantalla (la píldora vivía 6,5 s), cada 250 ms: ningún botón o elemento a la vista dice
«Más abajo» o «More below», ni hay #moreCue ni .more-cue a la vista. Pantallas: Hoy, Deudas, Tu plata y Progreso (con el estado EST de la v7.64),
Ajustes, la primera pantalla de la bienvenida y el paso 1 de Armá tu plan; a 320×568 y 390×664 en español, de día; a 320×568 en inglés, de noche.
Además: el diccionario no trae «more_below» en ninguno de los dos idiomas (spec 6r.2, se borra), y en el HTML no queda #moreCue.
Control: en Deudas a 320×568 y 390×664 la página sigue más abajo con botones fuera de la vista (es donde la píldora salía): si no, la prueba no
mediría nada. Guarda: el consejo del recorrido de Tu plata sigue diciendo «Tu ahorro de emergencia está abajo.» (ct_mn1_b y ct_mn1n_b, 6p.6; desde la v7.83.1, 6z.3, «está en Progreso.»).
Con la v7.66.1 (19f379c) falla: la píldora sale en Deudas, Tu plata, Progreso, Ajustes, la bienvenida y Armá tu plan.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _v7662 import EST, a_pestana, abrir_ajustes, esperar, solo_este  # noqa: E402

VE_JS = r"""()=>{const vis=e=>{const a=e.getBoundingClientRect(),cs=getComputedStyle(e);return !e.closest('[hidden]')&&cs.display!=='none'&&cs.visibility!=='hidden'&&+cs.opacity>=0.05&&a.width>0&&a.height>0&&a.bottom>0&&a.top<innerHeight};
 const L=[...document.querySelectorAll('#moreCue,.more-cue,button,[role=button],a')].filter(e=>e.id==='moreCue'||e.classList.contains('more-cue')||/^(Más abajo|More below)$/i.test(e.textContent.trim()));
 return L.filter(vis).map(e=>e.id||e.className||e.textContent.trim())}"""
ABAJO_JS = r"""()=>{const tb=document.querySelector('.tabs'),tbh=tb&&getComputedStyle(tb).display!=='none'?tb.getBoundingClientRect().height:0,vb=innerHeight-tbh;
 const sigue=document.documentElement.scrollHeight-(scrollY+innerHeight)>=24;
 const fuera=[...document.querySelectorAll('#view button,#view [data-action]')].some(e=>{const q=e.getBoundingClientRect();return q.width>0&&q.height>0&&q.bottom>vb+1});
 return sigue&&fuera}"""


async def vistas(pg, n=28):
    v = []
    for _ in range(n):
        x = await pg.evaluate(VE_JS)
        if x:
            v.append(x)
        await esperar(pg, 250)
    return v


async def pantalla(pg, cual):
    if cual in ('today', 'debts', 'savings', 'progress'):
        await a_pestana(pg, cual)
    elif cual == 'ajustes':
        await abrir_ajustes(pg)
        await pg.evaluate("()=>window.scrollTo(0,0)")
    elif cual == 'arma':
        await pg.evaluate("()=>{wizOpen()}"); await esperar(pg, 700)
        await pg.evaluate("()=>window.scrollTo(0,0)")


async def caso(nueva):
    R = {}
    combos = [(320, 568, 'es', 'light'), (390, 664, 'es', 'light'), (320, 568, 'en', 'dark')]
    for W, H, lang, tema in combos:
        for cual in ('today', 'debts', 'savings', 'progress', 'ajustes', 'arma'):
            k = f'{cual}_{W}x{H}_{lang}_{tema}'
            ctx, pg, errs = await nueva(W=W, H=H, est=EST(lang=lang, theme=tema))
            await pantalla(pg, cual)
            abajo = await pg.evaluate(ABAJO_JS)
            v = await vistas(pg)
            R[f'info_{k}_sigue_con_botones_abajo'] = abajo
            R[f'info_{k}_muestras_con_la_pildora'] = len(v)
            R[f'ok_{k}_mas_abajo_no_sale'] = not v
            if cual == 'debts' and lang == 'es':
                R[f'ok_control_{k}_la_pagina_sigue_con_botones_abajo'] = abajo
            if cual == 'savings' and W == 320:
                R[f'ok_{k}_guarda_consejo_de_tu_plata'] = await pg.evaluate(
                    "()=>t('ct_mn1_b').endsWith(arguments[0])&&t('ct_mn1n_b').endsWith(arguments[0])".replace('arguments[0]', repr('Tu ahorro de emergencia está en Progreso.' if lang == 'es' else 'Your emergency savings are in Progress.')))   # v7.83.1 · spec 6z.3 (tarjeta de Wilmer 31 oct 01:49:09Z): «está en Progreso.»
            R[f'errores_{k}'] = errs; await ctx.close()
        # la bienvenida, sin estado
        k = f'bienvenida_{W}x{H}_{lang}_{tema}'
        ctx, pg, errs = await nueva(W=W, H=H, locale='en-US' if lang == 'en' else 'es-CR', tema=tema)
        await pg.evaluate("()=>window.scrollTo(0,0)")
        v = await vistas(pg)
        R[f'info_{k}_sigue_con_botones_abajo'] = await pg.evaluate(ABAJO_JS)
        R[f'info_{k}_muestras_con_la_pildora'] = len(v)
        R[f'ok_{k}_mas_abajo_no_sale'] = not v
        if W == 320 and lang == 'es':
            R['ok_sin_more_below_en_el_diccionario'] = await pg.evaluate("()=>!('more_below' in I18N.es)&&!('more_below' in I18N.en)")
            R['ok_sin_moreCue_en_el_html'] = await pg.evaluate("()=>!document.getElementById('moreCue')&&!document.querySelector('.more-cue')")
        R[f'errores_{k}'] = errs; await ctx.close()
    return R


if __name__ == '__main__':
    solo_este('k2-sin-masabajo', caso)
