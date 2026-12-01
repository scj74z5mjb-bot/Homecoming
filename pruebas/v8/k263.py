"""spec 6v8.123 (K263; Wil 1 dic 08:34:48Z y 08:43:19Z, opción 3 de la maqueta de Revisión 2): en el paso 5 de Armá tu plan, la fila de una deuda
pagada a medias sale sin payWord() («cuota», «mínimo {min} + {more}»); debajo de todas, una fila «Ya pagaste este mes» por cada una, con el nombre
de la deuda en la línea chica y lo ya pagado, sin «›» y con el monto en la misma columna que los montos de las filas con «›».
Se llega al paso 5 por los toques (Deudas › Armá tu plan › «Siguiente»). Reloj 13 nov 2026. Casos:
  prestamo  el de Revisión 2: Préstamo del banco ₡200,000 al 20 %, cuota ₡30,000, día 15, con ₡10,000 ya pagados; Tarjeta ₡100,000 al 36 %,
            mínimo ₡10,000, día 20; pago al mes ₡60,000. Préstamo ₡20,000 sin «cuota»; Tarjeta con «mínimo ₡10,000 + ₡20,000» (control);
            «Ya pagaste este mes / Préstamo del banco ₡10,000».
  tarjeta   los ₡10,000 a la Tarjeta: Tarjeta ₡20,000 sin «mínimo ₡10,000 + ₡10,000»; Préstamo con «cuota» (control).
  dos       las dos a medias (₡10,000 y ₡5,000): dos filas nuevas, en el orden de las filas (Préstamo, Tarjeta).
  pagada    el Préstamo pagado entero (₡30,000, «pagado el 13», sin fila nueva) y la Tarjeta a medias (₡5,000).
  cero      una tarjeta chica que termina este mes, a medias: su línea sigue diciendo «con esto queda en cero» (punto 1).
Cada caso a 440, 390, 360 y 320 px, de día y de noche, en español y en inglés. En cada uno: la suma de lo que se ve es lo de arriba («Al mes»
o la cifra de «Este mes pagás»), los textos exactos, nada fuera de la pantalla ni partido, y consola sin errores.
Uso (desde pruebas/): CHROME=/opt/pw-browsers/chromium python3 v8/k263.py · APPDIR= otra app · SOLO=prestamo,dos · K263=0 (window.__k263=false)
y MUTANTE=1 (la fila nueva sin el lugar de la «›») tienen que fallar. Sale con 1 si algo falla. No comprobado en iPhone."""
import asyncio, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(AQUI, '..', 'v7116')); import _c116 as C
APPDIR = os.environ.get('APPDIR') or os.path.join(AQUI, '..', '..', 'app')
RELOJ = '2026-11-13T10:00:00-06:00'
INIT = []
if os.environ.get('K263') == '0': INIT.append('window.__k263=false;')
if os.environ.get('MUTANTE') == '1': INIT.append("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='.wz-pagado5 .chev{display:none!important}';document.head.appendChild(s);});")
ANCHOS = [int(x) for x in (os.environ.get('ANCHOS') or '440,390,360,320').split(',')]
TEMAS = (os.environ.get('TEMAS') or 'light,dark').split(','); IDIOMAS = (os.environ.get('IDIOMAS') or 'es,en').split(',')
ROT = {'es': 'Ya pagaste este mes', 'en': 'Already paid this month'}
PAL = {'es': ('cuota', 'mínimo'), 'en': ('installment', 'minimum')}
P = lambda b=200000.0: C.deuda('p', 'Préstamo del banco', 'loan', b, 30000.0, 15, apr=20)
T = lambda b=100000.0: C.deuda('t', 'Tarjeta', 'card', b, 10000.0, 20, apr=36)
pg_ = lambda i, d, tot, it: C.pago(i, d, '2026-11-13', tot, interest=it)
CASOS = {
  # (deudas, pagos, pago al mes, {nombre: lo ya pagado} de las filas a medias en orden, filas de control con su palabra, filas pagadas)
  'prestamo': ([P(193333.0), T()], [pg_('a', 'p', 10000, 3333)], 60000, [('Préstamo del banco', 10000)], ['Tarjeta'], []),
  'tarjeta': ([P(), T(93000.0)], [pg_('a', 't', 10000, 3000)], 60000, [('Tarjeta', 10000)], ['Préstamo del banco'], []),
  'dos': ([P(193333.0), T(98000.0)], [pg_('a', 'p', 10000, 3333), pg_('b', 't', 5000, 3000)], 60000, [('Préstamo del banco', 10000), ('Tarjeta', 5000)], [], []),
  'pagada': ([P(173333.0), T(98000.0)], [pg_('a', 'p', 30000, 3333), pg_('b', 't', 5000, 3000)], 60000, [('Tarjeta', 5000)], [], ['Préstamo del banco']),
  'cero': ([P(), C.deuda('c', 'Celular', 'card', 12000.0, 5000.0, 25, apr=30)], [pg_('a', 'c', 5000, 300)], 60000, [('Celular', 5000)], ['Préstamo del banco'], []),
}
LEER = r"""()=>{const N=s=>(s||'').replace(/\s+/g,' ').trim(),w=document.querySelector('.wiz'),rows=w&&w.querySelector('.wz-rows');if(!rows)return {sin:true,step:wiz&&wiz.step};
  const h=rows.previousElementSibling,vw=document.documentElement.clientWidth;
  const F=[...rows.querySelectorAll('.wz-row')].map(r=>{const sp=r.querySelector(':scope>span:not(.chev)'),sm=r.querySelector('small'),st=r.querySelector(':scope>strong'),ch=r.querySelector(':scope>.chev');
    const rg=document.createRange();rg.selectNodeContents(st);const lin=new Set([...rg.getClientRects()].filter(x=>x.width>0).map(x=>Math.round(x.top))).size;
    const rr=r.getBoundingClientRect(),sr=st.getBoundingClientRect();
    return {nombre:N(sp&&sp.firstChild&&sp.firstChild.nodeType===3?sp.firstChild.textContent:''),chica:sm?N(sm.textContent):null,monto:N(st.textContent),der:Math.round(sr.right*10)/10,
      lin,boton:r.tagName==='BUTTON',accion:r.dataset.action||null,nueva:r.classList.contains('wz-pagado5'),
      chev:!!ch&&getComputedStyle(ch).visibility!=='hidden'&&getComputedStyle(ch).display!=='none'&&ch.getBoundingClientRect().width>0,
      fuera:rr.left<-.5||rr.right>vw+.5||sr.right>rr.right+.5||(sp&&sp.scrollWidth>sp.clientWidth+1)};});
  return {step:wiz.step,lbl:h.classList.contains('wz-lbl'),arriba:N(h.textContent),almes:N(w.querySelector('.wz-stat .wz-v').textContent),filas:F,zero:t('plan_split_zero'),rot:t('wz5_paid_row')}}"""
