"""Fotos y medidas de la hoja «Siguiente paso» (antes: v7.66.1; después: proto/v7662-cajitas).
Uso: python sigpaso.py <carpeta app> <antes|despues> [letra]  -> fotos/sigpaso/<etiqueta>/ y un JSON de medidas por caso."""
import asyncio, functools, json, os, sys, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.async_api import async_playwright

APPDIR, TAG = sys.argv[1], sys.argv[2]
LETRA = sys.argv[3] if len(sys.argv) > 3 else 'contenedor'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fotos', 'sigpaso', TAG + ('' if LETRA == 'contenedor' else '_' + LETRA))
os.makedirs(OUT, exist_ok=True)
CHROME = os.environ.get('CHROME', '/opt/pw-browsers/chromium-1194/chrome-linux/chrome')
KEY = 'homecoming.v7.proto'


class H(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


srv = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=APPDIR))
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f'http://127.0.0.1:{srv.server_address[1]}'

EST = [  # (nombre, lang, mutación)
    ('conmes', 'es', ''), ('sinmes', 'es', 'S.fund.monthly=0;'), ('cumplida', 'es', 'S.fund.balance=2500000;'),
    ('semana', 'es', 'S.fund.balance=0;S.fund.monthly=10000;'), ('largo', 'es', 'S.fund.balance=0;S.essentials=987654321;S.fund.monthly=1234567;'),
    ('conmes', 'en', ''), ('sinmes', 'en', 'S.fund.monthly=0;'), ('cumplida', 'en', 'S.fund.balance=2500000;'),
]
ANCHOS = [(320, 568), (360, 740), (390, 844), (440, 956)]

MIDE = r"""()=>{const sh=document.getElementById('sheet'),b=document.getElementById('sheetBody'),R=sh.getBoundingClientRect();
const out={titulo:(b.querySelector('h3')||{}).textContent,texto:b.innerText.replace(/\s+/g,' ').trim(),fuera:[],cortado:[],filas:[]};
for(const e of b.querySelectorAll('*')){const r=e.getBoundingClientRect();if(!r.width)continue;if(r.right>R.right+.5||r.left<R.left-.5)out.fuera.push(e.className+' '+e.textContent.slice(0,30));
  if(e.scrollWidth>e.clientWidth+.5&&getComputedStyle(e).overflow!=='visible')out.cortado.push(e.className+' '+e.textContent.slice(0,30));}
const C=[...b.querySelectorAll('#snCajitas .cajita')];
for(const c of C){const n=c.querySelector('.num'),r=c.getBoundingClientRect(),rn=n?n.getBoundingClientRect():null;
  if(n&&n.scrollWidth>n.clientWidth+.5)out.cortado.push('num '+n.textContent);
  out.filas.push({rot:c.querySelector('.eyebrow').textContent,val:n?n.textContent:'',top:Math.round(r.top*10)/10,h:Math.round(r.height*10)/10,w:Math.round(r.width),numTop:rn?Math.round(rn.top*10)/10:null,numFs:n?getComputedStyle(n).fontSize:null});}
const rows={};out.filas.forEach(f=>{(rows[f.top]=rows[f.top]||[]).push(f)});
out.mismo_alto=Object.values(rows).every(r=>r.every(f=>Math.abs(f.h-r[0].h)<.6));
out.numeros_alineados=Object.values(rows).every(r=>r.every(f=>Math.abs(f.numTop-r[0].numTop)<.6));
out.por_fila=Object.values(rows).map(r=>r.length);
out.pagina_desborda=document.documentElement.scrollWidth>innerWidth+.5;
return out;}"""


async def main():
    res = []
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=CHROME)
        for theme in ('light', 'dark'):
            for W, Hh in ANCHOS:
                ctx = await br.new_context(viewport={'width': W, 'height': Hh}, locale='es-CR', service_workers='block', timezone_id='America/Costa_Rica',
                                           reduced_motion='reduce', color_scheme=theme)
                pg = await ctx.new_page(); errs = []
                pg.on('pageerror', lambda e: errs.append(str(e)))
                await pg.clock.install(time='2026-10-21T10:00:00-06:00')
                for nombre, lang, mut in EST:
                    await pg.goto(BASE + '/manifest.webmanifest')
                    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, json.dumps({'lang': 'es', 'theme': theme, 'onboarded': True, 'planDone': True, 'debts': [], 'payments': [], 'salary': 900000, 'essentials': 400000, 'payday': 30, 'budget': 0, 'hours': 173, 'fund': {'balance': 0, 'monthly': 0}, 'yearly': [], 'cur': '₡', 'toured': True, 'nameAsked': True})])
                    await pg.goto(BASE + '/index.html'); await pg.wait_for_timeout(500)
                    await pg.evaluate("([th,lang,mut])=>{loadDemo('base');S.theme=th;S.lang=lang;S.name='Ana';S.nameAsked=true;S.toured=true;S.tips={today:true,debts:true,money:true,savings:true,progress:true};S.nudge={inst:'2026-10-20',bk:'2026-10-20'};S.bkAt='2026-10-20';(new Function('S',mut))(S);save(true);}", [theme, lang, mut])
                    await pg.goto(BASE + '/index.html'); await pg.wait_for_timeout(600)
                    sk = pg.locator('#tourSkip')
                    if await sk.count() and await sk.first.is_visible():
                        await sk.first.click(); await pg.wait_for_timeout(300)
                    await pg.click('.tabs [data-tab=savings]'); await pg.wait_for_timeout(500)
                    # por la cajita «Siguiente paso» de Tu plata, como una persona
                    ok = await pg.evaluate("()=>{const b=[...document.querySelectorAll('#view .cajita')].find(x=>/Siguiente paso|Next step|Primer paso|First step/.test(x.textContent));if(!b)return false;b.scrollIntoView({block:'center'});b.setAttribute('data-sp','1');return true}")
                    if ok:
                        await pg.click('[data-sp="1"]')
                    else:
                        await pg.evaluate("()=>shSavNext()")
                    await pg.wait_for_timeout(700)
                    await pg.evaluate("()=>{const t=document.getElementById('toast');if(t)t.style.visibility='hidden'}")
                    f = os.path.join(OUT, f'{nombre}_{lang}_{W}_{theme}.png')
                    await pg.screenshot(path=f)
                    m = await pg.evaluate(MIDE)
                    res.append({'caso': nombre, 'lang': lang, 'W': W, 'theme': theme, 'por_la_cajita': ok, 'foto': f, **m})
                res.append({'errores': errs, 'W': W, 'theme': theme})
                await ctx.close()
        await br.close()
    json.dump(res, open(os.path.join(OUT, 'medidas.json'), 'w'), ensure_ascii=False, indent=1)
    malos = [r for r in res if 'caso' in r and (r['fuera'] or r['cortado'] or not r['mismo_alto'] or not r['numeros_alineados'] or r['pagina_desborda'])]
    print(TAG, LETRA, 'casos', len([r for r in res if 'caso' in r]), 'con problemas', len(malos), 'errores', [r['errores'] for r in res if 'errores' in r and r['errores']])
    for r in malos:
        print(' ', r['caso'], r['lang'], r['W'], r['theme'], r['fuera'][:3], r['cortado'][:3], r['mismo_alto'], r['numeros_alineados'])


asyncio.run(main())
