"""v7113/super.py · spec 6bl.4 (v7.113; Wilmer, 5 nov 06:47:34Z «Super se puede cambiar todo bien sin cajita me gusta como queda», 07:16:17Z
«ok se ve perfecto», y 10 nov 02:28:02Z: que entre en esta versión): la hoja de un gasto anotado del PRO (shGasto, «Súper») vuelve a como era en la
v7.100: el monto grande (`.big.pf-big`) y la fecha debajo (`.pf-date`, que también es `.hint`; texto de dateWords), SIN la cajita «Monto» de 6ba.3
fila 7. Lo demás no cambia: el título, «Grupo» y sus botones, la nota, «Quitar» y «Listo».

Qué exige (regla 12: el estado se arma aquí; de la app solo se llama shGasto(id) para abrir la hoja y dateWords(fecha) para el texto de la fecha, que
el spec nombra; el monto se escribe aquí con el formato del spec 6l T6):
  · `.big.pf-big` existe en la hoja, con el monto del gasto («₡35,000»), y viene antes que la fecha;
  · `.pf-date` (con clase `hint`) existe, con el texto de dateWords(fecha del gasto), debajo del monto;
  · cero cajitas en la hoja: nada con clase `cajita` ni `cajitas`, y no existe #gastoCaj;
  · el título es la nota («Súper») o, sin nota, el nombre del grupo; «Quitar» y «Listo» siguen; los botones de grupo siguen (5 y «Otros»);
  · nada fuera de pantalla a 320 y 390 (ningún elemento de la hoja pasa del borde derecho o izquierdo, y la hoja no se desborda por dentro);
  · en español y en inglés, de día y de noche, y sin errores de consola;
  · los espacios «como en la v7.100» (6bl.4): de día, a 320 y 390, del borde de abajo del título (h3) al de arriba del monto (.pf-big) 6 px, y del
    borde de abajo del monto al de arriba de la fecha (.pf-date) 6 px, ±1 px (getBoundingClientRect). Son los de la v7.100 (039af0cf). Falla con
    818b9c14 (la regla de 14/16 px del título agarraba .pf-big: 14 y 16 px) y pasa desde 6fe76599.
Gastos: x1 «Súper» ₡35,000 (2 oct), x2 sin nota ₡22,500, x3 con monto enorme ₡1,234,567 y una nota larga (el caso más ancho).

Falla con la v7.112: la hoja tiene la cajita «Monto» (#gastoCaj, `.cajita`) y ni `.pf-big` ni `.pf-date`.
Uso (desde pruebas/):  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  python v7113/super.py          SOLO=x1 python v7113/super.py          APP=/ruta/index.html …
Solo Chromium; no comprobado en iPhone.
"""
import asyncio, os, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'v7112'))
import _k063cifras as K  # noqa: E402
from _k063cifras import estado, ok, correr, norm  # noqa: E402

GASTOS = {
    'x1': ('2026-10-02', 35000, 'comida', 'Súper'),
    'x2': ('2026-10-10', 22500, 'gustos', ''),
    'x3': ('2026-10-20', 1234567, 'otros', 'Compra grande en la feria del agricultor de Zapote con la familia'),
}
ESPACIO_V7100 = 6   # px, medido en la v7.100 (039af0cf) a 320 y 390: título → monto y monto → fecha
GRP = [('casa', 190000, 'dorado'), ('comida', 120000, 'verde'), ('pasajes', 50000, 'celeste'), ('familia', 0, 'rosado'), ('gustos', 40000, 'violeta')]


def estado_s(lang, tema):
    e = estado([], 0, lang=lang, tema=tema, salary=2000000, essentials=400000, payday=30)
    e['pro'] = {'on': True, 'q': {'on': False, 'a': 0}, 'grp': [{'id': i, 'n': '', 'a': a, 'c': c} for i, a, c in GRP],
                'g': [{'id': i, 'd': d, 'a': a, 'k': k, 'm': m, 'src': 'mano'} for i, (d, a, k, m) in GASTOS.items()]}
    return e


