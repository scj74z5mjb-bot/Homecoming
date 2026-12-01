"""revext · v7.114 · los cuatro arreglos de la revisión externa de la v7.113 (spec 6bq: H, L, S2 y S4). Cada uno tiene una prueba que puede fallar (regla 12).

Quién la escribió: otro agente que NO hizo el código; salió de 6bq.1 a 6bq.4 y 6bq.6 y de los guiones de la revisión (a_guardar, r_hoy, b_toast, b3, r_foco2), no del JS
de la app. De la app solo se usa lo que ya existía en la v7.113 para llegar a cada pantalla: loadDemo('base') (como los guiones), las pestañas, [data-action=pay],
[data-action=pay-confirm], #confirmYes/#confirmNo, #toast y los textos del spec. Los textos de los avisos se copian aquí del spec.

Qué mide cada caso (SOLO=caso corre uno; SOLO=h_pago_es,s4 corre varios):
  h_pago_es, h_pago_en      · localStorage.setItem tira error DESPUÉS de cargar. «Ya pagué» → «Anotar el pago» (y «¿Pagaste todo…?» si sale, se contesta «Sí»).
  h_deuda_es, h_deuda_en      Un MutationObserver sobre #toast anota cada texto que se ve. Con la falla: sale el aviso de error (6bq.1) y NINGÚN otro aviso se ve (ni «Pago
  h_fondo_es, h_fondo_en      anotado», ni «Ahorro actualizado», ni un logro). Control (mismo flujo, sin falla): sale el aviso de siempre y no el de error, y lo anotado
  h_extra_es, h_extra_en      quedó en localStorage. Deuda nueva, ahorro («Agregué») y pago extra («Me cayó plata extra») son los «algo más que se anote».
  h_arranque                · el almacenamiento está roto desde que la app arranca y la persona no toca nada: no sale el aviso (6bq.1, «al arrancar no se avisa»). Después de
                              tocar «Ya pagué» → «Anotar el pago» sí sale (prueba que la falla estaba y que el silencio del arranque es por la regla, no porque nada fallara).
  l_quitar, l_vacio         · L: quitar todas las deudas por la interfaz (Deudas → la deuda → «Quitar» → confirmar), o estado sin deudas escrito a mano: Hoy sin «Tu próximo pago»
                              y con «Armá tu plan». l_en_cero: deudas con saldo ₡0 → la tarjeta sigue (control).
  s2_320, s2_390            · S2: (1) pagar y a los ~0,9 s abrir el siguiente «Ya pagué»: ningún texto, campo ni botón de la hoja queda bajo el aviso (se mira en cuatro
                              momentos); (2) deshacer dos pagos seguidos en el Historial: ni el texto ni los botones de la 2.ª confirmación quedan bajo el aviso; (3) un logro
                              que estaba a la vista al abrir una hoja se va, no vuelve mientras la hoja sigue abierta, y vuelve a salir al cerrarla; (4) lo mismo con el aviso de 6bq.1. En cada paso hay un control
                              de que el aviso SÍ estaba a la vista antes de abrir (si no, el caso no mediría nada).
  s4                        · «¿Deshacer el último pago?» abierta sobre el Historial: 12 Tab y ninguno cae en un control de #sheet, .app ni .tabs (y alguno cae en la
                              confirmación: control). Al «Cancelar», Tab vuelve a llegar a la hoja y la hoja, la app y las pestañas quedan como estaban antes de preguntar (inertes o no); al «Deshacer» también.

No comprobado aquí: iPhone/Safari (VoiceOver, teclado externo), solo Chromium; «inert» en Safari viejo; el inglés del aviso espera el sí de Wilmer (6bq.1).
Usa assert; imprime un JSON por caso. App: primer argumento (carpeta o index.html) o APP=. Chromium: CHROME=.
"""
import asyncio, json, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v766'))
sys.path.insert(0, os.path.join(AQUI, '..', 'lista6l'))
from _v766 import esperar, cerrar_hoja, estado, deuda  # noqa: E402,F401
from _v764 import correr_casos, EXTRA_INIT  # noqa: E402,F401
from _comun import FUENTE, nueva_deuda_deudas, guardar_deuda_deudas, ir  # noqa: E402,F401

