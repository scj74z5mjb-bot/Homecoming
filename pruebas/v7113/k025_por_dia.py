"""v7113/k025_por_dia.py · K025 (fila de fable-cierre/decisiones.md): la cajita «Por día» de Tu plata con «Lo que te queda» de ₡12,890,300.
Spec 6q.8 («1 A · Sin «unos»»: la cajita «Por día» dice «₡1,300», sin «unos»; la hoja sigue con «Redondeado» · «unos {amount}»), 6o.1 (C1, C2: «Por día» =
lo que te queda ÷ los días del período, hacia abajo, y hacia abajo a la centena en colones) y la regla de que ningún número se corta ni se sale de su cajita
(CLAUDE.md, Diseño: nada fuera de pantalla a 390, 360 y 320 px; el spec de la v7.64 hizo que el número se ajuste solo).

Datos: salario ₡15,000,000, lo básico ₡2,109,700, ahorro ₡0, sin deudas ni gastos del año, PRO apagado, día de pago 24, reloj miércoles 28 oct 2026 (el
período 24 oct a 24 nov son 31 días) → «Lo que te queda» ₡12,890,300 (15,000,000 − 2,109,700). «Por día»: 12,890,300 ÷ 31 = 415,816.1 → 415,816 → hacia
abajo a la centena ₡415,800 (cuenta escrita aquí). En colones; el símbolo y el formato son los mismos en ES y EN.

Casos (SOLO=id):
  numeros   a 320, 360, 390 y 440 px de ancho × ES y EN × día y noche (16 combinaciones):
            · control: «Lo que te queda» dice ₡12,890,300 y la cajita «Por día» (`#mnDay`) existe;
            · el número de la cajita es «₡415,800» exacto, y el texto de la cajita no trae «unos», «about» ni «~» (6q.8 1 A);
            · el número entero se ve: su texto cabe (scrollWidth <= clientWidth), en un solo renglón, dentro de su cajita (la caja del texto no pasa el borde
              de la cajita) y dentro de la pantalla; ningún ancestro hasta la cajita lo recorta;
            · lo mismo para «Lo que te queda» (₡12,890,300, el número más largo de la pantalla) dentro de su tarjeta;
            · la página no se desborda (scrollWidth del documento <= ancho); sin errores de consola.
  control   la cuenta de arriba, sin navegador.

Prueba de que puede fallar (copias de app/index.html con UN cambio; APPDIR=carpeta; v7.113 d3c3c650, Chromium 1243):
  | mutante | cambio | resultado |
  | M1 | `cajita('mnDay','perday','',t('day_eb'),money(dy),t('day_sub'))` → `…,t('day_about',{amount:money(dy)}),…` («unos ₡415,800» / «about ₡415,800») | falla en las 16 combinaciones: numero_exacto y sin_unos |
  | M2 | CSS al final del primer <style>: `#mnDay .num{max-width:4ch;overflow:hidden}` (el número se corta) | falla en las 16 combinaciones: el_numero_cabe_sin_cortarse (scrollWidth > clientWidth) |
Con la v7.113 sin cambio pasa. Se corre también con la letra angosta:  FONTCONFIG_FILE=$PWD/letra-angosta.conf python v7113/k025_por_dia.py   (desde pruebas/)

Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome ;  python v7113/k025_por_dia.py   (APPDIR=/ruta/copia; SOLO=numeros)
Solo Chromium; la letra de Apple (SF Pro) no está: no comprobado en iPhone.
"""
import asyncio, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _k import (abrir, ir, esperar, ok, correr, async_playwright, CHROME, est_base, cifra, plata)  # noqa: E402

