"""typtest.py · borrador del 21 oct (tour y «Ya pagué»): el tercer consejo de Deudas enseña el deslizar con una demostración que no anota nada.
Escrita desde docs/investigacion/2026-10-21/tour-yapague/spec-borrador.md (opción recomendada en las tres preguntas: 1A, 2A, 3A).
Ojo (regla 12): la escribió el mismo que hizo el prototipo; no es independiente. Antes de construir de verdad, la vuelve a escribir otro.
27 oct: copiada sin cambios a proto/v770-yapague (base dc966a0, v7.66.8 unida): los selectores (.sw-row, .row-btn, .sw-pay, #dList, #dcar,
#tourN/#tourT/#tourB, data-action=dmode) siguen iguales. Falla con dc966a0 sin el prototipo (y1, y2, y3, y5 en ok_hay_paso_3) y con los mutantes m1 y m2.

Casos (todos con los datos de ejemplo de la app, escritos a mano aquí; reloj fijo: miércoles 21 oct 2026, 10:00 en Costa Rica):
  y1  440×956 ES, con movimiento: el paso 3 de 3 dice el texto del spec; «Tus deudas» se ve en lista durante el paso; la fila se corre lo que
      mide «Ya pagué» (≥ 100 px), el círculo gris queda encima de «Ya pagué», la fila vuelve a 0; ningún dato cambia; no se abre ninguna hoja;
      con «Listo» vuelve el carrusel; la pista vieja (#swHint) no sale.
  y2  320×568 EN, con movimiento: textos en inglés; la tarjeta del recorrido no tapa la fila que se mueve.
  y3  440×956 ES, «reducir movimiento»: la fila sale abierta y quieta (sin animaciones corriendo), con el círculo quieto; al terminar, cerrada.
  y4  sin pago pendiente este mes (las tres pagadas en octubre) y con una sola deuda: el paso no sale (2 de 2).
  y5  de noche (tema oscuro) 440×956: «Ya pagué» en albaricoque, texto legible (contraste ≥ 4,5:1).
Nada de esperas fijas para lo nuevo: se espera a una condición (wait_for_function) con un tope; si el tope se cumple, el caso falla.
Uso: CHROME=... python tourYP/typtest.py [carpeta-de-la-app]    SOLO=y1
"""
import asyncio, copy, json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v764'))
from _v764 import BASE, APP, KEY_POR_DEFECTO, correr_casos, contraste  # noqa: E402

RELOJ = '2026-10-21T10:00:00-06:00'
TX = {
    'es': {'t': 'Atajo para «Ya pagué»', 'b': 'En la lista, deslizá una deuda a la izquierda y tocá «Ya pagué». Deslizar solo no anota nada.',
           'n3': '3 de 3', 'n2': '2 de 2', 'pay': 'Ya pagué'},
    'en': {'t': 'Shortcut for “I paid”', 'b': 'In the list, swipe a debt to the left and tap “I paid”. Swiping alone records nothing.',
           'n3': '3 of 3', 'n2': '2 of 2', 'pay': 'I paid'},
}


def EJEMPLO(lang='es', theme='light'):
    """Los datos de ejemplo de la app (Ajustes › Más › Datos de ejemplo, «base»), copiados a mano. Pagos de agosto y septiembre: en octubre
    las tres deudas tienen su pago pendiente. Recorrido de Hoy visto; los consejos de Deudas no."""
    return {'lang': lang, 'theme': theme, 'cur': '₡', 'onboarded': True, 'name': '', 'nameAsked': True,
            'salary': 1450000, 'hours': 173, 'essentials': 800000, 'payday': 24, 'budget': 520000, 'method': 'snowball', 'planDone': True,
            'debts': [{'id': 'd1', 'name': 'Tarjeta BAC', 'type': 'card', 'balance': 620000, 'apr': 36, 'min': 55500, 'due': 5, 'ins': 0},
                      {'id': 'd2', 'name': 'Préstamo Popular', 'type': 'loan', 'balance': 6400000, 'apr': 18, 'min': 165000, 'due': 15, 'ins': 0},
                      {'id': 'd3', 'name': 'Carro', 'type': 'loan', 'balance': 9200000, 'apr': 11.5, 'min': 215000, 'due': 20, 'ins': 18000}],
            'fund': {'balance': 1800000, 'monthly': 60000, 'log': []}, 'yearly': [], 'aguinaldo': 0,
            'payments': [{'id': 'p1', 'debt': 'd2', 'date': '2026-08-15', 'total': 165000, 'interest': 96000, 'ins': 0},
                         {'id': 'p3', 'debt': 'd1', 'date': '2026-08-05', 'total': 140000, 'interest': 19000, 'ins': 0},
                         {'id': 'p4', 'debt': 'd2', 'date': '2026-09-15', 'total': 165000, 'interest': 95000, 'ins': 0},
                         {'id': 'p6', 'debt': 'd1', 'date': '2026-09-05', 'total': 140000, 'interest': 17000, 'ins': 0}],
            'toured': True, 'tips': {'today': True}}


