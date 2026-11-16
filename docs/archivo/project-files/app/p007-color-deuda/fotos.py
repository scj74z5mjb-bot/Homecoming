"""P007 · el color de cada deuda en sus barritas: fotos a 440×956 (deviceScaleFactor 2), de día y de noche.

HOY es la app tal como está. D, E y G son MAQUETAS: se cambia solo la página abierta (estilos y HTML con JS desde Playwright);
app/index.html no se toca. Datos: «Datos de ejemplo» (loadDemo('base'): Tarjeta, Préstamo Popular, Carro) y, para HOY-grupos,
el PRO prendido con los 5 grupos de fábrica y 4 gastos inventados. Reloj fijo: 28 oct 2026 (el de pruebas/v780).

Colores de las maquetas (todos tokens que ya existen; no hay colores nuevos):
  D y E · paleta de los grupos (--g-*): Tarjeta Rosado (la persona lo cambió; de fábrica sería Dorado), Préstamo Popular Verde, Carro Celeste.
          D6 y D7: Tarjeta en Violeta y en Verde (los dos colores más débiles de noche contra el riel), con el riel de hoy.
          D8: Tarjeta en Violeta con el riel propuesto (fondo --ink y borde de 1 px --hair; son tokens que ya existen).
  H     · los 6 colores del anillo (--ring-*), fijos: de fábrica, los de hoy (Carro ring-1, Préstamo ring-2, Tarjeta ring-3); la persona
          escoge ring-6 para Tarjeta. Los nombres Azul, Naranja y Morado son texto nuevo.
  G     · sin elegir: el color que cada deuda ya tiene hoy en el anillo (--ring-*), pero fijo: Carro ring-1, Préstamo ring-2, Tarjeta ring-3.
Los textos marcados «texto nuevo» en PROPUESTA.md salen aquí escritos a mano (no están en el diccionario).

Uso: python3 fotos.py [carpeta-de-salida]   (WT=/tmp/claude-0/wt007 por defecto; CHROME=… o el Chromium 1243 del contenedor)
"""
import asyncio, os, sys
WT = os.environ.get('WT', '/tmp/claude-0/wt007')
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
sys.argv[1:] = [os.path.join(WT, 'app')]
sys.path.insert(0, os.path.join(WT, 'pruebas', 'v7100'))
from _v7100 import abrir, ejemplo, ir, base_vacia, esperar, async_playwright  # noqa: E402
CH = os.environ.get('CHROME') or '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome'

PRO = ("S.pro={on:true,g:[{id:'x1',d:'2026-10-26',a:120000,k:'comida',m:'',src:'mano'},{id:'x2',d:'2026-10-27',a:210000,k:'casa',m:'',src:'mano'},"
       "{id:'x3',d:'2026-10-27',a:30000,k:'pasajes',m:'',src:'mano'},{id:'x4',d:'2026-10-27',a:95000,k:'gustos',m:'',src:'mano'}],q:{on:false,a:0},"
       "grp:[{id:'casa',n:'',a:300000,c:'dorado'},{id:'comida',n:'',a:250000,c:'verde'},{id:'pasajes',n:'',a:100000,c:'celeste'},"
       "{id:'familia',n:'',a:60000,c:'rosado'},{id:'gustos',n:'',a:90000,c:'violeta'}]};S.essentials=800000;S.proTour=true;")

COL_DE = {'d1': 'var(--g-rosado)', 'd2': 'var(--g-verde)', 'd3': 'var(--g-celeste)'}
COL_G = {'d1': 'var(--ring-3)', 'd2': 'var(--ring-2)', 'd3': 'var(--ring-1)'}

def css_barras(col):
    return ''.join(f'.dcar-card[data-id="{k}"] .dcar-bar i{{background:{v}}}' for k, v in col.items())
# el anillo, sus puntitos y «Tu lista» leen --ring-1..3 por saldo (Carro, Préstamo, Tarjeta): se les da el color de cada deuda
ANILLO_DE = ':root,:root.light,:root[data-theme="light"]{--ring-1:var(--g-celeste);--ring-2:var(--g-verde);--ring-3:var(--g-rosado)}'

FILA_COLOR = r"""()=>{const R=document.getElementById('dvRows');const d=document.createElement('div');d.className='runway';
  d.innerHTML='<span>Color</span><strong style="display:flex;align-items:center;color:var(--accent)"><span class="bg-dot" style="--c:var(--g-rosado);width:14px;height:14px;margin-right:8px"></span>Rosado<span aria-hidden="true" style="margin-left:10px;font-weight:400;font-size:1.375rem;line-height:1;opacity:.75">›</span></strong>';
  R.appendChild(d);}"""