MEDIR = """()=>{const N=s=>String(s==null?'':s).replace(/[\\u00a0\\u202f]/g,' ').replace(/\\s+/g,' ').trim();
 const b=document.getElementById('sheetBody'),sh=document.getElementById('sheet'),W=innerWidth;
 const big=b&&b.querySelector('.big.pf-big'),dt=b&&b.querySelector('.pf-date');
 const fuera=[];if(sh)sh.querySelectorAll('*').forEach(e=>{const r=e.getBoundingClientRect();if(!r.width||!r.height)return;const cs=getComputedStyle(e);
   if(cs.visibility==='hidden'||cs.display==='none')return;if(r.right>W+0.5||r.left<-0.5)fuera.push([e.tagName+'.'+e.className,Math.round(r.left),Math.round(r.right)])});
 const rb=big&&big.getBoundingClientRect(),rd=dt&&dt.getBoundingClientRect();
 return {abierta:!!sh&&sh.classList.contains('open'),titulo:b&&b.querySelector('h3')?N(b.querySelector('h3').innerText):null,
   big:big?N(big.innerText):null,fecha:dt?N(dt.innerText):null,fechaEsHint:!!dt&&dt.classList.contains('hint'),
   bigAntes:!!(big&&dt&&(big.compareDocumentPosition(dt)&Node.DOCUMENT_POSITION_FOLLOWING)),
   fechaDebajo:!!(rb&&rd&&rd.top>=rb.bottom-1),
   cajitas:b?b.querySelectorAll('.cajita,.cajitas').length:-1,gastoCaj:!!document.getElementById('gastoCaj'),
   chips:b?b.querySelectorAll('.pf-grid .chip').length:0,
   quitar:!![...(b?b.querySelectorAll('button'):[])].find(x=>x.dataset.action==='pf-rm'),
   listo:!![...(b?b.querySelectorAll('button'):[])].find(x=>x.dataset.action==='sheet-back'),
   fuera,sw:b?b.scrollWidth:null,cw:b?b.clientWidth:null,W,
   h3b:b&&b.querySelector('h3')?b.querySelector('h3').getBoundingClientRect().bottom:null,bigT:rb?rb.top:null,bigB:rb?rb.bottom:null,dtT:rd?rd.top:null}}"""


def monto(n, cur='₡'):
    return cur + f'{n:,}'


NOMBRE_GRUPO = {'es': {'comida': 'Comida', 'gustos': 'Gustitos', 'otros': 'Otros'}, 'en': None}


async def abrir_hoja(pg, id_):
    await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await pg.wait_for_timeout(200)
    await pg.evaluate("i=>{shGasto(i)}", id_); await pg.wait_for_timeout(500)


async def un_gasto(N, R, id_, lang, tema, W, H):
    d, a, k, m = GASTOS[id_]
    pg = await N.abrir(estado_s(lang, tema), W=W, H=H, caso=f'{id_}')
    await abrir_hoja(pg, id_)
    v = await pg.evaluate(MEDIR)
    dw = norm(await pg.evaluate("f=>dateWords(f)", d))
    key = f'{id_}_{lang}_{tema}_{W}'
    info = {x: v[x] for x in ('titulo', 'big', 'fecha', 'fechaEsHint', 'cajitas', 'gastoCaj', 'fuera')}
    info['dateWords'] = dw
    ok(R, key + '_abierta', v['abierta'], info)
    ok(R, key + '_big', v['big'] == monto(a), info)                      # .big.pf-big con el monto
    ok(R, key + '_fecha', v['fecha'] is not None and v['fecha'] == dw and re.search(r'\d', v['fecha'] or ''), info)   # .pf-date con la fecha en palabras
    ok(R, key + '_fecha_hint', v['fechaEsHint'], info)
    ok(R, key + '_orden', v['bigAntes'] and v['fechaDebajo'], info)       # el monto arriba y la fecha debajo
    ok(R, key + '_cero_cajitas', v['cajitas'] == 0 and not v['gastoCaj'], info)
    ok(R, key + '_titulo', (v['titulo'] == m) if m else bool(v['titulo']), info)
    ok(R, key + '_lo_demas', v['chips'] == 6 and v['quitar'] and v['listo'], {'chips': v['chips'], 'quitar': v['quitar'], 'listo': v['listo']})
    ok(R, key + '_sin_desborde', not v['fuera'] and v['sw'] <= v['cw'] + 1, {'fuera': v['fuera'][:5], 'sw': v['sw'], 'cw': v['cw']})
    if tema == 'light':
        # spec 6bl.4 «como en la v7.100» (039af0cf): título → monto 6 px y monto → fecha 6 px, ±1 px, a 320 y 390, de día
        e1 = None if v['h3b'] is None or v['bigT'] is None else round(v['bigT'] - v['h3b'], 2)
        e2 = None if v['bigB'] is None or v['dtT'] is None else round(v['dtT'] - v['bigB'], 2)
        esp = {'titulo_a_monto': e1, 'monto_a_fecha': e2}
        ok(R, key + '_espacio_titulo_a_monto_6px', e1 is not None and abs(e1 - ESPACIO_V7100) <= 1, esp)
        ok(R, key + '_espacio_monto_a_fecha_6px', e2 is not None and abs(e2 - ESPACIO_V7100) <= 1, esp)
        R['espacios_' + key] = esp
    R['visto_' + key] = {'titulo': v['titulo'], 'big': v['big'], 'fecha': v['fecha'], 'cajitas': v['cajitas'], 'gastoCaj': v['gastoCaj']}


def caso(id_):
    async def f(N, R):
        for lang, tema in (('es', 'light'), ('en', 'dark'), ('es', 'dark'), ('en', 'light')):
            for W, H in ((320, 568), (390, 844)):
                await un_gasto(N, R, id_, lang, tema, W, H)
    return f


CASOS = [(i, caso(i)) for i in GASTOS]

if __name__ == '__main__':
    asyncio.run(correr(CASOS, 'super'))