# ---------------------------------------------------------------- textos del spec (6bq.1, 6bq.2), tal cual; los de éxito son los de siempre de la v7.113
ERR = {'es': 'No se pudo guardar en este teléfono.', 'en': "Couldn't save on this phone."}
OK = {'pago': {'es': 'Pago anotado', 'en': 'Payment saved'}, 'fondo': {'es': 'Ahorro actualizado', 'en': 'Savings updated'},
      'extra': {'es': 'Pago anotado', 'en': 'Payment saved'}}   # «Me cayó plata extra» usa el mismo aviso de pago
SI_ERA_TODO = ('Sí, era todo', "Yes, that's it")
PROXIMO = 'Tu próximo pago'
ARMA = 'Armá tu plan'

# ---------------------------------------------------------------- guiones dentro de la página
# El almacenamiento deja de guardar: setItem tira el error que tira un teléfono lleno o en modo privado.
ROTO = "()=>{Storage.prototype.setItem=function(){throw new DOMException('lleno','QuotaExceededError')}}"
# Cada cambio de #toast (texto, clase) queda en window.__log como [ms, ¿se ve?, ¿es de logro?, texto]. «Se ve» = clase .on.
# K233 (spec 6v8.75, P205): el aviso de «No se pudo guardar» es una caja (.cg-caja: .cg-t con la primera línea y .cg-2 con la segunda, «×» y «Descargar respaldo») que se
# queda. En el registro el texto del aviso es su PRIMERA línea (el primer texto de .cg-t) y el quinto lugar dice si es la caja; sin caja es todo el texto.
L1 = """(t)=>{const c=t.classList.contains('cg-caja')&&t.querySelector('.cg-t');return c?[...c.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join('').replace(/\\s+/g,' ').trim():t.textContent.replace(/\\s+/g,' ').trim()}"""
OBS = """()=>{window.__log=[];window.__l1=""" + L1 + """;const t=document.getElementById('toast');
 const f=()=>window.__log.push([Math.round(performance.now()),t.classList.contains('on'),t.classList.contains('ach'),window.__l1(t),t.classList.contains('cg-caja')]);
 new MutationObserver(f).observe(t,{childList:true,characterData:true,subtree:true,attributes:true});}"""
# Lo que de la hoja o de la confirmación queda debajo del aviso que se ve (rectángulos que se cruzan más de 1 px en los dos sentidos).
TAPA = """(sel)=>{const t=document.getElementById('toast');if(!t||!t.classList.contains('on'))return {on:false,hits:[]};
 const r=t.getBoundingClientRect();const hits=[];
 for(const e of document.querySelectorAll(sel)){if(!e.getClientRects().length)continue;const cs=getComputedStyle(e);if(cs.visibility==='hidden'||cs.display==='none')continue;
  const q=e.getBoundingClientRect();if(q.width<1||q.height<1)continue;
  const ix=Math.min(r.right,q.right)-Math.max(r.left,q.left),iy=Math.min(r.bottom,q.bottom)-Math.max(r.top,q.top);
  if(ix>1&&iy>1)hits.push((e.id||e.dataset.action||e.tagName)+'|'+e.textContent.replace(/\\s+/g,' ').trim().slice(0,28));}
 const c=t.classList.contains('cg-caja')&&t.querySelector('.cg-t');   // K233: de la caja de 6v8.75 se lee la primera línea
 return {on:true,texto:(c?[...c.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join(''):t.textContent).replace(/\\s+/g,' ').trim().slice(0,40),hits:hits.slice(0,6)};}"""
SEL_HOJA = '#sheet input,#sheet button,#sheet summary,#sheet h3,#sheet p,#sheet label'
SEL_CONF = '#confirmText,#confirmYes,#confirmNo'


# K233 (spec 6v8.85 punto 6, capa v8/js/99f-sin-logros.js): los logros están fuera de la beta; las pruebas que miden el aviso «Logro nuevo» lo prenden con un init script
# antes de cargar la página. Solo estos casos lo piden (preparar(..., logros=True) o nueva(..., init=LOGROS)); el ayudante _v764 no cambia para las demás pruebas.
LOGROS = ["window.__v8Logros = true;"]


