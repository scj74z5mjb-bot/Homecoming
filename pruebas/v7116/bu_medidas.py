"""bu_medidas.py · v7.116, spec 6bu.15 punto 28 (con 6bu.2 c y 116-Q17): los avisos caben y el toast no tapa el campo ni «Guardar». Usa assert.

Regla 12: lo escribió un agente que NO escribió el spec ni escribe el código, desde 6bu.15 punto 28. Reloj fijo: 13 nov 2026, 10:00 de Costa Rica.
Correr también con la letra angosta: FONTCONFIG_FILE=$PWD/letra-angosta.conf (desde pruebas/). No comprobado con el teclado del iPhone abierto.

Casos (SOLO=caso), todos fallan con la v7.115 (no hay aviso que medir):
  m28_<hoja>   en lo básico (sEss, ₡50,000,000.01 → num_big), «Cuánto pago al mes» (bAmt, ₡50,000,000.01 → num_big), «Lo que te llega al mes»
               (sSal, «650» → sal_range) y el gasto del año (yAmt, ₡5,000,000,000.01 → num_big); a 320 y 390 px, de día y de noche, con la hoja
               arriba del todo y con el campo con foco:
               · el toast sale con el texto del aviso y se ve encima de la hoja (elementFromPoint en su centro cae en el toast; como el toast tiene
                 pointer-events:none, se le pone «auto» solo para medir y se devuelve; además opacidad mayor que 0);
               · nada se sale de la pantalla (scrollWidth ≤ ancho; el toast entre 0 y el ancho);
               · el rectángulo del toast no cruza el del campo ni el del botón «Guardar» (getBoundingClientRect).

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/bu_medidas.py   (APPDIR=copia; V115=carpeta)
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402
import _campos as K  # noqa: E402

HOJAS = {
    'sEss': ('50,000,000.01', 'num_big', '#sheet [data-action=set-save]'),
    'bAmt': ('50,000,000.01', 'num_big', '#sheet [data-action=budget-save]'),
    'sSal': ('650', 'sal_range', '#sheet [data-action=ing-save]'),
    'yAmt': ('5,000,000,000.01', 'num_big', '#sheet [data-action=yearly-save]'),
}
MIDE = """([campo,boton])=>{const r=e=>{if(!e)return null;const b=e.getBoundingClientRect();return [b.left,b.top,b.right,b.bottom]};
const t=document.getElementById('toast'),tb=r(t),vis=!!t&&t.classList.contains('on')&&tb&&tb[3]>tb[1];
let arriba=null;if(tb){const x=(tb[0]+tb[2])/2,y=(tb[1]+tb[3])/2,pe=t.style.pointerEvents;t.style.pointerEvents='auto';
const e=document.elementFromPoint(x,y);t.style.pointerEvents=pe;arriba=!!(e&&t.contains(e))&&parseFloat(getComputedStyle(t).opacity)>0;}
return {texto:t?t.textContent:'',vis,toast:tb,campo:r(document.querySelector(campo)),boton:r(document.querySelector(boton)),sw:document.documentElement.scrollWidth,w:innerWidth,arriba}}"""


def cruza(a, b):
    return bool(a and b) and a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def c_hoja(nm):
    async def fn(b):
        R = {}
        f = K.POR_NOMBRE[nm]
        monto, aviso, boton = HOJAS[nm]
        for W in (320, 390):
            for tema in ('light', 'dark'):
                for modo in ('arriba', 'foco'):
                    ctx, pg, errs = await K.preparar(b, f, W=W, H=700 if W == 320 else 844, tema=tema)
                    # los logros que el estado de prueba ya cumple se dan por ganados, para que su «Logro nuevo» no tape el aviso
                    await pg.evaluate("()=>{if(typeof ACH!=='undefined'){S.earned=ACH.filter(a=>{try{return a.done()}catch(e){return false}}).map(a=>a.id);save(true)}}")
                    # que no quede en pantalla otro toast (el «Logro nuevo» del estado de prueba): se esperan hasta 7 s a que se vaya
                    for _ in range(28):
                        if not await pg.evaluate("()=>{const t=document.getElementById('toast');return !!t&&t.offsetParent!==null&&getComputedStyle(t).opacity!=='0'&&getComputedStyle(t).visibility!=='hidden'&&t.getBoundingClientRect().height>0&&t.classList.contains('on')}"):
                            break
                        await C.esperar(pg, 250)
                    await pg.fill(f['sel'], monto); await C.esperar(pg, 120)
                    await K.clic(pg, boton, 350)
                    if modo == 'arriba':
                        await pg.evaluate("()=>{document.querySelectorAll('#sheet, #sheet *').forEach(e=>{if(e.scrollTop)e.scrollTop=0})}")
                    else:
                        await pg.evaluate("(s)=>{const e=document.querySelector(s);if(e){e.focus();e.scrollIntoView({block:'center'})}}", f['sel'])
                    await C.esperar(pg, 250)
                    m = await pg.evaluate(MIDE, [f['sel'], boton])
                    k = f'{W}_{tema}_{modo}'
                    C.ok(R, f'{k}_toast_con_{aviso}', m['vis'] and C.tx(aviso) in (m['texto'] or ''), m)
                    C.ok(R, f'{k}_toast_encima_de_la_hoja', m['arriba'] is True, m)
                    C.ok(R, f'{k}_nada_fuera_de_pantalla', m['sw'] <= m['w'] and m['toast'] and m['toast'][0] >= 0 and m['toast'][2] <= m['w'] + .5, m)
                    C.ok(R, f'{k}_la_hoja_sigue_abierta_con_el_campo_y_guardar', m['campo'] is not None and m['boton'] is not None, m)
                    C.ok(R, f'{k}_toast_no_tapa_el_campo_ni_guardar', m['toast'] and m['campo'] and m['boton'] and not cruza(m['toast'], m['campo'])
                         and not cruza(m['toast'], m['boton']), m)
                    R[f'errores_{k}'] = errs; await ctx.close()
        return R
    return fn


CASOS = [(f'm28_{nm}', c_hoja(nm)) for nm in HOJAS]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/bu_medidas.py (spec 6bu.15 punto 28)')