num = lambda s: round(float(re.sub(r'[^0-9.\-]', '', s.replace(',', ''))) if re.search(r'\d', s or '') else float('nan'))
async def paso5(pg):
    await C.ir(pg, 'debts'); await C.esperar(pg, 500)
    await pg.locator('[data-action=wiz-open]').first.click(); await C.esperar(pg, 700)
    for _ in range(10):
        st = await pg.evaluate("()=>typeof wiz==='object'&&wiz?wiz.step:null")
        if st == 5: return True
        bt = pg.locator('.wiz [data-action=wiz-next], .wiz [data-action=wiz-choose]'); vis = [k for k in range(await bt.count()) if await bt.nth(k).is_visible()]
        if not vis: return False
        await bt.nth(vis[0]).click(); await C.esperar(pg, 800)
    return False
def revisar(n, lang, L, caso):
    deudas, pagos, b, medias, control, pagadas = caso; mal = []
    if L.get('sin') or L.get('step') != 5: return ['no llegó al paso 5']
    F = L['filas']; viejas = [f for f in F if not f['nueva']]; nuevas = [f for f in F if f['nueva']]
    # punto 2: una fila nueva por cada fila a medias, en orden, con el rótulo, el nombre y lo ya pagado; no se toca
    if L['rot'] != ROT[lang]: mal.append(f"rótulo {L['rot']!r}")
    got = [(f['chica'], num(f['monto'])) for f in nuevas]
    if got != [(m, v) for m, v in medias]: mal.append(f'filas nuevas {got}')
    for f in nuevas:
        if f['nombre'] != ROT[lang]: mal.append(f"fila nueva dice {f['nombre']!r}")
        if f['boton'] or f['accion'] or f['chev']: mal.append(f"fila nueva tocable o con «›»: {f}")
    # punto 1: la fila a medias sin payWord (con «con esto queda en cero» si termina); control: las demás con su palabra
    for m, _ in medias:
        f = next((x for x in viejas if x['nombre'] == m), None)
        if not f: mal.append(f'no está la fila de {m}'); continue
        if n == 'cero':
            if f['chica'] != L['zero']: mal.append(f"{m}: la línea dice {f['chica']!r}, quiero {L['zero']!r}")
        elif f['chica'] is not None: mal.append(f"{m}: la línea dice {f['chica']!r}")
        if not f['chev']: mal.append(f'{m}: perdió la «›»')
    for m in control:
        f = next((x for x in viejas if x['nombre'] == m), None)
        if not f or not f['chica'] or not any(p in f['chica'] for p in PAL[lang]): mal.append(f"control {m}: {f and f['chica']!r}")
    for m in pagadas:
        f = next((x for x in viejas if x['nombre'] == m), None)
        if not f or not f['chica'] or not re.search(r'(?<!\d)13(?!\d)', f['chica']): mal.append(f"pagada {m}: {f and f['chica']!r}")
    # punto 3: el monto en la misma columna que los de las filas con «›»
    col = sorted({f['der'] for f in viejas if f['chev']})
    if not col: mal.append('sin filas con «›»')
    elif col[-1] - col[0] > .5: mal.append(f'las filas con «›» no tienen una columna: {col}')
    else:
        for f in nuevas:
            if abs(f['der'] - col[0]) > .5: mal.append(f"monto de la fila nueva a {f['der']} px, la columna está a {col[0]}")
    # punto 4: lo que se ve suma lo de arriba
    arriba = num(L['almes']) if L['lbl'] else num(L['arriba'])
    tot = sum(num(f['monto']) for f in F)
    if tot != arriba: mal.append(f'las filas suman {tot}, arriba {arriba} ({L["arriba"]!r})')
    if L['lbl'] and num(L['almes']) != b: mal.append(f"Al mes {L['almes']}")
    for f in F:
        if f['fuera'] or f['lin'] != 1: mal.append(f"fuera o partido: {f}")
    return mal
