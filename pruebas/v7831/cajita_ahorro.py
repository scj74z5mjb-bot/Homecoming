"""cajita_ahorro.py · prueba de la v7.83.1, spec 6z.7 «La cajita del ahorro en Hoy lleva a Progreso».
Escrita desde el texto de «### 6z.7» del spec (y el contexto de 6z.1) por otro agente, sin mirar cómo está hecho el cambio.

PUESTA AL DÍA · v7.114 (12 nov 2026) · spec 6bq.5b 2 (M2, Wilmer 11 nov 04:47:55Z): «Hoy con 2 cajitas. Se quitan "Ahorro de emergencia" y
"Se va primero"… Las cifras quitadas siguen en Progreso». Y 6bq.5b 7: «Las pruebas viejas que buscan lo quitado se actualizan citando esta
regla». La cajita de Hoy (`#fundMini`) ya no existe. Lo que esta prueba medía (llegar a la tarjeta del ahorro de Progreso con su borde de
arriba a la vista) sigue vivo en el otro acceso que 6z.7 nombra: «igual que la fila del ahorro en "Tu mes" de Tu plata (6z.1)», y el arreglo
de 6z.7 «vale para todos los accesos que bajan a una tarjeta». Entonces:
  · se toca esa fila (`#payOrder [data-scroll="fundProg"]`, un clic de verdad) y se pide LO MISMO que antes, sin aflojar nada: Progreso
    activa, sin hoja, `#fundProg` con el borde de arriba en pantalla y sin tapar, y la página bajó; mismos anchos, temas y estados;
  · «la cajita sigue igual» (rótulo y saldo) pasa a «las cifras siguen en Progreso»: `#fundProg` trae t('eb_fund') y money(saldo);
  · control nuevo: Hoy está pintado (`#untilCard`, que queda) y NO trae `#fundMini` ni el rótulo «Ahorro de emergencia» en sus cajitas.
Donde abajo dice «la cajita», desde la v7.114 es esa fila de «Tu mes».
Con la v7.114 (4292b214 más b488a6ae): 144 de 144. Mutantes de una línea (12 nov, copia de app/, Chromium 1243, letra del contenedor):
  · la cajita vuelve a Hoy (`${until}</div>` → `${until}${cajita('fundMini',…)}</div>`): fallan los 12 `hoy_sin_la_cajita`;
  · la fila de «Tu mes» sin `data-scroll="fundProg"`: fallan 84 de 144 (no hay acceso que baje a la tarjeta);
  · Progreso con `money(f+1)` en el saldo de `#fundProg`: fallan los 12 `las_cifras_siguen_en_progreso`.

Qué mide (6z.7): en Hoy, se toca la cajita «Ahorro de emergencia» (`#fundMini`, un clic de verdad). Después de tocarla:
  - la pestaña activa es Progreso (la variable `tab` y el botón de la barra con `aria-current="page"`);
  - no hay ninguna hoja abierta (ni hoja, ni confirmación, ni pantalla de Ajustes);
  - la tarjeta del ahorro de Progreso (`#fundProg`) está a la vista: su borde de arriba dentro de la pantalla (−1 ≤ top < alto de la ventana);
    además, que ese borde no quede tapado (lo que se ve 4 px debajo del borde, en el medio, es de la tarjeta), y que la página de verdad bajó
    (scrollY > 0: la tarjeta no está arriba de Progreso con los datos de ejemplo).
A 320, 390 y 440 px, de día y de noche, español, reloj fijo; con los datos de ejemplo (con ahorro) y sin ahorro anotado (saldo 0 y sin
entradas ni salidas).
La cajita no cambia (6z.7: «se queda como está»): se comprueba que sigue con el rótulo del ahorro (t('eb_fund')) y el saldo (money(saldo)).

Controles (para que no pase vacía):
  · el estado es el del caso (ancho, tema por isDark y por la luz del fondo, Hoy, saldo con o sin ahorro);
  · antes de tocar: en Hoy, bajado hasta la cajita (scrollIntoView al centro: a 320 y 390 queda bajo el borde), sin hoja, la cajita se ve
    entera y no la tapa nada (elementFromPoint en su centro);
  · después de tocar, Progreso tiene la tarjeta del ahorro (`ok_*_progreso_tiene_la_tarjeta_del_ahorro`; no es control porque con la v7.83
    falla por lo que se mide: la cajita deja Hoy abierta y no hay #fundProg en pantalla);
  · sin errores de consola ni de página.

Supuestos y dudas:
  · Se espera a que la página deje de moverse (scrollY igual en 3 lecturas seguidas, hasta 3 s): si la app baja con animación, se mide al final.
  · «Dentro de la pantalla» con 1 px de tolerancia arriba (top ≥ −1): a 320 sin ahorro la tarjeta mide ~552 px de 568 y, centrada, su borde
    cae entre −0,3 y +2,7 px según la corrida (subpíxeles); eso no es «cortada».
  · «A la vista» lo leo como el spec lo dice (el borde de arriba dentro de la pantalla); lo de «no tapado» es mío y más estricto: si fallara
    solo eso, la tarjeta queda bajo la barra de arriba o la de pestañas.
  · Movimiento normal (no «reducir movimiento»), como lo usa una persona.
  · No comprobado en iPhone ni con la letra de Apple; solo Chromium.
  · APP_DIR elige la app (por defecto ../../app, desde pruebas/v7831/); CHROME elige el navegador. Sin service worker.

Falla con la v7.83 (la cajita abría la hoja «Entradas y salidas» y se quedaba en Hoy: `ok_*_progreso_activa`, `ok_*_sin_hoja`, `ok_*_tarjeta_*`).

Lo que encontré al escribirla (31 oct, copia congelada de la v7.83.1): a 320×568 con los datos de ejemplo (con ahorro) la tarjeta del ahorro
mide 585 px, más que la ventana; la app la deja centrada y su borde de arriba queda a −15 px (fuera de la pantalla y bajo nada: cortado). Sin
ahorro mide ~552 px y el borde queda a +2 px. La fila «Ahorro de emergencia» de «Tu mes» (6z.1) hace lo mismo (−14 px). Por eso, con esa copia,
fallan `ok_320_*_con_ahorro_tarjeta_borde_de_arriba_*` (4 de 132). No la aflojé: el spec pide el borde de arriba dentro de la pantalla a 320.

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  APP_DIR=/ruta/a/app python v7831/cajita_ahorro.py
"""
import asyncio, functools, http.server, json, os, threading

