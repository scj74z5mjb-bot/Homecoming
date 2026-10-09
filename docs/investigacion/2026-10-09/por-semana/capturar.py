#!/usr/bin/env python3
# Capturas reales de la maqueta O para la página «Por semana: opciones». Solo lectura: abre
# $SP/maq-O/app/index.html (nunca imprime la línea WEBP; el código es el mismo de index.sinwebp.html) y las
# variantes se hacen inyectando texto en la página que se captura. Nada se guarda en la maqueta.
# Los montos de cada opción se calculan AQUÍ con las funciones de la propia maqueta (freeCash, paydays,
# daysToPay, weekAmount, money) y se leen de vuelta del DOM; matematica.py los recalcula aparte, en Python.
#   SP=... CHROME=... python capturar.py
# Salida: $SP/por-semana/img/*.webp (390 de ancho lógico, día), $SP/por-semana/medidas.json y
#         $SP/por-semana/chk/*.png (320 y 360 para mirar; no van en la página).
import os, asyncio, json, io
from playwright.async_api import async_playwright
from PIL import Image
SP = os.environ['SP']; CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
OUT = f'{SP}/por-semana/img'; CHK = f'{SP}/por-semana/chk'
os.makedirs(OUT, exist_ok=True); os.makedirs(CHK, exist_ok=True)
O = 'file://' + SP + '/maq-O/app/index.html'
HIDE = 'nav.tabs,#moreCue,.toast{display:none!important}'
pesos = {}

def guardar(png, nombre, calidad=72):
    im = Image.open(io.BytesIO(png)).convert('RGB')
    if nombre.endswith('-hoja'): im = im.crop((0, 6, im.width, im.height))  # 3 px de arriba: a veces se cuela lo que hay detrás del borde de la hoja
    b = io.BytesIO(); im.save(b, 'WEBP', quality=calidad, method=6)
    open(f'{OUT}/{nombre}.webp', 'wb').write(b.getvalue()); pesos[nombre] = (im.width, im.height, len(b.getvalue()))

async def abrir(b, w=390):
    ctx = await b.new_context(viewport={'width': w, 'height': 844}, device_scale_factor=2, locale='es-CR', color_scheme='light')
    pg = await ctx.new_page(); pg.errs = []
    pg.on('pageerror', lambda e: pg.errs.append(str(e)))
    pg.on('console', lambda x: pg.errs.append(x.text) if x.type == 'error' else None)
    await pg.clock.set_fixed_time('2026-10-05T15:00:00')
    await pg.goto(O); await pg.add_style_tag(content=HIDE); await pg.wait_for_timeout(400)
    await pg.evaluate("loadDemo('base');S.lang='es';S.name='Wilmer';S.toured=true;S.tips={debts:1,progress:1,money:1};S.theme='light';save();applyTheme();tab='savings';render()")
    await pg.wait_for_timeout(1500)
    return ctx, pg

# --- los números de cada opción, con las funciones de la maqueta (JS). G = gasto de ejemplo del PRO; N = lo que la persona anotó en S1d.
CALC = """()=>{const f=freeCash(),pd=paydays(),C=pd.days,d=daysToPay(),dia=Math.floor(f/C);
 const mil=n=>Math.floor(n/1000)*1000,cen=n=>Math.floor(n/100)*100,G=20000,N=30000;
 const q=f-G,qd=Math.floor(q/d),nd=Math.floor(N/d),od=Math.floor(f/d);
 return {free:f,ciclo:C,dias:d,payday:S.payday,diaPago:ordDay(pd.next.getDate()),partes:monthParts(),real:weekAmount(),
  S1a:{dia:dia,raw:7*dia,sem:mil(7*dia)}, S1b:{dia:dia,cen:cen(dia)}, S1c:{dia:dia,raw:dia*d,mil:mil(dia*d),pasados:C-d},
  S1d:{N:N,dias:d,porDia:nd,raw:7*nd,sem:mil(7*nd)}, S2a:{G:G,queda:q,porDia:qd,raw:7*qd,sem:mil(7*qd)},
  O2c:{porDia:od,raw:7*od,sem:mil(7*od),promete:od*d,queda:q},
  borde:{dias:3,queda:q,porDia:Math.floor(q/3),raw:7*Math.floor(q/3),sem:mil(7*Math.floor(q/3)),tope:mil(q)} }}"""