async def main():
    from playwright.async_api import async_playwright
    solo = C.SOLO or list(CASOS); casos = 0; malos = []
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=C.CHROME)
        for n in solo:
            caso = CASOS[n]; deudas, pagos, b = caso[0], caso[1], caso[2]
            for lang in IDIOMAS:
                for tema in TEMAS:
                    ctx, pg, errs = await C.abrir(br, C.estado(deudas, pagos, budget=b), reloj=RELOJ, lang=lang, W=ANCHOS[0], H=956, tema=tema, carpeta=APPDIR, init=tuple(INIT), fijo=True)
                    llego = await paso5(pg)
                    for W in ANCHOS:
                        casos += 1; et = f'{n}_{lang}_{tema}_{W}'
                        if not llego: malos.append(et); print('FALLA', et, 'no llegó al paso 5'); continue
                        await pg.set_viewport_size({'width': W, 'height': 956}); await pg.evaluate("()=>render(true)"); await C.esperar(pg, 500)
                        L = await pg.evaluate(LEER); mal = revisar(n, lang, L, caso)
                        if errs: mal.append(f'consola {errs[:2]}')
                        if mal: malos.append(et); print('FALLA', et, json.dumps(mal, ensure_ascii=False)[:600])
                        elif os.environ.get('VER'): print('ok', et, json.dumps([(f['nombre'], f['chica'], f['monto'], f['der']) for f in L['filas']], ensure_ascii=False))
                    await ctx.close()
        await br.close()
    print(f'k263: {casos - len(malos)} de {casos}')
    sys.exit(1 if malos else 0)
asyncio.run(main())
