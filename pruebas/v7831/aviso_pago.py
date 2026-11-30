"""aviso_pago.py · prueba de la v7.83.1, spec 6z.9 «El aviso del pago no lo tapa el del logro».
Escrita desde el texto de «### 6z.9» del spec por otro agente, sin mirar cómo está hecho el cambio (del código solo saqué selectores e ids).

Qué mide (6z.9, «Prueba (la escribe otro)»): con los datos de ejemplo, en Hoy, se anota un pago extra que gana «Primer pago extra» (la fila
«Anotar un pago extra» `#extraCard .door`, la hoja con `#xAmt`/`#xDebt`, «Confirmar» `[data-action=extra-confirm]`):
  · el aviso del pago («Pago anotado. N horas a casa.», t('pay_toast')) se ve al menos 2 s: desde que #toast tiene ese texto y la clase `on`
    hasta que cambia de texto o pierde `on` pasan ≥ 2000 ms (registro con MutationObserver, que ve cada cambio aunque dure un cuadro);
    además, cada 25 ms entre 0,4 s y 2,0 s después de aparecer, el aviso tiene ese texto, `on`, opacidad ≥ 0,9, visibility visible y su
    rectángulo entero dentro de la pantalla, o sea que de verdad se ve (no se usa elementFromPoint: el aviso no recibe toques y no lo devuelve);
  · después sale el del logro: «Logro nuevo: Primer pago extra» (t('ach_new') con t('ach_extra1')) aparece después de que se fue el del pago
    (y ≥ 2000 ms después de que apareció), dentro de 9 s, y también se ve (opacidad ≥ 0,9 a los 0,5 s de aparecer).
El spec dice «al anotar un pago que gana un logro»; además de «Primer pago extra» (lo que pide la prueba del spec) se mide el mismo caso con
«Ya pagué» de «Tu próximo pago»: el último de los tres pagos del mes gana «Un mes al día» (ontime1). Es el mismo último pago que mide 6z.8.
390×844, de día, español, reloj fijo.

Controles (para que no pase vacía):
  · el logro no estaba ganado antes (S.earned sin `extra1` / sin `ontime1`) y quedó ganado después;
  · el pago se guardó (un pago más en S.payments; el extra con `extra:true`);
  · antes de abrir la hoja no había ningún aviso a la vista ni hoja abierta (lo del pago anterior ya se fue);
  · sin errores de consola ni de página.

Supuestos y dudas:
  · Los textos esperados salen del diccionario de la app con t() (no escribo las frases a mano): se comparan los prefijos de «Pago anotado.» y de
    «Logro nuevo:», y el nombre del logro. Si el pago ganara otro logro además, el aviso del logro podría nombrar ese; lo pido con el nombre de
    «Primer pago extra» porque es lo que dice el spec, y si no coincide falla a propósito (se ve en `info`).
  · «Se ve al menos 2 s» se mide desde que el aviso tiene el texto y `on` (la opacidad sube en 0,3 s) hasta que deja de tenerlos.
  · No comprobado en iPhone; solo Chromium. setTimeout corre con el reloj de verdad (el reloj fijo solo fija la fecha).
  · APP_DIR elige la app (por defecto ../../app, desde pruebas/v7831/); CHROME elige el navegador. Sin service worker.

Falla con la v7.83 (el aviso del pago duraba un cuadro y lo tapaba el del logro): `ok_*_aviso_del_pago_dura_2_s`, `ok_*_aviso_del_pago_se_ve`
y `ok_*_logro_sale_despues`, en los dos casos.

Uso (desde pruebas/):
  export CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
  APP_DIR=/ruta/a/app python v7831/aviso_pago.py
"""
import asyncio, functools, http.server, json, os, threading

from playwright.async_api import async_playwright

AQUI = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.abspath(os.environ.get('APP_DIR') or os.path.join(AQUI, '..', '..', 'app'))
CHROME = os.environ.get('CHROME') or next((p for p in ('/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', '/opt/pw-browsers/chromium') if os.path.exists(p)), None)
RELOJ = '2026-10-31T10:00:00-06:00'
W, H = 390, 844
MIN_MS = 2000


