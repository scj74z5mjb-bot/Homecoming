"""u01 · T4d (Wilmer, 6 oct: «hoja completa», opción 2): Ajustes es una pantalla dentro de la página, como Armá tu plan: el encabezado con el logo,
«‹ Atrás» arriba y nada detrás (sin pestañas, sin hoja). Atrás (el botón y el del navegador, 6e7) vuelve a la pestaña donde estabas.
Maqueta: docs/investigacion/2026-10-05/propuestas/08-ajustes-hoja-o-pantalla.png (opción 2). «‹ Atrás» en --text (T4a; la maqueta 08 lo trae azul,
es de antes de la decisión del 6 oct).
CONTROL: las diez filas de Ajustes siguen (8 datos, «Tu respaldo», «Más»), estén donde estén. Pasa con 1ab6204 (en la hoja).
Falla con 1ab6204: Ajustes abre en la hoja (#sheet), las pestañas siguen en la página de atrás y no hay «‹ Atrás»."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _tui import *

CLAVES = ['f_myname', 'f_salary', 'f_hours_w', 'f_ess', 'f_payday', 'f_fundm', 'set_lang', 'set_theme', 'set_sync_door', 'set_more']   # los rótulos salen del diccionario

PANTALLA = """()=>{const v=document.getElementById('view'),sh=document.getElementById('sheet'),tb=document.querySelector('.tabs'),hd=document.querySelector('header');
  const visible=e=>{if(!e)return false;const r=e.getBoundingClientRect(),cs=getComputedStyle(e);return r.width>0&&r.height>0&&cs.visibility!=='hidden'&&cs.display!=='none'&&+cs.opacity>0.05&&r.bottom>0&&r.top<innerHeight};
  const hs=[...v.querySelectorAll('h1,h2,h3')].map(h=>h.innerText.replace(/\\s+/g,' ').trim());
  const atras=[...v.querySelectorAll('button,[role=button],a')].find(b=>/^\\u2039?\\s*(Atrás|Back)$/.test(b.innerText.replace(/\\s+/g,' ').trim())&&visible(b));
  const logo=hd?[...hd.querySelectorAll('.brand,[data-action=home],[data-action=logo],[class*=logo]')].some(visible):false;   /* crítica: el logo (Logo 01, «.brand»), no cualquier svg: el engranaje y el tema también son svg */
  const tx=document.createElement('span');tx.style.color='var(--text)';document.body.appendChild(tx);const ct=getComputedStyle(tx).color;tx.remove();
  return {hoja:!!sh&&sh.classList.contains('open'),titulos:hs,atras:atras?atras.innerText.trim():null,atrasEnText:atras?getComputedStyle(atras).color===ct:null,atrasArriba:atras?Math.round(atras.getBoundingClientRect().top):null,
    tabs:visible(tb),header:visible(hd),logo,engranaje:visible(document.querySelector('header [data-action=settings]')),scrollY:Math.round(scrollY),
    filasEnView:[...v.querySelectorAll('button')].map(b=>b.innerText.replace(/[\\u203a]/g,'').replace(/\\s+/g,' ').trim()).filter(Boolean).length}}"""


async def filas(pg, lista):
    out = []
    for r in lista:
        f = await fila_ajuste(pg, r)
        out.append(bool(f))
    return out


async def caso(nueva, motor):
    R = {}
    for idioma, TIT in (('es', 'Ajustes'), ('en', 'Settings')):
        ctx, pg, errs = await nueva(init='window.HC_RESPALDO=true')   # v7.62 · U1: la prueba es de las diez filas con «Tu respaldo ›», que en la beta está apagado
        await inyectar(pg, estado(tres_deudas(), lang=idioma))
        await ir(pg, 'progress')
        await pg.evaluate("()=>window.scrollTo(0,200)"); await esperar(pg, 300)
        FILAS = await pg.evaluate("([l,ks])=>ks.map(k=>I18N[l][k])", [idioma, CLAVES])
        await ajustes_abrir(pg)
        P = await pg.evaluate(PANTALLA); R[f'{idioma}_pantalla'] = P
        R[f'ok_{idioma}_control_diez_filas'] = all(await filas(pg, FILAS))
        R[f'ok_{idioma}_sin_hoja'] = P['hoja'] is False
        R[f'ok_{idioma}_titulo_{TIT}_en_la_pagina'] = TIT in P['titulos']
        R[f'ok_{idioma}_atras_arriba'] = P['atras'] is not None and P['atrasArriba'] is not None and P['atrasArriba'] < 220
        R[f'ok_{idioma}_atras_en_text'] = P['atrasEnText'] is True   # T4a (Wilmer, 6 oct): «Atrás» en blanco de noche (aquí, de día: tinta)
        R[f'ok_{idioma}_encabezado_con_logo'] = P['header'] and P['logo']
        R[f'ok_{idioma}_sin_pestanas_detras'] = P['tabs'] is False
        R[f'ok_{idioma}_filas_en_la_pagina'] = P['filasEnView'] >= 10
        R[f'info_{idioma}_engranaje_visible'] = P['engranaje']
        # «‹ Atrás» vuelve a Progreso
        hay = await tocar_texto(pg, r'^(Atrás|Back)$', '#view')
        tab = await pg.evaluate("()=>typeof tab!=='undefined'?tab:null")
        R[f'ok_{idioma}_atras_vuelve_a_progreso'] = hay and tab == 'progress' and not await hoja_abierta(pg) and await pg.evaluate(
            "()=>{const t=document.querySelector('.tabs');return !!t&&t.getBoundingClientRect().height>0&&getComputedStyle(t).display!=='none'}")
        # el atrás del navegador hace lo mismo (6e7)
        await ajustes_abrir(pg)
        await pg.go_back(); await esperar(pg, 700)
        # crítica: si Ajustes no deja una entrada en el historial, el atrás del navegador sale de la app (a la página de inyectar): eso es un false, no una excepción
        sigue = pg.url.split('#')[0].split('?')[0].endswith('/index.html') and await pg.evaluate("()=>!!document.getElementById('view')")
        R[f'info_{idioma}_url_tras_atras_del_navegador'] = pg.url
        P2 = await pg.evaluate(PANTALLA) if sigue else None
        tab2 = await pg.evaluate("()=>typeof tab!=='undefined'?tab:null") if sigue else None
        R[f'ok_{idioma}_atras_del_navegador_cierra_ajustes'] = bool(sigue) and R[f'ok_{idioma}_titulo_{TIT}_en_la_pagina'] and TIT not in P2['titulos'] and not P2['hoja'] and tab2 == 'progress'
        R[f'errores_{idioma}'] = errs; await ctx.close()
    return R

if __name__ == '__main__':
    correr('u01', caso)
