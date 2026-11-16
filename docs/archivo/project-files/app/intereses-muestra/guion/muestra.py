"""Maqueta de 6bf: inyecta la fila de Progreso y la hoja «Lo que pagaste en intereses» en una copia de la app. Solo visual.
Los números vienen de NUM (numeros.json del otro agente, mapeado por mapa.py) o de marcadores."""
import asyncio, os, json, sys
from playwright.async_api import async_playwright
from PIL import Image
D='/tmp/claude-0/-home-user-Homecoming/c43a8b4e-cb5a-503e-9624-ffde2cc8914c/scratchpad'
APP='file://'+D+'/muestra/index.html'
OUT=os.environ.get('OUT', D+'/mk/out')
os.makedirs(OUT, exist_ok=True)
NUM=json.load(open(os.environ.get('NUM', D+'/mk/num.json')))

T={'es':dict(row='Intereses en\u00a0{y}',h='Lo que pagaste en intereses',lab='en intereses este año, de lo que anotaste',
  sec='Lo que te ahorrás con tu plan',slab='menos en intereses que pagando solo el mínimo',plan='Con tu plan',min='Solo el mínimo',end='Terminás',
  note='Desde hoy hasta terminar. «Solo el mínimo» es pagar cada mes los mínimos de hoy, sin pasar a otra deuda lo que queda libre.',
  never='Con solo el mínimo, {nombre} no termina: los intereses le ganan al pago.',none='Todavía no anotaste pagos este año.'),
 'en':dict(row='Interest in\u00a0{y}',h='What you paid in interest',lab='in interest this year, from what you logged',
  sec='What your plan saves you',slab='less interest than paying only the minimum',plan='With your plan',min='Only the minimum',end='You finish',
  note='From today until you finish. “Only the minimum” means paying today’s minimums every month, without moving what frees up to another debt.',
  never='', none='')}

CSS="""#intRow{margin-top:18px;margin-bottom:12px}#intRow .door>.chev{margin-right:23px}
#sheet .mx-runs .int-endrow{flex-direction:column;align-items:stretch;gap:6px}
#sheet .int-l{display:flex;justify-content:space-between;align-items:baseline;gap:12px;font-size:.9375rem}
#sheet .int-l>span{color:var(--muted);white-space:nowrap;flex:none}#sheet .mx-runs .int-l>strong{font-variant-numeric:tabular-nums;text-align:right;white-space:normal}
#sheet .int-note{color:var(--muted);margin:14px 0 0}
#sheet .int-never{margin:10px 0 0}"""

INJ=r"""(a)=>{const [N,L,variant]=a;
 if(!document.getElementById('intCss')){const s=document.createElement('style');s.id='intCss';s.textContent=a[3];document.head.appendChild(s);}
 if(!PANT.includes('intereses'))PANT.push('intereses');
 const my=n=>n>0?tlIn(n):'—', M=x=>money(x);
 const yr=M(variant==='sinpagos'?N.y0:N.year);
 window.intRowHTML=()=>`<div class="doors" id="intRow">${door('intereses',L.row.replace('{y}',N.yearNum),'','',yr)}</div>`;
 window.shInt=()=>{
  const top=variant==='sinpagos'
   ? mxHero(L.none,M(N.y0),'','','intHero','',true)
   : `${mxHero(L.lab,M(N.year),'','','intHero','',true)}<div class="mx-runs" id="intRows">${N.rows.map(r=>mxRun(esc(r[0]),M(r[1]))).join('')}</div>`;
  const sav=variant==='notermina'
   ? `<p class="body int-never" id="intNever">${L.never.replace('{nombre}',esc(N.neverName))}</p>`
   : `${mxHero(L.slab,M(N.save),'','','intSave','margin-top:4px',true)}<div class="mx-runs" id="intCmp">${mxRun(L.plan,M(N.planInt))}${mxRun(L.min,M(N.minInt))}<div class="runway int-endrow"><span>${L.end}</span><div class="int-l"><span>${L.plan}</span><strong>${my(N.planMeses)}</strong></div><div class="int-l"><span>${L.min}</span><strong>${my(N.minMeses)}</strong></div></div></div>`;
  openSheet(`<h3>${L.h}</h3>${top}<div class="mx-sec"><strong>${L.sec}</strong></div>${sav}<p class="hint int-note">${L.note}</p>`,{k:'intereses',f:shInt});};
 const v=document.getElementById('view'),pc=document.getElementById('paysCard');
 if(pc&&!document.getElementById('intRow'))pc.insertAdjacentHTML('afterend',intRowHTML());
 const r=document.querySelector('#intRow .door');if(r)r.onclick=e=>{e.stopPropagation();shInt();};
}"""

