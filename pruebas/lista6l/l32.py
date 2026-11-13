"""l32 · (spec 6l T6, 6 oct: el recibo se quitó; solo queda el CONTROL paso5_*) v7.47 (los «Cambiar» de «Hasta que te paguen» en columna) y «nada fuera de pantalla a 390, 360 y 320 px» (CLAUDE.md, Diseño),
también en inglés: en el recibo de Hoy, todos los «Cambiar» empiezan en la misma columna y ningún monto se mete en el margen de la hoja.
Con los datos de ejemplo, a 320, 360 y 390, en español y en inglés (y a 320 en inglés de noche, y a 340 en inglés).
CONTROL paso5_*: el «Cambiar» de «Lo de más» en el paso 5 de Armá tu plan no cambia (márgenes 8 y 10 px y el monto dentro), en 320 y 390,
español e inglés: el arreglo es solo para el recibo de la hoja (falla con 64ee8ee, que también lo apretaba).
Guion: revrecibo.py / revrecibo2.py del revisor-iphone de v7.56 (hallazgo 1), con asserts. botonestest.py mide la columna solo en español.
Falla con 9c1d8df (antes del arreglo): en inglés a 320 los «Change» empiezan en 111, 120 y 117 px, y «−₡800,000» y «−₡520,000» se meten
8 y 5 px en el margen («Essentials» y «payments» no se parten y empujan el botón).
CONTROL: español en los tres anchos e inglés a 360 y 390 ya pasaban.
info_montos_grandes: lo mismo con montos de ocho cifras (no es «ok_»: con ₡20,000,000 en una fila la columna no alcanza en 320 en ningún
idioma; eso necesita otra forma del recibo y lo decide Wilmer)."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import *

MIDE = r"""()=>{const sh=document.getElementById('sheet');if(!sh)return null;const cs=getComputedStyle(sh),R=sh.getBoundingClientRect().right-parseFloat(cs.paddingRight);
  return [...document.querySelectorAll('#sheet .receipt > *')].map(x=>{const sp=x.querySelector('span'),st=x.querySelector('strong'),ed=x.querySelector('.rc-edit');
    return {rotulo:(sp?sp.textContent:'').replace(/\s+/g,' ').trim().slice(0,22),cambiar:ed?Math.round(ed.getBoundingClientRect().left*10)/10:null,
            monto:st?st.textContent.trim():null,sale:st?Math.round((st.getBoundingClientRect().right-R)*10)/10:null}})}"""
PASO5 = r"""()=>{const r=document.getElementById('wSum');if(!r)return null;const sec=r.closest('section')||r.parentElement,cs=getComputedStyle(sec),R=sec.getBoundingClientRect().right-parseFloat(cs.paddingRight);
  const ed=r.querySelector('.rc-edit');if(!ed)return null;const e=getComputedStyle(ed);
  return {margen:[e.marginLeft,e.marginRight],cambiar:Math.round(ed.getBoundingClientRect().left*10)/10,
          peor_sale_px:Math.max(...[...r.querySelectorAll('strong')].map(s=>Math.round((s.getBoundingClientRect().right-R)*10)/10))}}"""
PREP = """([l,th,g])=>{S=sample();S.lang=l;S.theme=th;if(g){S.salary=20000000;S.essentials=10000000;S.debts.forEach(d=>{d.balance*=40;d.min*=40});S.budget*=40;}
  S.onboarded=true;S.toured=true;S.tips={today:true,debts:true,money:true,progress:true};save(true);applyTheme();render();}"""   # spec 6l T6: sin shUntil (el recibo se quitó)


async def medir(nueva, W, lang, th='light', grandes=False):
    ctx, pg, errs = await nueva(W=W, H=800, reloj='2026-10-03T10:00:00-06:00', reducir=True)
    await pg.evaluate(PREP, [lang, th, grandes]); await esperar(pg, 600)
    filas = await pg.evaluate(MIDE)
    await ctx.close()
    return filas, errs


def lee(filas):
    xs = [f['cambiar'] for f in filas if f['cambiar'] is not None]
    sale = [f['sale'] for f in filas if f['sale'] is not None]
    return {'columna_px': round(max(xs) - min(xs), 1) if xs else None, 'n_cambiar': len(xs), 'peor_sale_px': max(sale) if sale else None}


async def caso(nueva):
    R = {}
    # spec 6l T6 opción A (6 oct): el recibo de Hoy se quitó, así que las vistas del recibo y info_montos_grandes ya no miden nada; queda el control del paso 5
    vistas = []
    for W, l, th in vistas:
        k = f'{W}_{l}_{th}'
        filas, errs = await medir(nueva, W, l, th)
        m = lee(filas)
        R[k] = {'filas': filas, **m}
        R[f'ok_{k}_cambiar_en_columna'] = m['n_cambiar'] >= 4 and m['columna_px'] is not None and m['columna_px'] <= 1
        R[f'ok_{k}_montos_dentro'] = m['peor_sale_px'] is not None and m['peor_sale_px'] <= 0.5
        R[f'errores_{k}'] = errs
    for W in (320, 390):
        for l in ('es', 'en'):
            k = f'paso5_{W}_{l}'
            ctx, pg, errs = await nueva(W=W, H=800, reloj='2026-10-03T10:00:00-06:00', reducir=True)
            await pg.evaluate(PREP, [l, 'light', False]); await esperar(pg, 500)
            await pg.evaluate("()=>closeSheet(true)"); await esperar(pg, 300)
            await abrir_armar_plan(pg)
            for _ in range(8):                 # «Siguiente» hasta el paso 4 y, ahí, el camino que sugiere la app (wiz-choose)
                if await paso_wiz(pg) == 5: break
                sel = '.wiz [data-action=wiz-choose]' if await pg.locator('.wiz [data-action=wiz-choose]').count() else '.wiz [data-action=wiz-next]'
                await pg.click(sel); await esperar(pg, 450)
            m = await pg.evaluate(PASO5)
            R[k] = m
            # v7.60.2 (p21 B, punto 4): a menos de 360 px «Lo de más» cabe en un renglón con márgenes de 2 y 4 px (regla @media (max-width:359px) de .wiz .receipt .rc-row); a 360 o más siguen 8 y 10 px
            esp = ['2px', '4px'] if W < 360 else ['8px', '10px']
            if await pg.evaluate("document.documentElement.classList.contains('mq-corredor')"): esp = ['0px', '0px']   # v8 (spec 6v8.1 fila 18, Armá tu plan en Vidrio, aprobado): «Cambiar» sin margen propio en la fila; lo demás igual
            R[f'ok_{k}_cambiar_sin_cambio'] = bool(m) and m['margen'] == esp and m['peor_sale_px'] <= 0.5
            R[f'errores_{k}'] = errs; await ctx.close()
    for l in ():   # spec 6l T6: sin recibo
        filas, errs = await medir(nueva, 320, l, grandes=True)
        R[f'info_montos_grandes_320_{l}'] = {'filas': filas, **lee(filas)}
        R[f'errores_grandes_{l}'] = errs
    return R

if __name__ == '__main__':
    correr('l32', caso)