DATOS = ['debts', 'payments', 'fund', 'budget', 'method', 'salary', 'essentials', 'yearly', 'payday']


async def nueva(b, W, H, est, reducir, tema=None):
    o = dict(viewport={'width': W, 'height': H}, locale='en-US' if est['lang'] == 'en' else 'es-CR', service_workers='block',
             timezone_id='America/Costa_Rica', reduced_motion='reduce' if reducir else 'no-preference', color_scheme=tema or 'light')
    ctx = await b.new_context(**o); ctx.set_default_timeout(10000)
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append('pageerror: ' + str(e)))
    pg.on('console', lambda m: errs.append('console: ' + m.text + ' ' + m.location.get('url', '')) if m.type == 'error' and '/api/sync' not in m.location.get('url', '') and not m.location.get('url', '').endswith('/favicon.ico') else None)
    await pg.clock.install(time=RELOJ)
    await pg.goto(BASE + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY_POR_DEFECTO, json.dumps(est)])
    await pg.goto(APP)
    await pg.wait_for_selector('.tabs [data-tab=debts]', state='visible')
    return ctx, pg, errs


async def datos(pg):
    return await pg.evaluate("(ks)=>{const s=JSON.parse(localStorage.getItem('%s')||'{}');const o={};ks.forEach(k=>o[k]=s[k]);return o}" % KEY_POR_DEFECTO, DATOS)


async def abrir_consejos(pg):
    """Deudas por primera vez: los consejos abren solos. Devuelve el texto de «n de total» del primero."""
    await pg.click('.tabs [data-tab=debts]')
    await pg.wait_for_function("()=>{const c=document.getElementById('tour');return c&&!c.hidden&&document.getElementById('tourN').textContent.trim()}", timeout=8000)
    return (await pg.text_content('#tourN')).strip()


async def ir_al_paso(pg, titulo, tope=4):
    """Toca «Siguiente» hasta que el título sea `titulo` (o se acabe el recorrido). Devuelve True si llegó."""
    for _ in range(tope):
        if (await pg.text_content('#tourT') or '').strip() == titulo:
            return True
        if await pg.evaluate("()=>document.getElementById('tour').hidden"):
            return False
        prev = (await pg.text_content('#tourN')).strip()
        await pg.click('#tourNext')
        await pg.wait_for_function("(p)=>{const c=document.getElementById('tour');return c.hidden||document.getElementById('tourN').textContent.trim()!==p}", arg=prev, timeout=5000)
    return (await pg.text_content('#tourT') or '').strip() == titulo


GRABAR = r"""()=>{const W=window.__yp={min:0,dot:false,payVis:false,vuelve_deslizando:false,done:false,t0:performance.now()};
  const tx=e=>{const m=getComputedStyle(e).transform;if(!m||m==='none')return 0;const v=m.match(/matrix\(([^)]+)\)/);return v?parseFloat(v[1].split(',')[4]):0};
  const f=()=>{const r=document.querySelector('#view .sw-row');if(r){const b=r.querySelector('.row-btn'),p=r.querySelector('.sw-pay');const x=tx(b);W.min=Math.min(W.min,x);
      if(p&&getComputedStyle(p).visibility==='visible'&&x<-60)W.payVis=true;if(W.min<=-100&&x>W.min+10&&x<-5)W.vuelve_deslizando=true;
      const pr=p&&p.getBoundingClientRect();
      for(const d of r.querySelectorAll('*')){if(d===b||d===p||b.contains(d)||p.contains(d))continue;const s=getComputedStyle(d),q=d.getBoundingClientRect();
        if(q.width>=30&&parseFloat(s.borderTopLeftRadius)>=q.width/2-1&&parseFloat(s.opacity)>.2&&pr){const cx=(q.left+q.right)/2,cy=(q.top+q.bottom)/2;
          if(cx>=pr.left&&cx<=pr.right&&cy>=pr.top&&cy<=pr.bottom&&x<-60)W.dot=true;}}
      if(W.min<-100&&Math.abs(x)<.5&&!r.getAnimations({subtree:true}).some(a=>a.playState==='running'))W.done=true;}
    if(!W.done&&performance.now()-W.t0<15000)requestAnimationFrame(f);};requestAnimationFrame(f);}"""


