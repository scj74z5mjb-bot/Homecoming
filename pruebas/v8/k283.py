"""v8 · spec 6v8.128 (K283; Wil 1 dic 22:31:25Z, tarjeta cmsg_0133ZathTTJuAGqCPyYETvPG1vLtb9mn7zS1fGF7i7tgue, «1. «según tus pagos»»):
la línea bajo el total de la hoja «Tus intereses» (`int_lab`, #intHero .hint) dice «en intereses este año, según tus pagos» y en inglés
«in interest this year, based on your payments»; la frase vieja no sale; sin pagos este año sigue «Todavía no anotaste pagos este año.»
(int_none, sin cambio). A 320 y 440, de día y de noche, ES y EN: la línea entera dentro de la pantalla, sin cortar (scrollWidth ≤ clientWidth)
y sin salirse por la derecha. Falla con aed86806 (la frase vieja). Uso (desde pruebas/): CHROME=… python3 v8/k283.py (APPDIR=copia).
Usa assert; solo Chromium; no comprobado en iPhone.
"""
import os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v7116'))
import _c116 as C  # noqa: E402

RELOJ = '2026-11-13T10:00:00-06:00'
NUEVA = {'es': 'en intereses este año, según tus pagos', 'en': 'in interest this year, based on your payments'}
VIEJA = {'es': 'de lo que anotaste', 'en': 'from what you logged'}
NONE = {'es': 'Todavía no anotaste pagos este año.', 'en': "You haven't logged any payments this year yet."}
LEER = """()=>{const h=document.querySelector('#intHero');if(!h)return null;const p=h.querySelector('p.hint'),r=p.getBoundingClientRect(),s=document.querySelector('.sheet.open')||document.body;
 return {txt:p.textContent,todo:(s.innerText||'').replace(/\\s+/g,' '),izq:r.left,der:r.right,arriba:r.top,abajo:r.bottom,ancho:innerWidth,alto:innerHeight,
  corta:p.scrollWidth>p.clientWidth+1,lineas:Math.round(r.height/parseFloat(getComputedStyle(p).lineHeight||'20'))}}"""


def est(pagos=True):
    d = C.deuda('t1', 'Tarjeta', 'card', 353524, 12000, 10, apr=36)
    ps = [C.pago('p1', 't1', '2026-11-04', 25000, interest=10606)] if pagos else []
    return C.estado([d], ps, budget=25000, salary=900000)


async def linea(b):
    R = {'errores': []}
    for lang in ('es', 'en'):
        for W in (320, 440):
            for tema in ('light', 'dark'):
                ctx, pg, errs = await C.abrir(b, est(), reloj=RELOJ, lang=lang, W=W, H=956 if W == 440 else 568, tema=tema, fijo=True)
                await pg.evaluate("()=>shInt()"); await C.esperar(pg, 600)
                r = await pg.evaluate(LEER); k = f'{lang}_{W}_{tema}'; R[k] = r
                C.ok(R, f'{k}_texto', r is not None and r['txt'] == NUEVA[lang] and VIEJA[lang] not in r['todo'], r and r['txt'])
                C.ok(R, f'{k}_cabe', r is not None and not r['corta'] and r['izq'] >= 0 and r['der'] <= r['ancho'] and r['abajo'] <= r['alto'], r)
                R['errores'] += errs[:3]; await ctx.close()
    return R


async def sin_pagos(b):
    R = {'errores': []}
    for lang in ('es', 'en'):
        ctx, pg, errs = await C.abrir(b, est(False), reloj=RELOJ, lang=lang, fijo=True)
        await pg.evaluate("()=>shInt()"); await C.esperar(pg, 600)
        t = await pg.evaluate("()=>((document.querySelector('.sheet.open')||document.body).innerText||'').replace(/\\s+/g,' ')")
        C.ok(R, f'{lang}_int_none_igual', NONE[lang] in t and NUEVA[lang] not in t, t[:200])
        R['errores'] += errs[:3]; await ctx.close()
    return R


if __name__ == '__main__':
    C.correr([('linea', linea), ('sin_pagos', sin_pagos)], 'k283')