from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.abspath(os.environ.get('APP_DIR') or os.path.join(AQUI, '..', '..', 'app'))
CHROME = os.environ.get('CHROME') or next((p for p in ('/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/opt/pw-browsers/chromium') if os.path.exists(p)), None)
RELOJ = '2026-10-31T10:00:00-06:00'
TAM = {320: 568, 390: 844, 440: 956}


class _Callado(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def servir():
    h = functools.partial(_Callado, directory=APP_DIR)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f'http://127.0.0.1:{srv.server_address[1]}/'


MONTAR = """(c)=>{loadDemo('base');S.lang='es';S.theme=c.theme;S.onboarded=true;S.toured=true;S.nameAsked=true;S.planDone=true;
  S.tips={today:true,debts:true,money:true,savings:true,progress:true};
  if(c.sin){S.fund=Object.assign({},S.fund,{balance:0,log:[]})}
  save(true);try{applyTheme()}catch(e){}
  try{if(sheetOpen())closeSheet(true)}catch(e){}tab='today';render();window.scrollTo(0,0);return true}"""

# v7.114 · spec 6bq.5b 2 y 7 · Hoy pintado (#untilCard queda) y sin la cajita del ahorro: ni el id ni el rótulo en las cajitas de Hoy
HOY = """()=>{const v=document.getElementById('view'),n=s=>(s||'').replace(/\\s+/g,' ').trim().toLowerCase();
  const ebs=[...v.querySelectorAll('.eyebrow,.mx-lab')].map(x=>x.innerText);
  return {tab,pintado:!!v.querySelector('#untilCard'),mini:!!document.getElementById('fundMini'),ebs,rotulo:t('eb_fund'),
    rotuloEnHoy:ebs.some(x=>n(x)===n(t('eb_fund')))}}"""
# la fila del ahorro de «Tu mes» (Tu plata, spec 6z.1): el acceso a #fundProg que queda
FILA = '#view #payOrder [data-action="tab"][data-tab="progress"][data-scroll="fundProg"]'

ESTADO = """()=>{const m=document.querySelector('#view #payOrder [data-action="tab"][data-tab="progress"][data-scroll="fundProg"]'),fp=document.getElementById('fundProg'),sh=document.getElementById('sheet');
  const bg=getComputedStyle(document.body).backgroundColor,c=(bg.match(/[\\d.]+/g)||[]).slice(0,3).map(Number);
  const nav=[...document.querySelectorAll('#nav [data-tab]')].filter(b=>b.getAttribute('aria-current')==='page').map(b=>b.dataset.tab);
  const o={tab,W:document.documentElement.clientWidth,H:innerHeight,y:window.scrollY,oscuro:isDark(),lum:c.length?(c[0]+c[1]+c[2])/3:-1,
    hoja:sheetOpen(),pregunta:typeof askOpen==='function'?!!askOpen():null,ajustes:!!(typeof setScr!=='undefined'&&setScr),
    hojaClase:sh?sh.className:'',nav,saldo:S.fund.balance,saldoTxt:money(S.fund.balance),rotulo:t('eb_fund')};
  if(m){const r=m.getBoundingClientRect(),h=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);
    o.mini={top:r.top,bottom:r.bottom,texto:m.textContent.replace(/\\s+/g,' ').trim(),tapada:!h||!m.contains(h)}}
  if(fp){const r=fp.getBoundingClientRect(),x=Math.min(Math.max(r.left+r.width/2,1),o.W-1),h=document.elementFromPoint(x,r.top+4);
    o.prog={top:r.top,bottom:r.bottom,tapada:!h||!fp.contains(h),texto:fp.innerText.replace(/\\s+/g,' ').trim().slice(0,400)}}
  return o}"""


async def quieta(pg):
    ult = []
    for _ in range(30):
        ult.append(await pg.evaluate("()=>window.scrollY"))
        if len(ult) >= 3 and ult[-1] == ult[-2] == ult[-3]:
            return True
        await pg.wait_for_timeout(100)
    return False


async def main():
    srv, URL = servir()
    R, info, errs = {}, {}, []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        for W in (320, 390, 440):
            for tema in ('light', 'dark'):
                for sin in (False, True):
                    n = f'{W}_{"noche" if tema == "dark" else "dia"}_{"sin_ahorro" if sin else "con_ahorro"}'
                    e0 = len(errs)
                    ctx = await b.new_context(viewport={'width': W, 'height': TAM[W]}, device_scale_factor=2, is_mobile=True, has_touch=True,
                                              locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block', color_scheme=tema)
                    ctx.set_default_timeout(8000); ctx.set_default_navigation_timeout(60000)
                    pg = await ctx.new_page()
                    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:300]))
                    pg.on('console', lambda m: errs.append('console: ' + m.text[:300]) if m.type == 'error' and not m.location.get('url', '').endswith('/favicon.ico') else None)
                    await pg.clock.set_fixed_time(RELOJ)
                    await pg.goto(URL + 'index.html')
                    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
                    await pg.wait_for_timeout(300)
                    await pg.evaluate(MONTAR, {'theme': tema, 'sin': sin})
                    await pg.wait_for_timeout(900)
                    Hy = await pg.evaluate(HOY)
                    # v7.114 · 6bq.5b 2 y 7 · la cajita ya no está en Hoy: se pasa a Tu plata con un toque de verdad en la pestaña y se baja
                    # hasta la fila del ahorro de «Tu mes» (6z.1), como haría una persona
                    await pg.click('#nav [data-tab="savings"]')
                    await pg.wait_for_timeout(700)
                    await pg.evaluate("(s)=>{const m=document.querySelector(s);if(m)m.scrollIntoView({block:'center',behavior:'instant'})}", FILA)
                    await pg.wait_for_timeout(400)
                    A = await pg.evaluate(ESTADO)
                    hay = bool(A.get('mini'))
                    if hay:
                        await pg.click(FILA)
                        await pg.wait_for_timeout(400)
                    q = await quieta(pg)
                    await pg.wait_for_timeout(200)
                    D = await pg.evaluate(ESTADO)
                    info[n] = {'hoy': Hy, 'antes': A, 'despues': D, 'quieta': q}

                    oscuro_ok = A['oscuro'] == (tema == 'dark') and ((A['lum'] < 90) if tema == 'dark' else (A['lum'] > 200))
                    # v7.114 · spec 6bq.5b 2 (M2) y 7 · Hoy pintado, con sus cajitas, y sin la del ahorro (ni el id ni el rótulo)
                    R[f'ok_{n}_hoy_sin_la_cajita'] = Hy['tab'] == 'today' and Hy['pintado'] is True and Hy['mini'] is False and \
                        Hy['rotuloEnHoy'] is False and len(Hy['ebs']) >= 2
                    R[f'ok_control_{n}_estado'] = A['W'] == W and A['tab'] == 'savings' and oscuro_ok and \
                        ((A['saldo'] == 0) if sin else (A['saldo'] > 0))
                    R[f'ok_control_{n}_antes_en_tu_plata_sin_hoja_y_fila_a_la_vista'] = hay and not A['hoja'] and not A['ajustes'] and \
                        A['mini']['top'] >= 0 and A['mini']['bottom'] <= A['H'] and not A['mini']['tapada']
                    # v7.114 · 6bq.5b 2: «Las cifras quitadas siguen en Progreso» (antes: «la cajita sigue igual», con el mismo rótulo y saldo)
                    ptx = (D.get('prog') or {}).get('texto', '')
                    R[f'ok_{n}_las_cifras_siguen_en_progreso'] = bool(ptx) and D['rotulo'].lower() in ptx.lower() and D['saldoTxt'] in ptx
                    R[f'ok_control_{n}_la_pagina_quedo_quieta'] = q
                    R[f'ok_{n}_progreso_activa'] = D['tab'] == 'progress' and D['nav'] == ['progress']
                    R[f'ok_{n}_sin_hoja'] = not D['hoja'] and not D['pregunta'] and not D['ajustes']
                    R[f'ok_{n}_progreso_tiene_la_tarjeta_del_ahorro'] = bool(D.get('prog'))
                    pr = D.get('prog') or {}
                    R[f'ok_{n}_tarjeta_borde_de_arriba_en_pantalla'] = bool(pr) and -1 <= pr['top'] < D['H']
                    R[f'ok_{n}_tarjeta_borde_de_arriba_sin_tapar'] = bool(pr) and pr['tapada'] is False
                    R[f'ok_{n}_la_pagina_bajo_hasta_la_tarjeta'] = bool(pr) and D['y'] > 0
                    R[f'ok_control_{n}_sin_errores_de_consola'] = len(errs) == e0
                    await ctx.close()
        await b.close()
    srv.shutdown()

    oks = {k: v for k, v in R.items() if k.startswith('ok_')}
    fallan = [k for k, v in oks.items() if v is not True]
    out = dict(R)
    out['errores'] = errs[:10]
    out['info'] = info
    out['app'] = APP_DIR
    out['n_comprobaciones'] = len(oks)
    out['fallan'] = fallan
    out['_resultado'] = 'PASA' if not fallan else f'FALLA: {len(fallan)} de {len(oks)}'
    print(json.dumps(out, ensure_ascii=False, default=str, indent=1))
    assert oks and all(v is True for v in oks.values()), 'cajita_ahorro.py falla: ' + ', '.join(fallan[:60])


if __name__ == '__main__':
    asyncio.run(main())
