"""K251, segunda vuelta de la sonda (m3 del informe de K242). sonda_k251.py igualó solo el pago (bud1 contra «pago − quitadas») y en los 84 estados
donde f5Base fija una parte y las filas no, la pantalla no cambió; pero eso no prueba que la diferencia no se vea, porque al igualar el pago las fijas
pueden seguir distintas. Esta vuelta toma esos mismos estados (k251.json de sonda_k251.py) y en cada uno:
  datos   para la deuda fijada: lo que entra a k242Split en f5Base y en monthPayments0 (saldo, pago, lo pagado, lo de la bienvenida y la parte)
  f5_cambia  la base de f5Base (saldo y xc de cada deuda) con K242 y sin K242 en f5Base: ¿la fija cambia la base?
  sin     la pantalla (Hoy, Deudas, Tu plata, Progreso y la hoja «Cuánto va a cada deuda») con f5Base SIN K242 (como las filas) contra la app tal cual
Si «sin» cambia una cifra, la diferencia entre las dos se ve en pantalla (frena K251).
Uso (desde pruebas/): CHROME=… APPDIR=<carpeta app> ENTRADA=k251.json python3 v8/k251/sonda_k251b.py   (SALIDA=archivo.json). No usa assert; sale 1 si «sin» cambia algo.
"""
import asyncio, json, os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'v7116'))
import _c116 as C  # noqa: E402

APP = os.environ.get('APPDIR'); RELOJ = '2026-11-13T10:00:00-06:00'
PATCH = r"""()=>{if(window.__k251b)return;window.__k251b=1;
 const o=f5Base;window.f5Base=function(...a){if(!window.__k251sin)return o(...a);const k=window.__k242;window.__k242=false;try{return o(...a)}finally{window.__k242=k}};
 const k0=k242Split.toString();const k=k0.replace('{const sp=monthSplit(E,bud,method,ri);','{const sp=monthSplit(E,bud,method,ri);if(window.__k251log)window.__k251log.push({E:E.map(d=>[d.id,Math.round(d.balance)]),bud:Math.round(bud),paid:paid.slice(),W:W.slice(),a:sp.amount.map(x=>Math.round(x)),short:!!sp.short});');
 if(k===k0)throw new Error('parche k242 no aplicó');window.k242Split=eval('('+k+')');}"""
LEER = r"""()=>{const g=goneSum(S.debts,S.budget);window.__k251log=[];f5Base(S.debts,S.budget,S.method,g);const f5=window.__k251log.slice();window.__k251log=[];monthPayments0();const mp=window.__k251log.slice();window.__k251log=null;
 const r0=f5Base(S.debts,S.budget,S.method,g).map(d=>[d.id,d.balance,d.xc||0]);window.__k251sin=1;const r1=f5Base(S.debts,S.budget,S.method,g).map(d=>[d.id,d.balance,d.xc||0]);window.__k251sin=0;
 return {f5,mp,f5_tal:r0,f5_sin:r1,f5_cambia:JSON.stringify(r0)!==JSON.stringify(r1)}}"""
TABS = ('today', 'debts', 'savings', 'progress')


async def pantalla(pg):
    out = {}
    for tb in TABS:
        await C.ir(pg, tb)
        out[tb] = await pg.evaluate("()=>((document.getElementById('view')||{}).innerText||'').replace(/\\s+/g,' ')")
    out['mes'] = await pg.evaluate("()=>{try{shMonth()}catch(e){return 'err'};const t=((document.querySelector('.sheet.open,.sheet')||{}).innerText||'').replace(/\\s+/g,' ');try{closeSheet(true)}catch(e){};return t}")
    return out


async def main():
    from playwright.async_api import async_playwright
    malos = json.load(open(os.environ['ENTRADA']))['malos']
    cuenta = dict(estados=0, f5_cambia=0, sin_distinta=0); filas = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=C.CHROME)
        ctx, pg, errs = await C.abrir(b, C.estado([], []), reloj=RELOJ, carpeta=APP, fijo=True)
        for m in malos:
            await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [C.KEY, json.dumps(m['est'], ensure_ascii=False)])
            await pg.reload(); await pg.wait_for_timeout(250)
            await pg.evaluate(PATCH); cuenta['estados'] += 1
            d = await pg.evaluate(LEER)
            cuenta['f5_cambia'] += 1 if d['f5_cambia'] else 0
            await pg.evaluate("()=>{window.__k251sin=0}"); a = await pantalla(pg)
            await pg.evaluate("()=>{window.__k251sin=1}"); s = await pantalla(pg); await pg.evaluate("()=>{window.__k251sin=0}")
            dif = {k: (a[k][:400], s[k][:400]) for k in a if a[k] != s[k]}
            if dif:
                cuenta['sin_distinta'] += 1
            filas.append(dict(i=m['i'], r=m['r'], datos=d, sin=dif))
        await ctx.close(); await b.close()
    print('K251b', json.dumps(dict(app=APP, **cuenta), ensure_ascii=False))
    for x in filas[:3]:
        print('DATOS', json.dumps({k: x[k] for k in ('i', 'r', 'datos')}, ensure_ascii=False)[:900])
    for x in [x for x in filas if x['sin']][:5]:
        for k, v in x['sin'].items():
            print('  SIN', x['i'], k, '| tal cual:', v[0][:260], '| sin K242 en f5Base:', v[1][:260])
    if errs:
        print('errores', errs[:3])
    if os.environ.get('SALIDA'):
        json.dump(dict(cuenta=cuenta, filas=filas, errores=errs[:5]), open(os.environ['SALIDA'], 'w'), ensure_ascii=False, indent=1)
    sys.exit(1 if cuenta['sin_distinta'] else 0)

asyncio.run(main())