class _Callado(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def servir():
    h = functools.partial(_Callado, directory=APP_DIR)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f'http://127.0.0.1:{srv.server_address[1]}/'


MONTAR = """()=>{loadDemo('base');S.lang='es';S.theme='light';S.onboarded=true;S.toured=true;S.nameAsked=true;S.planDone=true;
  S.tips={today:true,debts:true,money:true,savings:true,progress:true};save(true);try{applyTheme()}catch(e){}
  try{if(sheetOpen())closeSheet(true)}catch(e){}tab='today';render();window.scrollTo(0,0);return true}"""

# registro de #toast: cada cambio (MutationObserver) y una muestra cada 25 ms con la opacidad, visibility y si está dentro de la pantalla
GRABAR = """()=>{const e=document.getElementById('toast');const T=()=>performance.now();const L={ev:[],mu:[],t0:T()};window.__aviso=L;
  const st=()=>({t:T(),txt:e.textContent,on:e.classList.contains('on')});L.ev.push(st());
  new MutationObserver(()=>{const s=st(),u=L.ev[L.ev.length-1];if(s.txt!==u.txt||s.on!==u.on)L.ev.push(s)}).observe(e,{attributes:true,childList:true,characterData:true,subtree:true});
  L.iv=setInterval(()=>{const r=e.getBoundingClientRect();
    const cs=getComputedStyle(e),dentro=r.width>0&&r.height>0&&r.left>=0&&r.top>=0&&r.right<=innerWidth&&r.bottom<=innerHeight;
    L.mu.push({t:T(),txt:e.textContent,on:e.classList.contains('on'),op:+cs.opacity,arriba:dentro&&cs.visibility==='visible'&&cs.display!=='none'})},25);
  return true}"""

ESTADO = """()=>({earned:(S.earned||[]).slice(),n:S.payments.length,ult:S.payments[S.payments.length-1]||null,hoja:sheetOpen(),
  aviso:document.getElementById('toast').classList.contains('on'),tab,
  pref_pago:t('pay_toast',{hours:'\\u0001'}).split('\\u0001')[0],pref_logro:t('ach_new',{name:'\\u0001'}).split('\\u0001')[0],
  logro_extra:t('ach_new',{name:t('ach_extra1')}),logro_mes:t('ach_new',{name:t('ach_ontime1')})})"""


def analizar(L, pref_pago, logro):
    ev, mu = L['ev'], L['mu']
    o = {'eventos': [{'ms': round(x['t'] - L['t0']), 'txt': x['txt'], 'on': x['on']} for x in ev]}
    ip = next((i for i, x in enumerate(ev) if x['on'] and x['txt'].startswith(pref_pago)), None)
    if ip is None:
        return o
    tp, txt = ev[ip]['t'], ev[ip]['txt']
    o['texto_pago'] = txt
    fin = next((x for x in ev[ip + 1:] if not (x['on'] and x['txt'] == txt)), None)
    o['pago_dura_ms'] = round((fin['t'] if fin else L['fin']) - tp)
    o['pago_se_fue'] = fin is not None
    ventana = [m for m in mu if tp + 400 <= m['t'] <= tp + MIN_MS]
    o['pago_muestras'] = len(ventana)
    o['pago_se_ve'] = len(ventana) >= 40 and all(m['txt'] == txt and m['on'] and m['op'] >= .9 and m['arriba'] for m in ventana)
    o['pago_malas'] = [{'ms': round(m['t'] - tp), 'txt': m['txt'], 'op': m['op'], 'arriba': m['arriba']} for m in ventana
                       if not (m['txt'] == txt and m['on'] and m['op'] >= .9 and m['arriba'])][:5]
    il = next((i for i, x in enumerate(ev) if i > ip and x['on'] and x['txt'] == logro), None)
    if il is not None:
        tl = ev[il]['t']
        o['logro_ms_desde_pago'] = round(tl - tp)
        o['logro_despues_de_irse_el_pago'] = fin is not None and tl >= fin['t']
        vis = [m for m in mu if tl + 500 <= m['t'] <= tl + 700]
        o['logro_se_ve'] = bool(vis) and all(m['txt'] == logro and m['op'] >= .9 for m in vis)
    o['logro_otro'] = [x['txt'] for x in ev[ip + 1:] if x['on'] and x['txt'] != txt][:3]
    return o


async def nueva(b, URL, errs):
    ctx = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=1, is_mobile=True, has_touch=True,
                              locale='es-CR', timezone_id='America/Costa_Rica', service_workers='block', color_scheme='light')
    ctx.set_default_timeout(8000); ctx.set_default_navigation_timeout(60000)
    await ctx.add_init_script('window.__v8Logros=true')  # 6v8.85 punto 6: la prueba mide el aviso del logro
    pg = await ctx.new_page()
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)[:300]))
    pg.on('console', lambda m: errs.append('console: ' + m.text[:300]) if m.type == 'error' and not m.location.get('url', '').endswith('/favicon.ico') else None)
    await pg.clock.set_fixed_time(RELOJ)
    await pg.goto(URL + 'index.html')
    await pg.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}")
    await pg.wait_for_timeout(300)
    await pg.evaluate(MONTAR)
    await pg.wait_for_timeout(2500)
    # el aviso de los datos de ejemplo («Logro nuevo: …» al montar) tiene que irse antes de medir
    await pg.wait_for_function("()=>!document.getElementById('toast').classList.contains('on')", timeout=10000)
    await pg.wait_for_timeout(600)
    return ctx, pg