async def caso_mov(b, W, H, lang):
    R = {}
    ctx, pg, errs = await nueva(b, W, H, EJEMPLO(lang), reducir=False)
    try:
        antes = await datos(pg)
        R['info_n_primero'] = await abrir_consejos(pg)
        R['ok_hay_paso_3'] = await ir_al_paso(pg, TX[lang]['t'])
        R['info_titulo'] = (await pg.text_content('#tourT') or '').strip()
        if not R['ok_hay_paso_3']:
            return R
        await pg.evaluate(GRABAR)
        R['ok_cuerpo'] = (await pg.text_content('#tourB')).strip() == TX[lang]['b']
        R['ok_3_de_3'] = (await pg.text_content('#tourN')).strip() == TX[lang]['n3']
        R['ok_en_lista_durante'] = await pg.evaluate("()=>!!document.querySelector('#view #dList .sw-row')")
        try:
            await pg.wait_for_function("()=>window.__yp&&window.__yp.done", timeout=9000)
        except Exception:
            pass
        yp = await pg.evaluate("()=>window.__yp")
        R['info_grabado'] = yp
        R['ok_se_corre'] = yp['min'] <= -100
        R['ok_ya_pague_visible'] = yp['payVis']
        R['ok_circulo_sobre_ya_pague'] = yp['dot']
        R['ok_vuelve'] = yp['done']
        R['ok_vuelve_deslizando'] = yp['vuelve_deslizando']
        R['ok_texto_boton'] = await pg.evaluate("(t)=>{const p=document.querySelector('#view .sw-row .sw-pay');return !!p&&p.textContent.trim()===t}", TX[lang]['pay'])
        if W <= 340:
            R['ok_tarjeta_no_tapa_fila'] = await pg.evaluate("""()=>{const r=document.querySelector('#view .sw-row').getBoundingClientRect(),c=document.getElementById('tour').getBoundingClientRect();
              return (r.bottom<=c.top||r.top>=c.bottom)&&r.top>=0&&r.bottom<=innerHeight}""")
        R['ok_sin_hoja'] = not await pg.evaluate("()=>document.getElementById('sheet').classList.contains('open')")
        R['ok_fila_cerrada'] = await pg.evaluate("()=>!document.querySelector('#view .sw-row.open')")
        R['ok_recorrido_sigue_abierto'] = not await pg.evaluate("()=>document.getElementById('tour').hidden")
        if not R['ok_recorrido_sigue_abierto']:
            return R
        await pg.click('#tourNext')
        await pg.wait_for_function("()=>document.getElementById('tour').hidden", timeout=5000)
        R['ok_carrusel_al_terminar'] = await pg.evaluate("()=>!!document.getElementById('dcar')&&!document.getElementById('dList')")
        R['ok_datos_iguales'] = (await datos(pg)) == antes
        # la pista vieja ya no sale: en la lista, otro día
        await pg.clock.fast_forward('25:00:00')
        await pg.click('#view [data-action=dmode]')
        await pg.wait_for_selector('#dList')
        R['ok_sin_pista_vieja'] = not await pg.evaluate("()=>!!document.getElementById('swHint')")
    finally:
        R['errores'] = errs
        await ctx.close()
    return R


async def y1(b):
    return await caso_mov(b, 440, 956, 'es')


async def y2(b):
    return await caso_mov(b, 320, 568, 'en')