MED=r"""()=>{const sh=document.getElementById('sheet'),B=document.getElementById('sheetBody'),de=document.documentElement,o={doc_sw:de.scrollWidth,doc_cw:de.clientWidth,sheet_sw:sh.scrollWidth,sheet_cw:sh.clientWidth,body_sw:B.scrollWidth,body_cw:B.clientWidth,problemas:[]};
 const br=B.getBoundingClientRect();
 B.querySelectorAll('*').forEach(e=>{const r=e.getBoundingClientRect();if(r.width&&(r.right>br.right+0.5||r.left<br.left-0.5))o.problemas.push('fuera: '+e.tagName+'.'+e.className+' '+e.textContent.slice(0,30)+' '+r.left.toFixed(1)+'..'+r.right.toFixed(1));if(e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).overflow!=='visible')o.problemas.push('cortado: '+e.tagName+'.'+e.className);});
 o.filas=[...B.querySelectorAll('.mx-runs .runway:not(.int-endrow), .int-l')].map(w=>{const s=w.children[0].getBoundingClientRect(),g=w.children[1].getBoundingClientRect();return {txt:w.innerText.replace(/\n/g,' | '),hueco:+(g.left-s.right).toFixed(1),alto:+w.getBoundingClientRect().height.toFixed(1)};});
 o.grandes=[...B.querySelectorAll('.big')].map(b=>{const g=document.createRange();g.selectNodeContents(b);const r=g.getBoundingClientRect();return {txt:b.textContent,ancho_tinta:+r.width.toFixed(1),der:+r.right.toFixed(1),borde:+br.right.toFixed(1)};});
 o.titulo=(()=>{const f=document.getElementById('fullT');if(!f)return null;const r=f.getBoundingClientRect();return {txt:f.textContent,alto:+r.height.toFixed(1),sw:f.scrollWidth,cw:f.clientWidth};})();
 o.renglones=[...B.querySelectorAll('.mx-runs .runway>span:first-child, .mx-runs .runway>strong, .int-l>span, .int-l>strong, .mx-hero .hint, .mx-sec strong, #intNever')].map(e=>{const g=document.createRange();g.selectNodeContents(e);const tops=new Set([...g.getClientRects()].filter(r=>r.width>0).map(r=>Math.round(r.top)));return {txt:e.textContent,renglones:tops.size};}).filter(x=>x.renglones>1);
 o.alto_contenido=sh.scrollHeight;o.alto_pantalla=sh.clientHeight;return o;}"""

async def jpg(pg,path,**k):
    tmp=path+'.png'; await pg.screenshot(path=tmp,**k)
    Image.open(tmp).convert('RGB').save(path,'JPEG',quality=85); os.remove(tmp)

async def una(b,W,H,tema,lang,variant,quiere,R):
    ctx=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,is_mobile=True,has_touch=True,locale='en-US' if lang=='en' else 'es-CR',timezone_id='America/Costa_Rica',color_scheme=tema,reduced_motion='reduce')
    pg=await ctx.new_page(); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)[:200])); pg.on('console',lambda m:errs.append(m.text[:200]) if m.type=='error' else None)
    await pg.clock.set_fixed_time('2026-11-06T10:00:00-06:00'); await pg.goto(APP); await pg.wait_for_timeout(500)
    th='dark' if tema=='dark' else 'light'
    await pg.evaluate(f"S=sample();S.onboarded=true;S.toured=true;S.lang='{lang}';S.theme='{th}';S.earned=achievements().filter(a=>a.ok).map(a=>a.id);save();tab='progress';render()"); await pg.wait_for_timeout(700)
    L=T[lang]; N=NUM[variant]
    await pg.evaluate(INJ,[N,L,variant,CSS]); await pg.wait_for_timeout(200)
    tag=f'{W} {tema} {lang} {variant}'
    for nombre in quiere:
        if nombre.startswith('progreso'):
            await pg.evaluate("document.getElementById('intRow').scrollIntoView({block:'center'})"); await pg.wait_for_timeout(300)
            R[tag+' progreso']=await pg.evaluate("()=>{const q=s=>document.querySelector(s),r=q('#intRow .door'),de=document.documentElement,b=e=>e.getBoundingClientRect(),dl=r.querySelector('.dl'),g=document.createRange();g.selectNodeContents(dl);const L=new Set([...g.getClientRects()].map(x=>Math.round(x.top))).size;return {doc_sw:de.scrollWidth,doc_cw:de.clientWidth,fila:r.innerText.replace(/\\n/g,' | '),izq:b(r).left,der:b(r).right,renglones_rotulo:L,tarjeta_a_fila:+(b(q('#intRow')).top-b(q('#paysCard')).bottom).toFixed(1),fila_a_como:+(b(q('#view [data-action=tour]')).top-b(q('#intRow')).bottom).toFixed(1)}}")
            await jpg(pg,f'{OUT}/{nombre}.jpg')
        else:
            await pg.click('#intRow .door'); await pg.wait_for_timeout(900)
            m=await pg.evaluate(MED); R[tag+' hoja']=m
            await jpg(pg,f'{OUT}/{nombre}.jpg')
            if m['alto_contenido']>m['alto_pantalla']+2:
                await pg.set_viewport_size({'width':W,'height':m['alto_contenido']+10}); await pg.wait_for_timeout(500)
                await jpg(pg,f'{OUT}/{nombre}-completa.jpg')
                await pg.set_viewport_size({'width':W,'height':H})
    R[tag+' errores']=errs
    await ctx.close()

async def main():
    R={}
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=os.environ['CHROME'])
        await una(b,440,956,'light','es','normal',['progreso-440-dia','hoja-440-dia'],R)
        await una(b,440,956,'dark','es','normal',['progreso-440-noche','hoja-440-noche'],R)
        await una(b,320,568,'light','es','normal',['progreso-320-dia','hoja-320-dia'],R)
        await una(b,320,568,'dark','es','normal',['hoja-320-noche'],R)
        await una(b,440,956,'light','en','normal',['progreso-440-en','hoja-440-en'],R)
        await una(b,320,568,'light','en','normal',['hoja-320-en'],R)
        await una(b,440,956,'light','es','notermina',['borde-no-termina'],R)
        await una(b,440,956,'light','es','sinpagos',['borde-sin-pagos'],R)
        await una(b,320,568,'light','es','notermina',['borde-no-termina-320'],R)
        await una(b,320,568,'light','es','sinpagos',['borde-sin-pagos-320'],R)
    print(json.dumps(R,ensure_ascii=False,indent=1))
asyncio.run(main())
