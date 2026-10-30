import asyncio, json
from playwright.async_api import async_playwright
from maqp import *
JAR="()=>{const j=document.getElementById('jarHero');j.insertAdjacentHTML('beforeend','<p class=\"body\" style=\"text-align:center;margin:10px 0 0;font-weight:600\">Este mes bajaste 22 h</p>')}"
FONDO='''<section class="card" id="mkf"><div class="eyebrow">Tu ahorro de emergencia</div><div class="big" style="margin-top:6px">₡1,800,000</div><p class="money">2.2 meses de lo básico</p>
<div style="display:flex;gap:4px;margin:14px 0 6px">'''+''.join(f'<span style="flex:1;height:14px;border-radius:999px;background:var(--hair);overflow:hidden"><i style="display:block;height:100%;width:{w}%;background:var(--green)"></i></span>' for w in (100,100,20))+'''</div>
<div style="display:flex;justify-content:space-between;font-size:.8125rem;color:var(--muted);font-weight:600"><span>1 mes ✓</span><span>2 meses ✓</span><span>3 meses</span></div>
<div class="cajitas papel" style="margin-top:14px"><div class="cajita"><span class="eyebrow">Siguiente paso: 3 meses</span><span class="num">₡600,000</span><span class="sub">faltan · ago. 2027</span></div><div class="cajita"><span class="eyebrow">Entradas y salidas</span><span class="num">4</span><span class="chev" aria-hidden="true">›</span></div></div></section>'''
LOGROS='<section class="card" id="mklog" style="padding-block:6px"><button class="door" style="border:0"><span>Tus logros</span><span style="margin-left:auto;margin-right:8px;color:var(--muted)">8 de 26</span><span class="chev">›</span></button></section>'
PROG_JS="h=>{document.getElementById('stkCard').outerHTML=h}"
async def main():
  async with async_playwright() as p:
    br=await p.chromium.launch(executable_path='/opt/pw-browsers/chromium')
    res={}
    for theme in ('light','dark'):
      # Progreso propuesto: tarrito + bajaste + D + ahorro + logros en una fila + historial
      js="()=>{(%s)();const s=document.getElementById('stkCard');s.outerHTML=%s;document.getElementById('mk').insertAdjacentHTML('afterend',%s)}"%(JAR,json.dumps(LOGROS),json.dumps(FONDO))
      r=await shot(br,'eq-progreso',D(HOY),theme,'Progreso propuesto · equilibrio · «Este mes bajaste 22 h» es de ilustración',full=True,extra_js=js); res[r['f']]=r['H']
      # Tu plata propuesta
      js2='''()=>{const f=document.getElementById('fundCard');[4,5,7].forEach(i=>f.children[i].style.display='none');f.insertAdjacentHTML('beforeend','<button class="door"><span>Cómo va tu ahorro</span><span class="chev">›</span></button>');
      const y=document.getElementById('yearlyCard');[2,4,5,6].forEach(i=>y.children[i].style.display='none');y.children[7].insertAdjacentHTML('beforebegin','<button class="door"><span>Ver los 3 gastos del año</span><span class="chev">›</span></button>')}'''
      r=await shot(br,'eq-tuplata',None,theme,'Tu plata propuesta · equilibrio',tabname='savings',full=True,extra_js=js2); res[r['f']]=r['H']
      r=await shot(br,'eq-tuplata-ahora',None,theme,'Tu plata hoy (v7.80.2)',tabname='savings',full=True); res[r['f']]=r['H']
      r=await shot(br,'eq-progreso-ahora',None,theme,'Progreso hoy (v7.80.2)',tabname='progress',full=True); res[r['f']]=r['H']
    js3='''()=>{const w=document.getElementById('wayMini');w.innerHTML='<span class="eyebrow" style="min-height:42px">Se va primero</span><span class="num">feb. 2027</span><span class="sub">Tarjeta BAC</span><span class="chev" aria-hidden="true">›</span>'}'''
    for th in ('light','dark'):
      r=await shot(br,'eq-hoy',None,th,'Hoy propuesto · misma cantidad de cajitas',tabname='today',full=False,extra_js=js3); res[r['f']]=r['H']
    print(json.dumps(res))
    await br.close()
asyncio.run(main())