# la hoja de colores de los grupos (shBgColor) sin la parte del emoji; abajo, la tarjeta de la deuda como se vería
HOJA_COLOR = r"""()=>{const C=[['dorado','Dorado',''],['verde','Verde','en Préstamo Popular'],['celeste','Celeste','en Carro'],['rosado','Rosado',''],['violeta','Violeta','']];
  const b=C.map(([k,n,u])=>`<button class="bg-c${k==='rosado'?' on':''}" aria-pressed="${k==='rosado'}"><span class="bg-ci" style="--c:var(--g-${k})"></span><span>${n}</span>${u?`<span class="bg-cu">${u}</span>`:''}</button>`).join('');
  const card=document.querySelector('.dcar-card[data-id="d1"]').outerHTML.replace('<button','<div').replace(/<\/button>$/,'</div>');
  openSheet(`<h3>Color de Tarjeta</h3><p class="hint">Va en su barrita, en el anillo y en Tu lista.</p><div class="bg-cs" role="group">${b}</div><div class="dcar solo" style="margin:4px 0 18px;padding:0;overflow:visible">${card}</div><div class="btnrow"><button class="btn wide">Listo</button></div>`,{k:'p007'});
  fitCu(document.getElementById('sheetBody'));}"""

RIEL = '.dcar-bar{background:var(--ink);box-shadow:inset 0 0 0 1px var(--hair)}'

# H: la misma hoja con los 6 colores del anillo, en 2 filas de 3 (en 6 columnas, «en Préstamo Popular» se corta a «en…» a 440 px)
HOJA_COLOR_H = r"""()=>{const C=[['1','Azul','en Carro'],['2','Naranja','en Préstamo Popular'],['3','Verde',''],['4','Morado',''],['5','Dorado',''],['6','Rosado','']];
  const b=C.map(([k,n,u])=>`<button class="bg-c${k==='6'?' on':''}" aria-pressed="${k==='6'}"><span class="bg-ci" style="--c:var(--ring-${k})"></span><span>${n}</span>${u?`<span class="bg-cu">${u}</span>`:''}</button>`).join('');
  const card=document.querySelector('.dcar-card[data-id="d1"]').outerHTML.replace('<button','<div').replace(/<\/button>$/,'</div>');
  openSheet(`<h3>Color de Tarjeta</h3><p class="hint">Va en su barrita, en el anillo y en Tu lista.</p><div class="bg-cs" role="group" style="grid-template-columns:repeat(3,minmax(0,1fr));row-gap:10px">${b}</div><div class="dcar solo" style="margin:4px 0 18px;padding:0;overflow:visible">${card}</div><div class="btnrow"><button class="btn wide">Listo</button></div>`,{k:'p007h'});
  fitCu(document.getElementById('sheetBody'));}"""

# E: los mismos 5 colores dentro de «Cambiar» (el formulario de la deuda), debajo del nombre
FORM_COLOR = r"""()=>{const C=[['dorado','Dorado',''],['verde','Verde','en Préstamo Popular'],['celeste','Celeste','en Carro'],['rosado','Rosado',''],['violeta','Violeta','']];
  const b=C.map(([k,n,u])=>`<button class="bg-c${k==='rosado'?' on':''}" aria-pressed="${k==='rosado'}"><span class="bg-ci" style="--c:var(--g-${k})"></span><span>${n}</span>${u?`<span class="bg-cu">${u}</span>`:''}</button>`).join('');
  const nm=document.getElementById('dName').parentElement;const w=document.createElement('div');w.innerHTML=`<label>Color</label><div class="bg-cs" role="group" style="margin-bottom:4px">${b}</div>`;
  nm.after(w);document.getElementById('dName').blur();fitCu(document.getElementById('sheetBody'));}"""

def marca(letra, donde='arriba'):
    # arriba: a 76 px, debajo del encabezado, para no tapar el engranaje de Ajustes; abajo: en las hojas, sobre el espacio vacío del final
    pos = 'top:76px;right:18px' if donde == 'arriba' else 'bottom:8px;right:18px'
    return f"""()=>{{const L=document.createElement('div');L.textContent={letra!r};L.style.cssText='position:fixed;{pos};z-index:99999;font:900 {'72' if len(letra) <= 2 else '56'}px/1 system-ui,sans-serif;color:#fff;background:#C0392B;border-radius:20px;padding:8px 22px;box-shadow:0 4px 14px rgba(0,0,0,.35);pointer-events:none';document.body.appendChild(L);}}"""