# ---------------------------------------------------------------- ayudas
async def aviso_fuera(pg, max_ms=7000):
    """Espera a que no haya aviso a la vista (los de logro duran unos 4 s)."""
    t = 0
    while t < max_ms:
        if not await pg.evaluate("()=>document.getElementById('toast').classList.contains('on')"):
            return True
        await esperar(pg, 250); t += 250
    return False


async def preparar(nueva, lang='es', W=390, H=844, demo='base', logros=False):
    """La app con los datos de ejemplo (como los guiones de la revisión), en el idioma pedido, sin aviso a la vista."""
    ctx, pg, errs = await nueva(W, H, init=LOGROS if logros else ())
    await pg.evaluate("([l,k])=>{S.lang=l;loadDemo(k);S.lang=l;S.tips={today:true,debts:true,money:true,savings:true,progress:true};S.toured=true;save(true);render(true);}", [lang, demo])
    await esperar(pg, 900)
    await aviso_fuera(pg)
    return ctx, pg, errs


async def textos_vistos(pg):
    log = await pg.evaluate("()=>window.__log")
    return log, [x[3] for x in log if x[1]]


async def clic_si_era_todo(pg):
    """Si tras «Anotar el pago» sale «¿Pagaste todo…?», contesta que sí."""
    await esperar(pg, 600)
    est = await pg.evaluate("""(ys)=>{const s=document.getElementById('sheet');if(!s||!s.classList.contains('open'))return false;
        for(const b of s.querySelectorAll('button')){const x=b.textContent.replace(/\\s+/g,' ').trim();if(ys.some(y=>x.startsWith(y.slice(0,6))&&x.length<30)){b.setAttribute('data-ayuda','1');return true}}return false}""", list(SI_ERA_TODO))
    if est:
        await pg.click('[data-ayuda="1"]'); await esperar(pg, 500)
    return est


async def hacer_pago(pg):
    await pg.click('.tabs [data-tab=today]'); await esperar(pg, 500)
    await pg.click('#view [data-action=pay]'); await esperar(pg, 700)
    await pg.click('#sheet [data-action=pay-confirm]')
    return await clic_si_era_todo(pg)


async def hacer_deuda(pg, lang):
    await nueva_deuda_deudas(pg)
    await guardar_deuda_deudas(pg, {'tipo': 'loan', 'nombre': 'Moto prueba', 'saldo': 500000, 'tasa': 24, 'minimo': 30000, 'dia': 12})


async def hacer_fondo(pg, lang):
    await pg.click('.tabs [data-tab=progress]'); await esperar(pg, 600)
    await pg.click('#view [data-action=fund][data-k=add]'); await esperar(pg, 700)
    await pg.fill('#fAmt', '5000')
    await pg.click('#sheet [data-action=fund-save]'); await esperar(pg, 400)


async def hacer_extra(pg, lang):
    await pg.click('.tabs [data-tab=today]'); await esperar(pg, 500)
    await pg.evaluate("document.querySelector('#view [data-action=extra]').click()"); await esperar(pg, 700)
    await pg.fill('#xAmt', '1000')
    # 6v8.78 (P210): la hoja pregunta «¿De dónde salió esta plata?» y sin respuesta no anota: «De otro lado» es el pago extra de siempre (como 5f9c3b69 en v710.py)
    await pg.evaluate("()=>{const b=document.querySelector('#sheet.open #xFromSeg [data-v=otro]');if(b)b.click();}"); await esperar(pg, 200)
    await pg.click('#xBtn'); await esperar(pg, 600)
    yes = pg.locator('#confirmYes')
    if await pg.evaluate("()=>document.getElementById('confirm').classList.contains('open')"):
        await yes.click(); await esperar(pg, 500)


# lo guardado de verdad (localStorage) para el control «lo anotado quedó en el teléfono»
GUARDADO = {
    'pago': "()=>JSON.parse(localStorage.getItem(KEY)).payments.length",
    'deuda': "()=>JSON.parse(localStorage.getItem(KEY)).debts.length",
    'fondo': "()=>JSON.parse(localStorage.getItem(KEY)).fund.balance",
    'extra': "()=>JSON.parse(localStorage.getItem(KEY)).payments.length",
}