async def medir(pg, clic):
    await pg.evaluate(GRABAR)
    await pg.click(clic)
    await pg.wait_for_timeout(9000)
    return await pg.evaluate("()=>{const L=window.__aviso;clearInterval(L.iv);L.fin=performance.now();return L}")


def comprobar(R, info, n, E0, E1, L, logro, id_logro, extra):
    A = analizar(L, E0['pref_pago'], logro)
    R[f'ok_control_{n}_estado_antes'] = E0['tab'] == 'today' and not E0['hoja'] and not E0['aviso'] and id_logro not in E0['earned']
    R[f'ok_control_{n}_pago_guardado_y_logro_ganado'] = E1['n'] == E0['n'] + 1 and bool(E1['ult']) and \
        (E1['ult'].get('extra') is True) == extra and id_logro in E1['earned']
    R[f'ok_control_{n}_salio_el_aviso_del_pago'] = 'texto_pago' in A
    R[f'ok_{n}_aviso_del_pago_dura_2_s'] = A.get('pago_dura_ms', 0) >= MIN_MS
    R[f'ok_{n}_aviso_del_pago_se_ve'] = A.get('pago_se_ve') is True
    R[f'ok_{n}_logro_sale_despues'] = A.get('logro_despues_de_irse_el_pago') is True and A.get('logro_ms_desde_pago', 0) >= MIN_MS
    R[f'ok_{n}_logro_se_ve'] = A.get('logro_se_ve') is True
    info[n] = A


async def main():
    srv, URL = servir()
    R, info, errs = {}, {}, []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)

        # ---------------------------------------------------------- «Anotar un pago extra» → «Primer pago extra»
        n = 'pago_extra'
        e0 = len(errs)
        ctx, pg = await nueva(b, URL, errs)
        E0 = await pg.evaluate(ESTADO)
        await pg.click('nav [data-lg-anotar]')
        await pg.click('#sheet.open .an-fila[data-an=extra]')
        await pg.wait_for_selector('#xAmt', state='visible')
        await pg.wait_for_timeout(500)
        deuda = await pg.evaluate("()=>{const d=S.debts.find(x=>x.id===document.getElementById('xDebt').value);return d?{id:d.id,saldo:d.balance}:null}")
        if deuda:
            await pg.fill('#xAmt', str(int(min(10000, deuda['saldo'] // 2))))
        await pg.wait_for_timeout(250)
        await pg.evaluate("()=>{const b=document.querySelector('#sheet.open #xFromSeg [data-v=otro]');if(b)b.click();}")  # 6v8.78 (P210): «De otro lado», después de medir la hoja y antes de confirmar (K175)
        L = await medir(pg, '[data-action="extra-confirm"]')
        E1 = await pg.evaluate(ESTADO)
        comprobar(R, info, n, E0, E1, L, E0['logro_extra'], 'extra1', True)
        info[n]['deuda'] = deuda and deuda['id']
        R[f'ok_control_{n}_sin_errores_de_consola'] = len(errs) == e0
        await ctx.close()

        # ---------------------------------------------------------- «Ya pagué», el último del mes → «Un mes al día»
        n = 'ya_pague_ultimo'
        e0 = len(errs)
        ctx, pg = await nueva(b, URL, errs)
        for _ in range(2):
            await pg.click('.focus-card [data-action=pay]')
            await pg.wait_for_selector('#sheet [data-action=pay-confirm]', state='visible')
            await pg.wait_for_timeout(500)
            await pg.click('#sheet [data-action=pay-confirm]')
            await pg.wait_for_timeout(8000)       # que se vayan el aviso del pago y el del logro de ese pago
        E0 = await pg.evaluate(ESTADO)
        await pg.click('.focus-card [data-action=pay]')
        await pg.wait_for_selector('#sheet [data-action=pay-confirm]', state='visible')
        await pg.wait_for_timeout(500)
        L = await medir(pg, '#sheet [data-action=pay-confirm]')
        E1 = await pg.evaluate(ESTADO)
        comprobar(R, info, n, E0, E1, L, E0['logro_mes'], 'ontime1', False)
        R[f'ok_control_{n}_era_el_ultimo_del_mes'] = await pg.evaluate("()=>monthPayments().every(x=>x.paid)")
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
    assert oks and all(v is True for v in oks.values()), 'aviso_pago.py falla: ' + ', '.join(fallan[:60])


if __name__ == '__main__':
    asyncio.run(main())