SAL, ESS = 15000000, 2109700
QUEDA = SAL - ESS                      # 12,890,300
DIAS = 31                              # 24 oct a 24 nov
POR_DIA = (QUEDA // DIAS) // 100 * 100  # 415,800 (hacia abajo, a la centena)
ANCHOS = [(320, 568), (360, 740), (390, 844), (440, 956)]

MEDIR_JS = r"""()=>{const N=s=>(s||'').replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const rect=r=>({l:r.left,t:r.top,r:r.right,b:r.bottom,w:r.width,h:r.height});
  const med=(caja,sel)=>{if(!caja)return null;const e=caja.querySelector(sel);if(!e)return null;
    const rg=document.createRange();rg.selectNodeContents(e);const cs=[...rg.getClientRects()].filter(x=>x.width>0&&x.height>0);
    const tops=[...new Set(cs.map(x=>Math.round(x.top)))];
    const u=cs.length?{l:Math.min(...cs.map(x=>x.left)),r:Math.max(...cs.map(x=>x.right)),t:Math.min(...cs.map(x=>x.top)),b:Math.max(...cs.map(x=>x.bottom))}:null;
    const cr=caja.getBoundingClientRect(),er=e.getBoundingClientRect();
    // un ancestro (de el número a la cajita) que recorte y deje el texto afuera
    let recorta=false;for(let a=e;a&&a!==caja.parentElement;a=a.parentElement){const s=getComputedStyle(a);if(/hidden|clip/.test(s.overflowX)||/hidden|clip/.test(s.overflow)){const ar=a.getBoundingClientRect();if(u&&(u.l<ar.left-.5||u.r>ar.right+.5))recorta=true}}
    return {texto:N(e.textContent),renglones:tops.length,cabe:e.scrollWidth<=e.clientWidth+1,texto_en_caja:!!u&&u.l>=cr.left-.5&&u.r<=cr.right+.5&&u.t>=cr.top-.5&&u.b<=cr.bottom+.5,
      texto_en_pantalla:!!u&&u.l>=-.5&&u.r<=innerWidth+.5,recorta,caja:rect(cr),num:rect(er),u,fs:getComputedStyle(e).fontSize}};
  const dia=document.getElementById('mnDay'),mc=document.getElementById('moneyCard');
  return {dia:dia?{num:med(dia,'.num'),todo:N(dia.textContent),caja:rect(dia.getBoundingClientRect())}:null,
    queda:mc?{big:med(mc,'.big')}:null,W:innerWidth,doc:document.documentElement.scrollWidth}}"""

NO_UNOS = ('unos', 'about', '~', 'approx')


async def c_control(b):
    R = {}
    ok(R, 'control_queda_12890300', QUEDA == 12890300, QUEDA)
    ok(R, 'control_por_dia_415800', POR_DIA == 415800 and QUEDA // DIAS == 415816, [QUEDA // DIAS, POR_DIA])
    return R


async def c_numeros(b):
    R = {}
    for W, H in ANCHOS:
        for tema in ('light', 'dark'):
            for lang in ('es', 'en'):
                pre = f'{W}_{tema}_{lang}'
                e = est_base(on=False, salary=SAL, essentials=ESS)
                e['fund'] = {'balance': 0, 'monthly': 0}
                ctx, pg, errs = await abrir(b, W, H, e, tema, lang)    # reloj fijo: miércoles 28 oct 2026, 10:00 en Costa Rica
                await ir(pg, 'savings')
                M = await pg.evaluate(MEDIR_JS)
                d, q = M['dia'], M['queda']
                ok(R, f'control_{pre}_hay_cajita_Por_dia', d is not None and d['num'] is not None, d and d['todo'])
                ok(R, f'control_{pre}_lo_que_te_queda_12890300', bool(q and q['big']) and cifra(q['big']['texto']) == QUEDA, q and q['big'] and q['big']['texto'])
                if d and d['num']:
                    n = d['num']
                    ok(R, f'{pre}_numero_exacto_415800', n['texto'] == plata(POR_DIA), n['texto'])
                    ok(R, f'{pre}_sin_unos', not any(x in d['todo'].lower() for x in NO_UNOS), d['todo'])
                    ok(R, f'{pre}_un_solo_renglon', n['renglones'] == 1, n['renglones'])
                    ok(R, f'{pre}_el_numero_cabe_sin_cortarse', n['cabe'] and not n['recorta'], [n['cabe'], n['recorta'], n['fs']])
                    ok(R, f'{pre}_dentro_de_su_cajita', n['texto_en_caja'], [n['u'], n['caja']])
                    ok(R, f'{pre}_dentro_de_la_pantalla', n['texto_en_pantalla'] and d['caja']['l'] >= -.5 and d['caja']['r'] <= M['W'] + .5, [n['u'], d['caja'], M['W']])
                if q and q['big']:
                    g = q['big']
                    ok(R, f'{pre}_queda_un_renglon_y_dentro', g['renglones'] == 1 and g['cabe'] and g['texto_en_caja'] and g['texto_en_pantalla'] and not g['recorta'], g)
                ok(R, f'{pre}_la_pagina_no_se_desborda', M['doc'] <= M['W'], [M['doc'], M['W']])
                if errs:
                    R.setdefault('errores_' + pre, []).extend(errs[:3])
                await ctx.close()
    return R


CASOS = [('control', c_control), ('numeros', c_numeros)]

if __name__ == '__main__':
    asyncio.run(correr(CASOS, 'v7113/k025_por_dia.py (K025, spec 6q.8 1 A y 6o.1)'))