async def una_vez_h(nueva, lang, que, falla):
    ctx, pg, errs = await preparar(nueva, lang, logros=True)   # K233: con la capa 99f los logros no salen; el caso mide que con la falla no se anuncian y que sin ella sí
    antes = await pg.evaluate(GUARDADO[que])
    await pg.evaluate(OBS)
    if falla:
        await pg.evaluate(ROTO)
    if que == 'pago':
        await hacer_pago(pg)
    else:
        await {'deuda': hacer_deuda, 'fondo': hacer_fondo, 'extra': hacer_extra}[que](pg, lang)
    await esperar(pg, 4800)
    log, vistos = await textos_vistos(pg)
    despues = await pg.evaluate(GUARDADO[que])
    en_pantalla = await pg.evaluate("()=>({pays:S.payments.length,debts:S.debts.length,fund:S.fund.balance})")
    await ctx.close()
    return {'vistos': vistos, 'log': [[x[0] - (log[0][0] if log else 0)] + x[1:] for x in log], 'antes': antes, 'despues': despues, 'pantalla': en_pantalla, 'errores': errs}


def caso_h(lang, que):
    async def fn(nueva):
        c = await una_vez_h(nueva, lang, que, False)    # control: sin falla
        f = await una_vez_h(nueva, lang, que, True)     # con la falla
        err, ok = ERR[lang], OK.get(que, {}).get(lang)
        R = {'info_control_vistos': c['vistos'], 'info_falla_vistos': f['vistos'], 'info_falla_log': f['log'], 'info_guardado': [c['antes'], c['despues'], f['antes'], f['despues']]}
        # control: el cambio quedó guardado de verdad, no sale el aviso de error, y (si el flujo tiene aviso de éxito) sale el de siempre
        R['ok_control_quedo_guardado'] = c['despues'] != c['antes']
        R['ok_control_sin_aviso_de_error'] = err not in c['vistos']
        if ok:
            R['ok_control_aviso_de_siempre'] = any(v.startswith(ok) for v in c['vistos'])
        # con la falla: no quedó guardado (la falla de verdad estaba), sale el aviso de error, y no sale NINGÚN otro aviso
        R['ok_falla_no_quedo_guardado'] = f['despues'] == f['antes']
        R['ok_falla_sale_el_aviso_de_error'] = err in f['vistos']
        # 6bq.1: durante 1,5 s después del aviso de error no se ve otro aviso (la acción pudo llamar a toast() antes o después de save())
        t0 = next((x[0] for x in f['log'] if x[1] and x[3] == err), None)
        en_ventana = [x[3] for x in f['log'] if x[1] and t0 is not None and x[0] - t0 <= 1500]
        R['ok_falla_ningun_otro_aviso_en_1_5_s'] = t0 is not None and all(v == err for v in en_ventana)
        # 6bq.1 (f2fdc361): un logro ganado mientras el teléfono no guarda no se anuncia, ni dentro de la ventana ni después (toda la espera, 4,8 s)
        R['info_logros_vistos_con_falla'] = [x[3] for x in f['log'] if x[1] and x[2]]
        R['ok_falla_ningun_logro_en_toda_la_espera'] = not any(x[1] and x[2] for x in f['log'])
        if que == 'pago':   # control: sin la falla el mismo flujo sí anuncia su logro (si no, la condición de arriba no mediría nada)
            R['ok_control_el_logro_si_sale'] = any(x[1] and x[2] for x in c['log'])
        if ok:
            R['ok_falla_sin_aviso_de_exito'] = not any(v.startswith(ok) for v in f['vistos'])
        R['errores'] = c['errores'] + f['errores']
        return R
    return fn