async def pagina(b, tema, pro=False):
    ctx, pg, errs = await abrir(b, 440, 956, base_vacia(), tema)
    await ejemplo(pg, tips={'today': True, 'debts': True, 'money': True, 'progress': True, 'savings': True}, ajuste=PRO if pro else '')
    await pg.add_style_tag(content='#toast{display:none!important}')
    return ctx, pg, errs

async def escena(b, tema, nombre, letra, pasos, pro=False, donde='arriba'):
    ctx, pg, errs = await pagina(b, tema, pro)
    for p in pasos:
        if isinstance(p, tuple) and p[0] == 'css':
            await pg.add_style_tag(content=p[1])
        elif isinstance(p, tuple) and p[0] == 'tab':
            await ir(pg, p[1]); await esperar(pg, 900)
        elif isinstance(p, tuple) and p[0] == 'scroll':
            await pg.evaluate("(s)=>{const e=document.querySelector(s);window.scrollTo(0,e.getBoundingClientRect().top+scrollY-20)}", p[1])
        else:
            await pg.evaluate(p)
        await esperar(pg, 700)
    await pg.evaluate(marca(letra, donde)); await esperar(pg, 300)
    archivo = os.path.join(OUT, f'{nombre}-{"dia" if tema == "light" else "noche"}.png')
    await pg.screenshot(path=archivo)
    print(archivo, 'errores de consola:', errs or 'ninguno')
    await ctx.close()

ESCENAS = [
    ('HOY-deudas', 'HOY', [('tab', 'debts')], False, 'arriba'),
    ('HOY-grupos', 'HOY', [('tab', 'savings'), ('scroll', '#bgCard')], True, 'arriba'),
    ('HOY-anillo', 'HOY', [('tab', 'debts'), "shTotal()"], False, 'abajo'),
    ('HOY-tu-lista', 'HOY', [('tab', 'progress'), ('scroll', '#tuLista')], False, 'arriba'),
    ('HOY-hoja-deuda', 'HOY', [('tab', 'debts'), "shHist('d1')"], False, 'abajo'),
    ('HOY-camino', 'HOY', [('tab', 'progress')], False, 'arriba'),
    ('D1-deudas', 'D', [('css', css_barras(COL_DE) + ANILLO_DE), ('tab', 'debts')], False, 'arriba'),
    ('D2-hoja-deuda', 'D', [('tab', 'debts'), "shHist('d1')", FILA_COLOR], False, 'abajo'),
    ('D3-hoja-color', 'D', [('css', css_barras(COL_DE)), ('tab', 'debts'), HOJA_COLOR], False, 'arriba'),
    ('D4-anillo', 'D', [('css', ANILLO_DE), ('tab', 'debts'), "shTotal()"], False, 'abajo'),
    ('D5-tu-lista', 'D', [('css', ANILLO_DE), ('tab', 'progress'), ('scroll', '#tuLista')], False, 'arriba'),
    ('D6-violeta', 'D', [('css', css_barras({'d1': 'var(--g-violeta)', 'd2': 'var(--g-verde)', 'd3': 'var(--g-celeste)'})), ('tab', 'debts')], False, 'arriba'),
    ('D7-verde', 'D', [('css', css_barras({'d1': 'var(--g-verde)', 'd2': 'var(--g-dorado)', 'd3': 'var(--g-celeste)'})), ('tab', 'debts')], False, 'arriba'),
    ('D8-riel-arreglado', 'D', [('css', css_barras({'d1': 'var(--g-violeta)', 'd2': 'var(--g-verde)', 'd3': 'var(--g-celeste)'}) + RIEL), ('tab', 'debts')], False, 'arriba'),
    ('H1-hoja-color', 'H', [('css', css_barras({'d1': 'var(--ring-6)', 'd2': 'var(--ring-2)', 'd3': 'var(--ring-1)'})), ('tab', 'debts'), HOJA_COLOR_H], False, 'arriba'),
    ('E1-cambiar', 'E', [('tab', 'debts'), "shDebt('d1')", FORM_COLOR], False, 'abajo'),
    ('G1-deudas', 'G', [('css', css_barras(COL_G)), ('tab', 'debts')], False, 'arriba'),
]

async def main():
    solo = [x for x in os.environ.get('SOLO', '').split(',') if x]
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CH)
        for tema in ('light', 'dark'):
            for nombre, letra, pasos, pro, donde in ESCENAS:
                if solo and nombre not in solo: continue
                await escena(b, tema, nombre, letra, pasos, pro, donde)
        await b.close()

asyncio.run(main())
