"""bu_tasa.py · v7.116, spec 6bu.2 d y 6bu.5 (b2-6): la tasa que no se entiende y la pregunta de la tasa de más de 100%. Usa assert.

Regla 12: lo escribió un agente que NO escribió el spec ni escribe el código, desde 6bu.2 d, 6bu.5 y 6bu.15 (puntos 3, 9, 10 y 20, la parte de
la tasa). Reloj fijo: 13 nov 2026, 10:00 de Costa Rica. La tasa se escribe (fill), no se pega: la tasa no lleva data-amt.

Casos (SOLO=caso):
 Fallan con la v7.115:
  t3_wApr      «treinta y seis», «-5» y «1e30» en Armá tu plan → no avanza (la deuda no se agrega), sale `rate_bad` en wErr y NO «Falta la tasa».
               (La v7.115 guarda 0, 5 y 130.)
  t3_dApr      lo mismo en la hoja de la deuda: la hoja sigue abierta, `rate_bad` en dErr y S.debts no cambia.
  t9_wiz       «360» → sale «Revisá la tasa: ¿es 360% al año?» con «Sí» (confirmYes) y «Cambiar» (confirmNo, el de la izquierda) y el foco en
               «Cambiar» (document.activeElement es #confirmNo, 6bu.5 y 116-Q38). «Cambiar», Escape y tocar fuera del cuadro
               → la deuda no se agrega, el paso sigue en 1 con todo escrito y el foco en la tasa (texto seleccionado). «Sí» → la deuda queda con 360 y
               el paso avanza; editarla y «Guardar cambios» con la misma tasa no pregunta; cambiarla a 250 pregunta «¿es 250% al año?».
               «100.01» pregunta «¿es 100.01% al año?».
  t9_hoja      en la hoja de la deuda (debtSave) «150,5» → «Revisá la tasa: ¿es 150.5% al año?»; «Sí» guarda 150.5 y cierra la hoja.
  t9_en        en inglés: «Check the rate: is it 360% a year?» con «Yes» y «Change», y el foco en «Change» (#confirmNo, a la izquierda).
 Controles (pasan con la v7.115 y con la v7.116):
  t10_orden    6bu.15 punto 10 · tasa 360 con el mínimo vacío → sale el error del mínimo (wz_err_min, el texto de la v7.115) y no la pregunta.
               Control (116-Q38): con la v7.115 no puede fallar. Lo mata mTasaAntes (la pregunta antes de los otros errores).
  t20_bordes   punto 20 · una tasa de 100 exacta no pregunta (la deuda se agrega); con «No la sé» marcada y con una compra a cuotas no pregunta nunca;
               una deuda que ya tiene 360 (puesta por código) y se guarda en su hoja cambiándole solo el nombre no pregunta.
 Mutante que matan los controles: la v7.115 con una pregunta (ask) al empezar wizRead cuando la tasa es >= 100 (pregunta en 100 exacto y antes de
 los otros errores).

El foco (6bu.5 corregido, 116-Q38): va a «Cambiar», que es #confirmNo, el botón de la izquierda, como en todo ask(). La prueba afirma las tres
cosas: el foco en #confirmNo, que #confirmNo dice «Cambiar» y que va primero: a la izquierda de #confirmYes («Sí») cuando están en la misma
fila; a 320 px los dos botones van uno debajo del otro (ask() de la v7.115) y entonces «primero» es arriba. Mutante que lo mata: la pregunta
bien hecha pero con el foco en «Sí» (en t9_wiz y t9_en falla solo esa comprobación).

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/bu_tasa.py   (APPDIR=copia; V115=carpeta)
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402
import _campos as K  # noqa: E402

DIALOGO = r"""()=>{const c=document.getElementById('confirm');if(!c)return null;const open=c.classList.contains('open');const N=s=>(s||'').replace(/\s+/g,' ').trim();
  const a=document.activeElement;return {open,texto:N(document.getElementById('confirmText').textContent),si:N(document.getElementById('confirmYes').textContent),
  no:N(document.getElementById('confirmNo').textContent),foco:a?N(a.textContent):'',foco_id:a?a.id:'',
  izq:(()=>{const n=document.getElementById('confirmNo').getBoundingClientRect(),y=document.getElementById('confirmYes').getBoundingClientRect();
    return Math.abs(n.top-y.top)<2?n.left<y.left:n.top<y.top})()}}"""
FOCO = r"""()=>{const a=document.activeElement;return a?{id:a.id,sel:[a.selectionStart,a.selectionEnd],len:(a.value||'').length,v:a.value}:null}"""
NUEVA = "()=>(wiz&&wiz.debts||[]).filter(x=>x.name==='Préstamo Nuevo').map(x=>x.apr)"
FALTA_TASA = {'es': 'Falta la tasa', 'en': 'rate'}


async def llenar_wiz(pg, apr, minimo='300,000', tipo='loan', unk=False):
    await K.ev(pg, "()=>{closeSheet(true);wiz=null;wizOpen()}")
    await K.clic(pg, '.wiz [data-action=wiz-next]')
    await K.clic(pg, f'#wType [data-v={tipo}]', 200)
    await pg.fill('#wName', 'Préstamo Nuevo')
    if tipo == 'cuotas':
        await pg.fill('#wMin', minimo); await pg.fill('#wLeft', '6')
    else:
        await pg.fill('#wBal', '900,000')
        if unk:
            await pg.check('#wUnk'); await pg.click('#sheet.open [data-action=close]'); await pg.wait_for_timeout(800)
        else:
            await pg.fill('#wApr', apr)
        await pg.fill('#wMin', minimo)
        if await pg.locator('#wIns').count() and tipo == 'loan':
            await pg.fill('#wIns', '1,000')
    await K.poner(pg, '#wDue', '10')


async def c_t3_wiz(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, K.base())
    for x in ('treinta y seis', '-5', '1e30'):
        await llenar_wiz(pg, x)
        await K.clic(pg, '.wiz [data-action=wiz-next]')
        k = x.replace(' ', '_')
        st = await pg.evaluate("()=>wiz&&wiz.step"); n = await pg.evaluate(NUEVA); w = await C.linea(pg, 'wErr')
        C.ok(R, f'{k}_no_avanza_ni_se_agrega', st == 1 and n == [], {'paso': st, 'tasas_guardadas': n})
        C.ok(R, f'{k}_sale_rate_bad', C.tx('rate_bad') in w, w)
        C.ok(R, f'{k}_no_dice_falta_la_tasa', 'Falta la tasa' not in w, w)
    R['errores'] = errs; await ctx.close()
    return R


async def c_t3_hoja(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, K.base())
    s0 = await pg.evaluate("()=>JSON.stringify(S.debts)")
    for x in ('treinta y seis', '-5', '1e30'):
        await K.ev(pg, "()=>{closeSheet(true);shDebt('b')}", 550)
        await pg.fill('#dApr', x)
        await K.clic(pg, '#sheet [data-action=debt-save]', 600)
        k = x.replace(' ', '_')
        ab = await pg.evaluate("()=>document.getElementById('sheet').classList.contains('open')&&!!document.getElementById('dApr')")
        d = await C.linea(pg, 'dErr')
        C.ok(R, f'{k}_la_hoja_sigue_abierta', ab, ab)
        s1 = await pg.evaluate("()=>JSON.stringify(S.debts)")
        C.ok(R, f'{k}_S_debts_no_cambia', s1 == s0, {'apr_guardada': await pg.evaluate("()=>S.debts.find(d=>d.id==='b').apr")})
        C.ok(R, f'{k}_sale_rate_bad', C.tx('rate_bad') in d, d)
        C.ok(R, f'{k}_no_dice_falta_la_tasa', 'Falta la tasa' not in d, d)
    R['errores'] = errs; await ctx.close()
    return R


async def pregunta(pg):
    return await pg.evaluate(DIALOGO)


async def c_t9_wiz(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, K.base())
    q = C.tx('rate_big', rate='360')
    # «Cambiar», Escape y tocar fuera: no se agrega, el paso sigue en 1 con todo escrito y el foco en la tasa
    for como in ('cambiar', 'escape', 'afuera'):
        await llenar_wiz(pg, '360')
        await K.clic(pg, '.wiz [data-action=wiz-next]', 500)
        d = await pregunta(pg)
        C.ok(R, f'{como}_sale_la_pregunta_{q}', d and d['open'] and d['texto'] == q, d)
        if como == 'cambiar':
            C.ok(R, 'botones_Si_y_Cambiar', d and d['si'] == 'Sí' and d['no'] == 'Cambiar', d)
            C.ok(R, 'el_foco_empieza_en_Cambiar_confirmNo_a_la_izquierda', d and d['open'] and d['foco_id'] == 'confirmNo' and d['foco'] == 'Cambiar' and d['izq'], d)
        if d and d['open']:
            if como == 'cambiar':
                await pg.click('#confirmNo'); await C.esperar(pg, 400)
            elif como == 'escape':
                await pg.keyboard.press('Escape'); await C.esperar(pg, 400)
            else:
                await pg.mouse.click(195, 30); await C.esperar(pg, 400)
        d2 = await pregunta(pg)
        st = await pg.evaluate("()=>wiz&&wiz.step"); n = await pg.evaluate(NUEVA)
        campos = await pg.evaluate("()=>['wName','wBal','wApr','wMin'].map(i=>$(i)?$(i).value:null)")
        fo = await pg.evaluate(FOCO)
        C.ok(R, f'{como}_cierra_el_cuadro', d2 is None or not d2['open'], d2)
        C.ok(R, f'{como}_no_se_agrega_y_sigue_en_el_paso_1', st == 1 and n == [], {'paso': st, 'n': n})
        C.ok(R, f'{como}_todo_sigue_escrito', campos == ['Préstamo Nuevo', '900,000', '360', '300,000'], campos)
        C.ok(R, f'{como}_el_foco_en_la_tasa_seleccionada', fo and fo['id'] == 'wApr' and fo['sel'] == [0, fo['len']], fo)
    # «Sí»: se guarda con 360 y el paso avanza
    await llenar_wiz(pg, '360')
    await K.clic(pg, '.wiz [data-action=wiz-next]', 500)
    d = await pregunta(pg)
    if d and d['open']:
        await pg.click('#confirmYes'); await C.esperar(pg, 500)
    st = await pg.evaluate("()=>wiz&&wiz.step"); n = await pg.evaluate(NUEVA)
    C.ok(R, 'si_guarda_360_y_avanza', st == 2 and n == [360], {'paso': st, 'n': n})
    # editarla con la misma tasa: no pregunta; con 250: pregunta
    if st == 2:
        await K.clic(pg, '.wiz [data-action=wiz-back]')
        i = await pg.evaluate("()=>wiz.debts.findIndex(x=>x.name==='Préstamo Nuevo')")
        await K.clic(pg, f'.wiz [data-action=wiz-edit][data-i="{i}"]')
        await K.clic(pg, '.wiz [data-action=wiz-add]', 500)
        d = await pregunta(pg)
        C.ok(R, 'misma_tasa_no_vuelve_a_preguntar', d is None or not d['open'], d)
        if d and d['open']:
            await pg.keyboard.press('Escape'); await C.esperar(pg, 300)
        i = await pg.evaluate("()=>wiz.debts.findIndex(x=>x.name==='Préstamo Nuevo')")
        await K.clic(pg, f'.wiz [data-action=wiz-edit][data-i="{i}"]')
        await pg.fill('#wApr', '250')
        await K.clic(pg, '.wiz [data-action=wiz-add]', 500)
        d = await pregunta(pg)
        C.ok(R, 'cambiada_a_250_pregunta_otra_vez', d and d['open'] and d['texto'] == C.tx('rate_big', rate='250'), d)
        if d and d['open']:
            await pg.keyboard.press('Escape'); await C.esperar(pg, 300)
    else:
        C.ok(R, 'misma_tasa_no_vuelve_a_preguntar', False, 'no avanzó')
        C.ok(R, 'cambiada_a_250_pregunta_otra_vez', False, 'no avanzó')
    # 100.01 pregunta
    await llenar_wiz(pg, '100.01')
    await K.clic(pg, '.wiz [data-action=wiz-next]', 500)
    d = await pregunta(pg)
    C.ok(R, '100_01_pregunta', d and d['open'] and d['texto'] == C.tx('rate_big', rate='100.01'), d)
    R['errores'] = errs; await ctx.close()
    return R


async def c_t9_hoja(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, K.base())
    await K.ev(pg, "()=>shDebt('b')", 550)
    await pg.fill('#dApr', '150,5')
    # spec 6v8.19 c (K178): después de debt-save la pregunta no acepta «Sí», «No» ni el fondo antes de 700 ms; la persona contesta después
    await K.clic(pg, '#sheet [data-action=debt-save]', 800)
    d = await pregunta(pg)
    C.ok(R, 'hoja_150_5_pregunta_150.5', d and d['open'] and d['texto'] == C.tx('rate_big', rate='150.5'), d)
    C.ok(R, 'hoja_sin_guardar_mientras_pregunta', await pg.evaluate("()=>S.debts.find(x=>x.id==='b').apr") == 24)
    if d and d['open']:
        await pg.click('#confirmYes'); await C.esperar(pg, 600)
    C.ok(R, 'si_guarda_150_5', await pg.evaluate("()=>S.debts.find(x=>x.id==='b').apr") == 150.5)
    C.ok(R, 'si_cierra_la_hoja', not await pg.evaluate("()=>document.getElementById('sheet').classList.contains('open')"))
    R['errores'] = errs; await ctx.close()
    return R


async def c_t9_en(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, K.base(), lang='en', W=320)
    await llenar_wiz(pg, '360')
    await K.clic(pg, '.wiz [data-action=wiz-next]', 500)
    d = await pregunta(pg)
    C.ok(R, 'en_check_the_rate_360', d and d['open'] and d['texto'] == C.tx('rate_big', 'en', rate='360'), d)
    C.ok(R, 'en_botones_Yes_y_Change', d and d['si'] == 'Yes' and d['no'] == 'Change', d)
    C.ok(R, 'en_foco_en_Change_confirmNo_a_la_izquierda', d and d['open'] and d['foco_id'] == 'confirmNo' and d['foco'] == 'Change' and d['izq'], d)
    R['errores'] = errs; await ctx.close()
    return R


async def c_t10(b):
    R = {}
    for quien, carpeta in (('app', C.APPDIR), ('v115', C.v115())):
        ctx, pg, errs = await C.abrir(b, K.base(), carpeta=carpeta)
        err_min = await pg.evaluate("()=>I18N.es.wz_err_min") if quien == 'v115' else None
        if err_min:
            R['info_wz_err_min_de_la_v7115'] = err_min
        await llenar_wiz(pg, '360', minimo='')
        await K.clic(pg, '.wiz [data-action=wiz-next]', 500)
        d = await pregunta(pg); w = await C.linea(pg, 'wErr')
        C.ok(R, f'control_{quien}_sin_pregunta', d is None or not d['open'], d)
        C.ok(R, f'control_{quien}_sale_el_error_del_minimo', bool(w) and (R.get('info_wz_err_min_de_la_v7115') is None or w == R['info_wz_err_min_de_la_v7115']), w)
        R['errores_' + quien] = errs; await ctx.close()
    return R


async def c_t20(b):
    R = {}
    ctx, pg, errs = await C.abrir(b, K.base())
    for nombre, kw in (('100_exacto', dict(apr='100')), ('no_la_se', dict(apr='', unk=True)), ('cuotas', dict(apr='', tipo='cuotas', minimo='20,000'))):
        await llenar_wiz(pg, **kw)
        await K.clic(pg, '.wiz [data-action=wiz-next]', 500)
        d = await pregunta(pg)
        st = await pg.evaluate("()=>wiz&&wiz.step")
        C.ok(R, f'control_{nombre}_no_pregunta', d is None or not d['open'], d)
        C.ok(R, f'control_{nombre}_avanza', st == 2, st)
        if d and d['open']:
            await pg.keyboard.press('Escape'); await C.esperar(pg, 300)
    R['errores'] = errs; await ctx.close()
    e = K.base(); e['debts'][1]['apr'] = 360
    ctx, pg, errs = await C.abrir(b, e)
    await K.ev(pg, "()=>shDebt('b')", 550)
    await pg.fill('#dName', 'Préstamo de la casa')
    await K.clic(pg, '#sheet [data-action=debt-save]', 600)
    d = await pregunta(pg)
    C.ok(R, 'control_360_viejo_cambiar_el_nombre_no_pregunta', d is None or not d['open'], d)
    C.ok(R, 'control_360_viejo_se_guarda_el_nombre', await pg.evaluate("()=>{const x=S.debts.find(x=>x.id==='b');return x.name+'|'+x.apr}") == 'Préstamo de la casa|360')
    R['errores_viejo'] = errs; await ctx.close()
    return R


CASOS = [('t3_wApr', c_t3_wiz), ('t3_dApr', c_t3_hoja), ('t9_wiz', c_t9_wiz), ('t9_hoja', c_t9_hoja), ('t9_en', c_t9_en), ('t10_orden', c_t10), ('t20_bordes', c_t20)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/bu_tasa.py (spec 6bu.2 d y 6bu.5; 6bu.15 puntos 3, 9, 10 y 20)')