async def caso_arranque(nueva):
    # El estado va guardado de antes; el guion rompe setItem solo si el estado guardado trae la marca de la prueba, o sea desde que arranca la app con ese estado. Nadie toca nada.
    # 20 nov (spec 6v8.45, sin PRO; la idea es del otro agente, tanda 3 Parte IV, y Revisión la dio por buena): antes la marca era «ya hay estado». Desde la capa 69 la app guarda
    # al abrirse la primera vez (prende el PRO), así que la página de en medio ya no podía escribir el estado de la prueba. La marca propia no depende del PRO.
    guion = "if((localStorage.getItem('homecoming.v7.proto')||'').indexOf('__revext_arranque')>=0){Storage.prototype.setItem=function(){throw new DOMException('lleno','QuotaExceededError')}}"
    ctx, pg, errs = await nueva(390, 844, est=estado([deuda('d1', 'Tarjeta', 'card', 600000, 40000, 5), deuda('d2', 'Carro', 'loan', 3000000, 90000, 20)], __revext_arranque=1), init=[guion])
    # observador lo más temprano que se puede (la app ya cargó; si el aviso hubiera salido al arrancar, sigue a la vista un rato)
    visto_al_cargar = await pg.evaluate("()=>{const t=document.getElementById('toast');return t.classList.contains('on')?t.textContent.trim():null}")
    roto = await pg.evaluate("()=>{try{localStorage.setItem('x','y');return false}catch(e){return true}}")
    await pg.evaluate(OBS)
    await esperar(pg, 3500)
    log, vistos = await textos_vistos(pg)
    # ya con una persona tocando: ahora sí tiene que avisar
    await pg.evaluate(OBS)
    await pg.click('.tabs [data-tab=today]'); await esperar(pg, 400)
    await pg.click('#view [data-action=pay]'); await esperar(pg, 700)
    await pg.click('#sheet [data-action=pay-confirm]')
    await clic_si_era_todo(pg)
    await esperar(pg, 1500)
    _, vistos2 = await textos_vistos(pg)
    await ctx.close()
    return {'info_vistos_sin_tocar': vistos, 'info_vistos_tras_tocar': vistos2,
            'ok_control_el_almacenamiento_estaba_roto': roto,
            'ok_sin_aviso_al_arrancar': not (visto_al_cargar or '').startswith(ERR['es']) and ERR['es'] not in vistos,   # K233: la caja trae más texto después de la primera línea
            'ok_control_tras_tocar_si_avisa': ERR['es'] in vistos2,
            'errores': errs}


# ---------------------------------------------------------------- L
async def texto_hoy(pg):
    await pg.click('.tabs [data-tab=today]'); await esperar(pg, 900)
    return await pg.evaluate("()=>document.getElementById('view').textContent.replace(/\\s+/g,' ')")


async def quitar_todas(pg):
    await ir(pg, 'debts')
    quitadas = 0
    for _ in range(12):
        ids = await pg.evaluate("()=>[...document.querySelectorAll('#view [data-action=dhist][data-id]')].map(e=>e.dataset.id).filter(Boolean)")
        if not ids:
            break
        await pg.click(f'#view [data-action=dhist][data-id="{ids[0]}"]'); await esperar(pg, 700)
        await pg.click('#sheet [data-action=edit]'); await esperar(pg, 700)
        await pg.click('#sheet [data-action=debt-remove]'); await esperar(pg, 550)
        await pg.click('#confirmYes'); await esperar(pg, 800)
        await cerrar_hoja(pg)
        quitadas += 1
    return quitadas


async def caso_l_quitar(nueva):
    ctx, pg, errs = await preparar(nueva)
    antes = await texto_hoy(pg)
    n = await quitar_todas(pg)
    quedan = await pg.evaluate("()=>S.debts.length")
    hoy = await texto_hoy(pg)
    pagos = await pg.evaluate("()=>S.payments.length")
    await ctx.close()
    return {'info_quitadas': n, 'info_pagos_que_quedan': pagos, 'info_hoy': hoy[:260],
            'ok_control_antes_si_estaba_la_tarjeta': PROXIMO in antes,
            'ok_se_quitaron_todas': quedan == 0 and n >= 1,
            'ok_sin_tu_proximo_pago': PROXIMO not in hoy,
            'ok_con_arma_tu_plan': ARMA in hoy,
            'errores': errs}


async def caso_l_vacio(nueva):
    ctx, pg, errs = await nueva(390, 844, est=estado([]))
    hoy = await texto_hoy(pg)
    n = await pg.evaluate("()=>S.debts.length")
    await ctx.close()
    return {'info_hoy': hoy[:260], 'ok_sin_deudas': n == 0, 'ok_sin_tu_proximo_pago': PROXIMO not in hoy, 'ok_con_arma_tu_plan': ARMA in hoy, 'errores': errs}


