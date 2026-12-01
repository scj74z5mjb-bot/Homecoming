"""K251, tercera vuelta de la sonda. sonda_k251b.py miró Hoy, Deudas, Tu plata, Progreso y la hoja del mes; f5Base también lo usan
targetDebt/wiOrder (¿Y si…?) y renderWiz (Armá tu plan). Esta vuelta, en los mismos 84 estados (ENTRADA=k251.json):
  sin      ¿Y si…? (las 4 preguntas con su monto de fábrica) y Armá tu plan paso por paso hasta el 5, con f5Base SIN K242 contra la app tal cual
  control  en los primeros 10 estados, f5Base con la primera deuda con saldo al 1 % (window.__k251mut; ×2 a todas no cambia el orden y no servía):
           si esas pantallas no cambian, la sonda no ve f5Base
Uso (desde pruebas/): CHROME=… APPDIR=<carpeta app> ENTRADA=k251.json python3 v8/k251/sonda_k251c.py (SALIDA=archivo.json). Sale 1 si «sin» cambia
algo o si el control no cambia nada.
"""
import asyncio, json, os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'v7116'))
import _c116 as C  # noqa: E402

APP = os.environ.get('APPDIR'); RELOJ = '2026-11-13T10:00:00-06:00'
PATCH = r"""()=>{if(window.__k251c)return;window.__k251c=1;
 const o=f5Base;window.f5Base=function(...a){let r;if(!window.__k251sin)r=o(...a);else{const k=window.__k242;window.__k242=false;try{r=o(...a)}finally{window.__k242=k}}
 if(!window.__k251mut)return r;let k=0;return r.map(d=>d.balance>.005&&!k++?{...d,balance:cents(d.balance*.01)}:d)};}"""
TXT = "()=>{const s=document.querySelector('.sheet.open')||document.querySelector('.wiz');return s?(s.innerText||'').replace(/\\s+/g,' '):''}"


async def pantallas(pg):
    out = {}
    for k in ('extra', 'raise', 'surprise', 'job'):
        await pg.evaluate("(k)=>{try{closeSheet(true)}catch(_){};shWhatIf(k)}", k); await C.esperar(pg, 300)
        out['ysi_' + k] = await pg.evaluate(TXT)
    await pg.evaluate("()=>{try{closeSheet(true)}catch(_){}}"); await C.esperar(pg, 200)
    await pg.evaluate("()=>{wiz=null;wizOpen()}"); await C.esperar(pg, 400)
    for _ in range(8):
        st = await pg.evaluate("()=>wiz&&wiz.step")
        out['wiz_%s' % st] = await pg.evaluate(TXT)
        if st is None or st >= 5:
            break
        bt = pg.locator('.wiz [data-action=wiz-choose]').first
        if not await bt.count():
            bt = pg.locator('.wiz [data-action=wiz-next]').first
        if not await bt.count():
            break
        await bt.click(); await C.esperar(pg, 400)
        if await pg.evaluate("()=>wiz&&wiz.step") == st:
            out['wiz_atascado'] = st; break
    return out


async def una(pg, est, sin, mut):
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [C.KEY, json.dumps(est, ensure_ascii=False)])
    await pg.reload(); await pg.wait_for_timeout(250)
    await pg.evaluate(PATCH)
    await pg.evaluate("([s,m])=>{window.__k251sin=s;window.__k251mut=m}", [sin, mut])
    return await pantallas(pg)


async def main():
    from playwright.async_api import async_playwright
    malos = json.load(open(os.environ['ENTRADA']))['malos']
    cuenta = dict(estados=0, sin_distinta=0, control_estados=0, control_cambia=0, wiz_paso5=0); filas = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        ctx, pg, errs = await C.abrir(b, C.estado([], []), reloj=RELOJ, carpeta=APP, fijo=True)
        for n, m in enumerate(malos):
            a = await una(pg, m['est'], 0, 0); s = await una(pg, m['est'], 1, 0)
            cuenta['estados'] += 1; cuenta['wiz_paso5'] += 1 if 'wiz_5' in a else 0
            dif = {k: (a.get(k, '')[:400], s.get(k, '')[:400]) for k in set(a) | set(s) if a.get(k) != s.get(k)}
            if dif:
                cuenta['sin_distinta'] += 1
            ctl = None
            if n < 10:
                x = await una(pg, m['est'], 0, 1); cuenta['control_estados'] += 1
                ctl = sorted(k for k in set(a) | set(x) if a.get(k) != x.get(k))
                cuenta['control_cambia'] += 1 if ctl else 0
            filas.append(dict(i=m['i'], sin=dif, control=ctl, claves=sorted(a)))
        await ctx.close(); await b.close()
    print('K251c', json.dumps(dict(app=APP, **cuenta), ensure_ascii=False))
    for x in filas[:10]:
        print('  control', x['i'], x['control'], 'pantallas', x['claves'])
    for x in [x for x in filas if x['sin']][:5]:
        for k, v in x['sin'].items():
            print('  SIN', x['i'], k, '| tal cual:', v[0][:260], '| sin K242 en f5Base:', v[1][:260])
    if errs:
        print('errores', errs[:3])
    if os.environ.get('SALIDA'):
        json.dump(dict(cuenta=cuenta, filas=filas, errores=errs[:5]), open(os.environ['SALIDA'], 'w'), ensure_ascii=False, indent=1)
    sys.exit(1 if cuenta['sin_distinta'] or not cuenta['control_cambia'] else 0)

asyncio.run(main())