FMT = """(c)=>{const o={};for(const k of Object.keys(c)){const v=c[k];if(typeof v==='number')o[k]=money(v);else if(v&&typeof v==='object'&&!('inc' in v))for(const j of Object.keys(v))o[k+'.'+j]=money(v[j]);}return o}"""

# --- la cajita «Por semana» de cada opción: eyebrow, número, línea chica (se escribe en #wkMini de la captura)
def cajas(F, c):
    p = c['diaPago']
    return {
     'S1a': ('Por semana', 'unos ' + F['S1a.sem'], 'del mes, parejo'),
     'S1b': ('Por día', 'unos ' + F['S1b.cen'], 'del mes, parejo'),
     'S1c': (f'Hasta el {p}', 'unos ' + F['S1c.mil'], 'si gastaste parejo'),
     'S1d': ('Por semana', 'unos ' + F['S1d.sem'], 'con lo anotado hoy'),
     'S2a': ('Por semana', 'unos ' + F['S2a.sem'], 'con lo anotado'),
    }

def hojas(F, c):
    p = c['diaPago']; D = c['dias']; C = c['ciclo']
    return {
     'S1a': dict(titulo='Por semana', duo=[('Lo que te queda', F['free'], ''), ('Por semana', 'unos ' + F['S1a.sem'], '')],
        cuerpo='Lo que te queda en el mes, repartido parejo entre los días de un pago al siguiente y multiplicado por 7.',
        filas=[('Lo que te queda', F['free']), (f'Entre {C} días, de un pago al siguiente', F['S1a.dia'] + ' por día'), ('Por 7 días', F['S1a.raw']), ('Hacia abajo, al millar', 'unos ' + F['S1a.sem'])],
        nota='Es un reparto parejo, no lo que tenés hoy. Si una semana gastás más, a las otras les toca menos. La app no ve lo que gastás.'),
     'S1b': dict(titulo='Por día', duo=[('Lo que te queda', F['free'], ''), ('Por día', 'unos ' + F['S1b.cen'], '')],
        cuerpo='Lo que te queda en el mes, repartido parejo entre los días de un pago al siguiente.',
        filas=[('Lo que te queda', F['free']), (f'Entre {C} días, de un pago al siguiente', F['S1b.dia'] + ' por día'), ('Hacia abajo, a la centena', 'unos ' + F['S1b.cen'])],
        nota='Es un reparto parejo, no lo que tenés hoy. Si un día gastás más, a los otros les toca menos. La app no ve lo que gastás.'),
     'S1c': dict(titulo=f'Hasta el {p}', duo=[('Lo que te queda', F['free'], ''), (f'Hasta el {p}', 'unos ' + F['S1c.mil'], '')],
        cuerpo=f'Lo que te tocaría tener hoy para llegar al {p}, si desde el último pago hubieras gastado parejo.',
        filas=[('Lo que te queda en el mes', F['free']), (f'Por día, entre {C} días', F['S1c.dia']), (f'Días que faltan hasta el {p}', str(D)), (f'{F["S1c.dia"]} por {D} días', F['S1c.raw']), ('Hacia abajo, al millar', 'unos ' + F['S1c.mil'])],
        nota=f'Ya pasaron {C - D} de los {C} días. Si gastaste más de lo parejo, tenés menos que esto; si gastaste menos, tenés más. La app no ve lo que gastás.'),
     'S1d': dict(titulo='Por semana', duo=[('Anotaste hoy', F['S1d.N'], ''), ('Por semana', 'unos ' + F['S1d.sem'], '')],
        cuerpo='Lo que te queda hoy, el número que anotaste vos, repartido entre los días que faltan y multiplicado por 7.',
        filas=[('Lo que te queda hoy (anotado el 5 de octubre)', F['S1d.N']), (f'Entre {D} días, hasta el {p}', F['S1d.porDia'] + ' por día'), ('Por 7 días', F['S1d.raw']), ('Hacia abajo, al millar', 'unos ' + F['S1d.sem'])],
        nota='La cuenta es tan buena como el número que anotes. Si pasan 7 días sin cambiarlo, la cajita te pide el número de hoy en vez de mostrar uno viejo.', boton='Cambiar lo que me queda hoy'),
     'S2a': dict(titulo='Por semana', duo=[('Te queda hoy', F['S2a.queda'], ''), ('Por semana', 'unos ' + F['S2a.sem'], '')],
        cuerpo='Lo que te queda en el mes, menos lo que ya gastaste, repartido entre los días que faltan y multiplicado por 7.',
        filas=[('Lo que te queda en el mes', F['free']), ('Lo gastado que anotaste (ejemplo)', '−' + F['S2a.G']), ('Te queda hoy', F['S2a.queda']), (f'Entre {D} días, hasta el {p}', F['S2a.porDia'] + ' por día'), ('Por 7 días', F['S2a.raw']), ('Hacia abajo, al millar', 'unos ' + F['S2a.sem'])],
        nota='Solo cuenta lo que gastaste fuera de lo básico, las deudas, el ahorro y los gastos del año, que ya están restados arriba.'),
    }