async def y3(b):
    R = {}
    ctx, pg, errs = await nueva(b, 440, 956, EJEMPLO('es'), reducir=True)
    try:
        antes = await datos(pg)
        await abrir_consejos(pg)
        R['ok_hay_paso_3'] = await ir_al_paso(pg, TX['es']['t'])
        if not R['ok_hay_paso_3']:
            return R
        await pg.wait_for_function("()=>{const r=document.querySelector('#view .sw-row.open');return !!r}", timeout=5000)
        R['ok_abierta_y_quieta'] = await pg.evaluate("""()=>{const r=document.querySelector('#view .sw-row.open'),b=r.querySelector('.row-btn');
            const m=new DOMMatrix(getComputedStyle(b).transform);return m.m41<=-100&&!r.getAnimations({subtree:true}).some(a=>a.playState==='running')}""")
        R['ok_circulo_quieto'] = await pg.evaluate("""()=>{const r=document.querySelector('#view .sw-row.open'),p=r.querySelector('.sw-pay').getBoundingClientRect();
            return [...r.querySelectorAll('*')].some(d=>{const q=d.getBoundingClientRect(),s=getComputedStyle(d);return q.width>=30&&parseFloat(s.borderTopLeftRadius)>=q.width/2-1&&
              (q.left+q.right)/2>=p.left&&(q.left+q.right)/2<=p.right})}""")
        await pg.click('#tourNext')
        await pg.wait_for_function("()=>document.getElementById('tour').hidden", timeout=5000)
        R['ok_cerrada_al_terminar'] = await pg.evaluate("()=>!document.querySelector('#view .sw-row.open')&&!!document.getElementById('dcar')")
        R['ok_datos_iguales'] = (await datos(pg)) == antes
    finally:
        R['errores'] = errs
        await ctx.close()
    return R


async def y4(b):
    R = {}
    e = EJEMPLO('es')
    e['payments'] = e['payments'] + [{'id': 'q1', 'debt': 'd1', 'date': '2026-10-05', 'total': 140000, 'interest': 17000, 'ins': 0},
                                     {'id': 'q2', 'debt': 'd2', 'date': '2026-10-15', 'total': 165000, 'interest': 94000, 'ins': 0},
                                     {'id': 'q3', 'debt': 'd3', 'date': '2026-10-20', 'total': 215000, 'interest': 87000, 'ins': 18000}]
    for nombre, est in (('todo_pagado', e), ('una_deuda', dict(EJEMPLO('es'), debts=EJEMPLO('es')['debts'][:1],
                                                               payments=[p for p in EJEMPLO('es')['payments'] if p['debt'] == 'd1']))):
        ctx, pg, errs = await nueva(b, 440, 956, est, reducir=True)
        try:
            n = await abrir_consejos(pg)
            R['info_' + nombre + '_n'] = n
            R['ok_' + nombre + '_sin_paso'] = not await ir_al_paso(pg, TX['es']['t'])
            R['ok_' + nombre + '_control_cuenta'] = n.endswith(' 2')
        finally:
            R['errores_' + nombre] = errs
            await ctx.close()
    return R


async def y5(b):
    R = {}
    ctx, pg, errs = await nueva(b, 440, 956, EJEMPLO('es', 'dark'), reducir=True, tema='dark')
    try:
        await abrir_consejos(pg)
        R['ok_hay_paso_3'] = await ir_al_paso(pg, TX['es']['t'])
        if R['ok_hay_paso_3']:
            await pg.wait_for_function("()=>!!document.querySelector('#view .sw-row.open')", timeout=5000)
            c = await pg.evaluate("()=>{const p=document.querySelector('#view .sw-row.open .sw-pay'),s=getComputedStyle(p);return [s.color,s.backgroundColor]}")
            R['info_colores'] = c
            k = contraste(c[0], c[1])
            R['info_contraste'] = None if k is None else round(k, 2)
            R['ok_contraste'] = k is not None and k >= 4.5
    finally:
        R['errores'] = errs
        await ctx.close()
    return R


CASOS = [('y1', y1), ('y2', y2), ('y3', y3), ('y4', y4), ('y5', y5)]

if __name__ == '__main__':
    # correr_casos llama fn(nueva); aquí cada caso arma su propio contexto con el navegador
    import _v764
    from playwright.async_api import async_playwright

    async def main():
        malos = []
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path=_v764.CHROME)
            for n, fn in CASOS:
                if _v764.SOLO and n not in _v764.SOLO:
                    continue
                try:
                    R = await fn(b)
                except Exception as ex:
                    R = {'excepcion': (type(ex).__name__ + ': ' + str(ex))[:400]}
                m = _v764.resultado(R)
                R['_resultado'] = 'PASA' if not m else 'FALLA: ' + ', '.join(m)
                print(json.dumps({'caso': n, **R}, ensure_ascii=False, indent=1)); sys.stdout.flush()
                if m:
                    malos.append(n)
            await b.close()
        print(json.dumps({'resumen': 'typtest', 'fallan': malos}, ensure_ascii=False))
        assert not malos, 'typtest falla: ' + ', '.join(malos)
    asyncio.run(main())