async def caso_l_en_cero(nueva):
    ctx, pg, errs = await preparar(nueva)
    await pg.evaluate("()=>{S.debts.forEach(d=>{d.balance=0});save(true);render(true);}")
    hoy = await texto_hoy(pg)
    n = await pg.evaluate("()=>[S.debts.length,S.debts.filter(d=>d.balance===0).length]")
    await ctx.close()
    return {'info_hoy': hoy[:260], 'ok_control_hay_deudas_en_cero': n[0] >= 1 and n[0] == n[1],
            'ok_la_tarjeta_sigue': PROXIMO in hoy, 'errores': errs}


# ---------------------------------------------------------------- S2
async def muestras(pg, sel, veces=(250, 600, 1200, 2600)):
    """Mira cuatro veces (ms desde la primera) qué queda bajo el aviso."""
    out, t = [], 0
    for ms in veces:
        await esperar(pg, ms - t); t = ms
        out.append(await pg.evaluate(TAPA, sel))
    return out


def sin_tapar(ms):
    return all(not m['hits'] for m in ms)


def caso_s2(W, H):
    async def fn(nueva):
        R = {}
        # --- camino 1: pagar y abrir enseguida el siguiente «Ya pagué»
        ctx, pg, errs = await preparar(nueva, 'es', W, H, logros=True)
        await pg.click('#view [data-action=pay]'); await esperar(pg, 700)
        await pg.click('#sheet [data-action=pay-confirm]'); await esperar(pg, 900)
        antes = await pg.evaluate(TAPA, '#view')
        R['info_1_antes'] = antes.get('texto')
        R['ok_1_control_el_aviso_estaba_a_la_vista'] = bool(antes['on'])
        hay = await pg.evaluate("()=>!!document.querySelector('#view [data-action=pay]')")
        R['ok_1_control_hay_otro_ya_pague'] = hay
        if hay:
            await pg.click('#view [data-action=pay]')
            ms = await muestras(pg, SEL_HOJA)
            R['info_1_tapa'] = [m['hits'] for m in ms]
            R['ok_1_hoja_abierta'] = await pg.evaluate("()=>document.getElementById('sheet').classList.contains('open')")
            R['ok_1_nada_de_la_hoja_bajo_el_aviso'] = sin_tapar(ms)
        R['errores_1'] = errs
        await ctx.close()
        # --- camino 2: deshacer dos pagos seguidos
        ctx, pg, errs = await preparar(nueva, 'es', W, H, logros=True)
        await pg.click('.tabs [data-tab=progress]'); await esperar(pg, 700)
        await pg.click('#view [data-action=pays]'); await esperar(pg, 800)
        await pg.click('#sheet [data-action=undo-pay]'); await esperar(pg, 500)
        await pg.click('#confirmYes'); await esperar(pg, 900)
        antes = await pg.evaluate(TAPA, '#sheet')
        R['info_2_antes'] = antes.get('texto')
        R['ok_2_control_el_aviso_estaba_a_la_vista'] = bool(antes['on'])
        hay = await pg.evaluate("()=>!!document.querySelector('#sheet [data-action=undo-pay]')")
        R['ok_2_control_hay_un_segundo_pago_que_deshacer'] = hay
        if hay:
            await pg.click('#sheet [data-action=undo-pay]')
            ms = await muestras(pg, SEL_CONF)
            R['info_2_tapa'] = [m['hits'] for m in ms]
            R['ok_2_segunda_confirmacion_abierta'] = await pg.evaluate("()=>document.getElementById('confirm').classList.contains('open')")
            R['ok_2_nada_de_la_confirmacion_bajo_el_aviso'] = sin_tapar(ms)
        R['errores_2'] = errs
        await ctx.close()
        # --- logro a la vista que una hoja iba a tapar: se va, no vuelve con la hoja abierta, vuelve al cerrarla
        ctx, pg, errs = await nueva(W, H, init=LOGROS)
        await pg.evaluate(OBS)
        await pg.evaluate("()=>{loadDemo('base');S.tips={today:true,debts:true,money:true,savings:true,progress:true};S.toured=true;save(true);render(true);}")
        t = 0
        while t < 5000 and not await pg.evaluate("()=>{const e=document.getElementById('toast');return e.classList.contains('on')&&e.classList.contains('ach')}"):
            await esperar(pg, 200); t += 200
        texto = await pg.evaluate("()=>document.getElementById('toast').textContent.replace(/\\s+/g,' ').trim()")
        R['info_3_logro'] = texto
        R['ok_3_control_el_logro_estaba_a_la_vista'] = texto.startswith('Logro nuevo')
        await esperar(pg, 450)
        n0 = len((await pg.evaluate("()=>window.__log")))
        await pg.click('#view [data-action=pay]'); await esperar(pg, 500)
        a = await pg.evaluate(TAPA, SEL_HOJA)
        R['ok_3_se_fue_al_abrir_la_hoja'] = not a['on']
        await esperar(pg, 1500)
        R['ok_3_no_vuelve_con_la_hoja_abierta'] = not (await pg.evaluate(TAPA, SEL_HOJA))['on']
        n1 = len(await pg.evaluate("()=>window.__log"))
        await cerrar_hoja(pg)
        vuelve, t = False, 0
        while t < 9000 and not vuelve:
            await esperar(pg, 300); t += 300
            log = await pg.evaluate("()=>window.__log")
            vuelve = any(x[1] and x[3] == texto for x in log[n1:])
        R['ok_3_vuelve_al_cerrar_la_hoja'] = vuelve
        R['errores_3'] = errs
        await ctx.close()
        # --- lo mismo con el aviso de 6bq.1 («No se pudo guardar…»): se va al abrir la hoja y vuelve al cerrarla
        ctx, pg, errs = await preparar(nueva, 'es', W, H, logros=True)
        await pg.evaluate(OBS)
        await pg.evaluate(ROTO)
        await pg.click('#view [data-action=pay]'); await esperar(pg, 700)
        await pg.click('#sheet [data-action=pay-confirm]')
        await clic_si_era_todo(pg)
        t = 0
        while t < 3000 and not await pg.evaluate("(e)=>{const x=document.getElementById('toast');return x.classList.contains('on')&&window.__l1(x)===e}", ERR['es']):
            await esperar(pg, 100); t += 100
        await esperar(pg, 400)
        antes = await pg.evaluate(TAPA, '#view')
        R['ok_4_control_el_aviso_de_error_estaba_a_la_vista'] = bool(antes['on']) and antes.get('texto') == ERR['es'][:40]
        hay = await pg.evaluate("()=>!!document.querySelector('#view [data-action=pay]')")
        R['ok_4_control_hay_otro_ya_pague'] = hay
        if hay:
            await pg.click('#view [data-action=pay]'); await esperar(pg, 500)
            R['ok_4_se_fue_al_abrir_la_hoja'] = not (await pg.evaluate(TAPA, SEL_HOJA))['on']
            await esperar(pg, 1200)
            R['ok_4_no_vuelve_con_la_hoja_abierta'] = not (await pg.evaluate(TAPA, SEL_HOJA))['on']
            n1 = len(await pg.evaluate("()=>window.__log"))
            await cerrar_hoja(pg)
            vuelve, t = False, 0
            while t < 5000 and not vuelve:
                await esperar(pg, 300); t += 300
                vuelve = any(x[1] and x[3] == ERR['es'] for x in (await pg.evaluate("()=>window.__log"))[n1:])
            R['ok_4_vuelve_al_cerrar_la_hoja'] = vuelve
        R['errores_4'] = errs
        await ctx.close()
        return R
    return fn