PONER_CAJA = """(a)=>{const b=document.querySelector('#wkMini');if(!b)return false;b.querySelector('.eyebrow').textContent=a[0];b.querySelector('.num').textContent=a[1];b.querySelector('.sub').textContent=a[2];if(typeof pxFitDuo==='function')pxFitDuo();return true}"""
PONER_HOJA = """(a)=>{const s=document.querySelector('#sheet');s.querySelector('h3').textContent=a.titulo;
 s.querySelector('.e1-duo').innerHTML=a.duo.map(x=>kMini(x[0],x[1],x[2]||'')).join('');
 const body=s.querySelector('p.body');body.textContent=a.cuerpo;
 const fila=(x,y)=>`<div style="display:flex;justify-content:space-between;gap:12px;padding:10px 0;border-top:1px solid var(--hair);font-size:.9375rem"><span>${x}</span><b style="font-variant-numeric:tabular-nums;white-space:nowrap">${y}</b></div>`;
 const w=document.createElement('div');w.style.margin='10px 0 4px';w.innerHTML=a.filas.map(r=>fila(r[0],r[1])).join('');body.after(w);
 let last=w;if(a.nota){const p=document.createElement('p');p.className='body';p.style.cssText='margin-top:10px';p.textContent=a.nota;w.after(p);last=p;}
 if(a.boton){const bt=document.createElement('button');bt.className='btn soft small';bt.style.marginTop='12px';bt.textContent=a.boton;last.after(bt);}
 return {texto:[...s.querySelectorAll('h3,.eyebrow,.num,.sub,p.body')].map(e=>e.textContent.trim()),filas:[...s.querySelectorAll('div[style*=space-between] b')].map(e=>e.textContent.trim())}}"""
MEDIR = """()=>{const b=document.querySelector('#wkMini'),r=b.getBoundingClientRect();
 const o={W:innerWidth,sw:document.documentElement.scrollWidth,minfs:99,clip:[],boxW:Math.round(r.width),boxH:Math.round(r.height)};
 if(b.scrollHeight>b.clientHeight+1)o.clip.push('card alto');
 b.querySelectorAll('.eyebrow,.num,.sub').forEach(e=>{if(!e.textContent.trim())return;const cs=getComputedStyle(e),fs=parseFloat(cs.fontSize),er=e.getBoundingClientRect(),lh=parseFloat(cs.lineHeight);
  o.minfs=Math.min(o.minfs,fs);if(e.scrollWidth>e.clientWidth+1)o.clip.push(e.className+' ancho');if(er.right>r.right-1||er.left<r.left+1)o.clip.push(e.className+' fuera');
  const k=e.classList.contains('sub')?'sub':e.classList.contains('num')?'num':'eb';o[k+'Lineas']=Math.round(er.height/lh);o[k+'Px']=fs;});
 if(o.sw>o.W)o.clip.push('pagina '+o.sw+'>'+o.W);
 o.texto=['.eyebrow','.num','.sub'].map(s=>b.querySelector(s).textContent.trim());
 o.altos=[...document.querySelector('#mnDuo').children].map(c=>Math.round(c.getBoundingClientRect().height));return o}"""