# ---------------------------------------------------------------- S4
DONDE = """()=>{const a=document.activeElement;if(!a||a===document.body||a===document.documentElement)return {donde:'body',el:''};
 const en=(s)=>!!a.closest(s);
 return {donde:en('#confirm')?'confirm':en('#sheet')?'sheet':en('.app')?'app':en('.tabs')?'tabs':'otro',el:(a.id||a.dataset.action||a.tagName)+'|'+a.textContent.replace(/\\s+/g,' ').trim().slice(0,20)}}"""
INERTES = "()=>({sheet:document.getElementById('sheet').inert,app:[...document.querySelectorAll('.app')].some(x=>x.inert),tabs:[...document.querySelectorAll('.tabs')].some(x=>x.inert)})"


async def tabs(pg, n=12):
    out = []
    for _ in range(n):
        await pg.keyboard.press('Tab'); await esperar(pg, 60)
        out.append(await pg.evaluate(DONDE))
    return out


async def caso_s4(nueva):
    ctx, pg, errs = await preparar(nueva)
    await pg.click('.tabs [data-tab=progress]'); await esperar(pg, 700)
    await pg.click('#view [data-action=pays]'); await esperar(pg, 800)
    antes_inerte = await pg.evaluate(INERTES)   # con la hoja abierta: así quedan la hoja, la app y las pestañas antes de preguntar
    await pg.click('#sheet [data-action=undo-pay]'); await esperar(pg, 600)
    R = {'info_inertes_antes': antes_inerte, 'ok_confirmacion_abierta': await pg.evaluate("()=>document.getElementById('confirm').classList.contains('open')")}
    R['info_inertes_con_confirmacion'] = await pg.evaluate(INERTES)
    R['ok_con_confirmacion_hoja_app_y_pestanas_inertes'] = all((await pg.evaluate(INERTES)).values())   # 6bq.4, primera línea
    T = await tabs(pg)
    R['info_tab_con_confirmacion'] = [x['donde'] + ':' + x['el'] for x in T]
    R['ok_ningun_tab_cae_en_la_hoja_la_app_ni_las_pestanas'] = all(x['donde'] in ('confirm', 'body', 'otro') for x in T)
    R['ok_control_algun_tab_cae_en_la_confirmacion'] = any(x['donde'] == 'confirm' for x in T)
    await pg.click('#confirmNo'); await esperar(pg, 600)
    R['ok_cancelar_cerro_la_confirmacion'] = not await pg.evaluate("()=>document.getElementById('confirm').classList.contains('open')")
    R['ok_la_hoja_sigue_abierta'] = await pg.evaluate("()=>document.getElementById('sheet').classList.contains('open')")
    R['info_inertes_tras_cancelar'] = await pg.evaluate(INERTES)
    T2 = await tabs(pg)
    R['info_tab_tras_cancelar'] = [x['donde'] + ':' + x['el'] for x in T2]
    R['ok_tras_cancelar_tab_vuelve_a_la_hoja'] = any(x['donde'] == 'sheet' for x in T2)
    R['ok_tras_cancelar_inertes_como_estaban'] = (await pg.evaluate(INERTES)) == antes_inerte
    # y al contestar «Deshacer» vuelve todo como estaba
    R['ok_tras_cancelar_la_hoja_responde'] = not (await pg.evaluate(INERTES))['sheet']
    if R['ok_tras_cancelar_la_hoja_responde'] and await pg.evaluate("()=>!!document.querySelector('#sheet [data-action=undo-pay]')"):
        await pg.click('#sheet [data-action=undo-pay]'); await esperar(pg, 600)
        await pg.click('#confirmYes'); await esperar(pg, 900)
        R['info_inertes_tras_deshacer'] = await pg.evaluate(INERTES)
        R['ok_tras_deshacer_inertes_como_estaban'] = (await pg.evaluate(INERTES)) == antes_inerte
    R['errores'] = errs
    await ctx.close()
    return R


CASOS = [('h_pago_es', caso_h('es', 'pago')), ('h_pago_en', caso_h('en', 'pago')),
         ('h_deuda_es', caso_h('es', 'deuda')), ('h_deuda_en', caso_h('en', 'deuda')),
         ('h_fondo_es', caso_h('es', 'fondo')), ('h_fondo_en', caso_h('en', 'fondo')),
         ('h_extra_es', caso_h('es', 'extra')), ('h_extra_en', caso_h('en', 'extra')),
         ('h_arranque', caso_arranque),
         ('l_quitar', caso_l_quitar), ('l_vacio', caso_l_vacio), ('l_en_cero', caso_l_en_cero),
         ('s2_320', caso_s2(320, 568)), ('s2_390', caso_s2(390, 844)),
         ('s4', caso_s4)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'revext v7.114'))