async def main():
    info = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        ctx, pg = await abrir(b)
        c = await pg.evaluate(CALC); F = await pg.evaluate(FMT, c)
        info['calc'] = c; info['fmt'] = F
        CAJ = cajas(F, c); HOJ = hojas(F, c); info['cajas_pedidas'] = CAJ
        # --- lo de hoy (sin tocar nada): cajita y hoja
        r = await pg.evaluate("(()=>{const d=document.querySelector('#mnDuo').getBoundingClientRect();return {x:d.left,y:d.top+scrollY,h:d.height}})()")
        png = await pg.screenshot(full_page=True, clip={'x': 0, 'y': r['y'] - 12, 'width': 390, 'height': r['h'] + 24}); guardar(png, 'hoy-cajita')
        info['hoy'] = await pg.evaluate(MEDIR)
        await pg.evaluate('shWeek()'); await pg.wait_for_timeout(1000)
        guardar(await pg.locator('#sheet').first.screenshot(), 'hoy-hoja')
        await ctx.close()
        info['dom'] = {}; info['hoja_dom'] = {}; info['medidas'] = {}
        for w in (320, 360, 390):
            ctx, pg = await abrir(b, w)
            for k, a in CAJ.items():
                assert await pg.evaluate(PONER_CAJA, list(a)), 'no hay #wkMini'
                await pg.wait_for_timeout(250)
                m = await pg.evaluate(MEDIR); info['medidas'].setdefault(k, {})[str(w)] = m
                if w == 390:
                    info['dom'][k] = m['texto']
                    r = await pg.evaluate("(()=>{const d=document.querySelector('#mnDuo').getBoundingClientRect();return {y:d.top+scrollY,h:d.height}})()")
                    guardar(await pg.screenshot(full_page=True, clip={'x': 0, 'y': r['y'] - 12, 'width': 390, 'height': r['h'] + 24}), f'{k}-cajita')
                else:
                    r = await pg.evaluate("(()=>{const d=document.querySelector('#mnDuo').getBoundingClientRect();return {y:d.top+scrollY,h:d.height}})()")
                    open(f'{CHK}/{k}-{w}.png', 'wb').write(await pg.screenshot(full_page=True, clip={'x': 0, 'y': r['y'] - 12, 'width': w, 'height': r['h'] + 24}))
                await pg.evaluate("tab='savings';render()"); await pg.wait_for_timeout(300)
            if w == 390:
                await pg.evaluate('shWeek()'); await pg.wait_for_timeout(1400); await pg.keyboard.press('Escape'); await pg.wait_for_timeout(700)
                for k, h in HOJ.items():
                    await pg.evaluate('shWeek()'); await pg.wait_for_timeout(1400)
                    info['hoja_dom'][k] = await pg.evaluate(PONER_HOJA, h); await pg.wait_for_timeout(250)
                    guardar(await pg.locator('#sheet').first.screenshot(), f'{k}-hoja')
                    await pg.keyboard.press('Escape')
                    await pg.evaluate("tab='savings';render()"); await pg.wait_for_timeout(500)
            info.setdefault('errs', []).extend(pg.errs)
            await ctx.close()
        await b.close()
    info['pesos'] = pesos
    open(f'{SP}/por-semana/medidas.json', 'w').write(json.dumps(info, indent=1, ensure_ascii=False))
    print(json.dumps({k: info[k] for k in ('calc', 'fmt', 'dom', 'errs', 'pesos')}, indent=1, ensure_ascii=False))
    for k, v in info['medidas'].items():
        for w, m in v.items(): print(k, w, 'letra', m['minfs'], 'cortes', m['clip'], 'sub', m.get('subLineas'), 'num', m.get('numPx'), 'altos', m['altos'])
asyncio.run(main())
