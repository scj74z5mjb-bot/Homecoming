# qtest.py · spec 6l P y Q (Wilmer, 3 oct) (usa assert).
#   q01–q03  22: «Lo que falta anotar» pasa a llamarse «Faltan de anotar»; el nombre viejo guardado en teléfonos se sigue reconociendo
#   q04–q05  22: al terminar Armá tu plan, «Faltan de anotar» se queda si todavía falta plata (opción b de 6l O/P); se va si lo anotado alcanza
#   q06–q10  23: error de dedo (6l Q): si la de la bienvenida ya se fue y corregís el saldo de una deuda tuya de forma que vuelve a faltar plata,
#            «Faltan de anotar» vuelve con lo que falta y su pago proporcional, con el aviso aprobado; con el interruptor SW_DEDO en false, no
#   q11–q16  16a: Ajustes, una fila por dato; cada fila abre una hoja chica con un solo campo y «Guardar» que vuelve a Ajustes
#   q17–q21  12.1: en Armá tu plan, cuando lo de más no alcanza para que la deuda baje: frase y botón «Usar {need}» (pasos 2, 4 y 5)
# Cada caso se escribió antes del cambio y falla con a74c4c9 (la versión anterior); ver el informe del commit.
#
# Uso:   CHROME=/ruta/chrome python qtest.py [carpeta-de-la-app]      (o APP=carpeta; sin nada: ../app)
#        SOLO=q06 python qtest.py     un solo caso (varios: SOLO=q06,q07; o un prefijo: SOLO=q1)
# Convención: claves «ok_*» deben ser verdaderas; «info_*» solo se imprimen; «errores» deben estar vacíos.
# Los ayudantes (bienvenida, agregar_deuda, total_ui, inyectar, restaurar, sincronizar…) son los de iniciotest.py: se leen de ese archivo.
# Para PREPARAR se usan a veces funciones internas (S.tips, save(true), shSettings();shSync() como iniciotest k3); para LEER, la pantalla y S/localStorage.
import os, sys, json, re, asyncio, shutil, tempfile, atexit
_AQUI = os.path.dirname(os.path.abspath(__file__))
exec(compile(open(os.path.join(_AQUI, 'iniciotest.py'), encoding='utf-8').read().split('\nCASOS = {')[0], os.path.join(_AQUI, 'iniciotest.py'), 'exec'))

SOLO_Q = os.environ.get('SOLO')
FALTA = 'Faltan de anotar'
VIEJO = 'Lo que falta anotar'
FALTA_EN = 'Still to write down'


def app_sin_dedo():
    """Copia de la app con el interruptor del 23 apagado (const SW_DEDO=false). Si la app no tiene el interruptor, devuelve None."""
    src = os.path.abspath(FUENTE if not FUENTE.endswith('.html') else os.path.dirname(FUENTE))
    html = open(os.path.join(src, 'index.html'), encoding='utf-8').read()
    if 'const SW_DEDO=true' not in html:
        return None
    d = tempfile.mkdtemp(prefix='qtest-dedo-'); atexit.register(shutil.rmtree, d, True)
    for x in os.listdir(src):
        p = os.path.join(src, x)
        if os.path.isfile(p) and x != 'index.html':
            shutil.copy(p, d)
        elif os.path.isdir(p):
            os.symlink(p, os.path.join(d, x))
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(html.replace('const SW_DEDO=true', 'const SW_DEDO=false', 1))
    s = servir(d)
    return f'http://127.0.0.1:{s.server_address[1]}/index.html'


async def deudas_S(pg):
    e = await estado(pg)
    return sorted([[d['name'], d['balance'], d['min']] for d in e['S']['debts']])


async def corregir_saldo(pg, did, saldo):
    """Toca la fila de la deuda en Deudas, «Cambiar», escribe el saldo y «Guardar» (clics de verdad). Devuelve el aviso que salió."""
    await hoja_deuda(pg, did); await pg.fill('#dBal', saldo); await pg.click('[data-action=debt-save]'); await esperar(pg, 250)
    aviso = await pg.evaluate("(()=>{const e=document.getElementById('toast');return e&&e.classList.contains('on')?e.textContent:''})()")
    await esperar(pg, 500); await cerrar_hoja(pg)
    return aviso


async def restaurar_si(pg, ruta):
    """Como restaurar(), pero si el archivo no se acepta (no sale la pregunta) no toca «Sí»."""
    await pg.click('header [data-action=settings]'); await esperar(pg, 450)
    await pg.click('[data-action=more]'); await esperar(pg, 450)
    async with pg.expect_file_chooser() as fc:
        await pg.click('[data-action=restore]')
    ch = await fc.value
    await ch.set_files(ruta); await esperar(pg, 600)
    if await pg.evaluate("askOpen()") and await pg.locator('#confirmYes').is_visible():
        txt = await pg.inner_text('#confirm')
        await pg.click('#confirmYes'); await esperar(pg, 900)
    else:
        txt = ''
    await cerrar_hoja(pg)
    return txt


# ---------- 22: el nombre ----------
async def q01(nueva):
    """(22) bienvenida 100 000 con pago 20 000; anotar Tarjeta 50 000 deja «Faltan de anotar» 50 000 (no «Lo que falta anotar»); en inglés sigue «Still to write down»."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '100000', '20000', '900000')
    await agregar_deuda(pg, 'Tarjeta A', '50000', '10000')
    R['ui'] = await nombres_ui(pg)
    R['ok_nombre_nuevo'] = R['ui'] == sorted([FALTA, 'Tarjeta A'])
    R['ok_sin_nombre_viejo'] = VIEJO not in await pg.evaluate("document.body.innerText")
    R['ok_total_100000'] = await total_ui(pg) == 100000
    R['ok_diccionario'] = await pg.evaluate("I18N.es.ob_rest_name") == FALTA and await pg.evaluate("I18N.en.ob_rest_name") == FALTA_EN
    R['errores'] = errs; await ctx.close(); return R


async def q02(nueva):
    """(22) datos guardados por la versión anterior: «Lo que falta anotar» (onb:true, o0 100 000) con 50 000 y una tarjeta de 50 000 anotada.
       Al anotar otra de 20 000, la de la bienvenida baja a 30 000 y pasa a llamarse «Faltan de anotar»; el total sigue en 100 000."""
    ctx, pg, errs = await nueva(); R = {}
    w = WELCOME(name=VIEJO, balance=50000, min=10000, o0=100000, m0=20000)
    await inyectar(pg, estado_viejo([w, PROPIA(b0=50000)], budget=30000))
    R['abrir'] = await nombres_ui(pg)
    R['ok_al_abrir_sigue_50000'] = [x for x in await deudas_S(pg) if x[0] in (VIEJO, FALTA)] == [[VIEJO, 50000, 10000]] or [x for x in await deudas_S(pg) if x[0] in (VIEJO, FALTA)] == [[FALTA, 50000, 10000]]
    await agregar_deuda(pg, 'Préstamo', '20000', '5000', '20', '10', 'loan')
    R['tras'] = await deudas_S(pg)
    R['ok_baja_a_30000_y_nombre_nuevo'] = [x for x in R['tras'] if x[0] in (VIEJO, FALTA)] == [[FALTA, 30000, 6000]]
    R['ok_total_100000'] = await total_ui(pg) == 100000
    R['errores'] = errs; await ctx.close(); return R


async def q03(nueva):
    """(22) datos viejos SIN marca (antes de onb): una deuda llamada «Lo que falta anotar» de 100 000 con el plan sin terminar y una tarjeta propia de 50 000.
       Se reconoce como la de la bienvenida: al abrir queda «Faltan de anotar» 50 000 y el total es 100 000, no 150 000."""
    ctx, pg, errs = await nueva(); R = {}
    w = WELCOME(name=VIEJO); w.pop('onb')
    await inyectar(pg, estado_viejo([w, PROPIA()], budget=60000))
    R['ui'] = await nombres_ui(pg); R['total'] = await total_ui(pg)
    R['ok_reconocida'] = R['ui'] == sorted([FALTA, 'Tarjeta BAC']) and R['total'] == 100000
    R['errores'] = errs; await ctx.close(); return R


# ---------- 22: Armá tu plan ----------
async def wiz_con(pg, deudas, mas=None):
    """Armá tu plan desde Deudas con clics: paso 0 → 1, anota cada deuda («+ Agregar», la última con «Siguiente»), lo de más (opcional) y hasta el final."""
    await ir(pg, 'debts'); await pg.click('#view [data-action=wiz-open]'); await esperar(pg, 500)
    await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 450)
    for i, (n, bal, mn) in enumerate(deudas):
        await pg.click('#wType [data-v=card]')
        await pg.fill('#wName', n); await pg.fill('#wBal', bal); await pg.fill('#wApr', '30'); await pg.fill('#wMin', mn); await pg.fill('#wDue', '10')
        await pg.click('.wiz [data-action=wiz-add]' if i < len(deudas) - 1 else '.wiz [data-action=wiz-next]'); await esperar(pg, 450)
    if mas is not None:
        await pg.fill('#wBudget', mas)
    return await terminar_wiz(pg)


async def q04(nueva):
    """(22, opción b) bienvenida 100 000 con pago 20 000; en Armá tu plan anotás solo Tarjeta 30 000 y terminás: «Faltan de anotar» se queda con 70 000
       (pago 14 000), el total es 100 000 y lo que pagás al mes alcanza para los mínimos de las dos."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '100000', '20000', '900000')
    R['ok_termino'] = await wiz_con(pg, [('Tarjeta', '30000', '5000')], '10000')
    R['S'] = await deudas_S(pg); R['total'] = await total_ui(pg)
    R['ok_se_queda_70000'] = R['S'] == sorted([[FALTA, 70000, 14000], ['Tarjeta', 30000, 5000]])
    R['ok_total_100000'] = R['total'] == 100000
    e = await estado(pg)
    R['budget'] = e['S']['budget']
    R['ok_budget_cubre_minimos'] = e['S']['budget'] >= 19000
    R['ok_plan_terminado'] = e['S']['planDone'] is True
    await pg.reload(); await esperar(pg, 700)
    R['ok_recarga_igual'] = await deudas_S(pg) == R['S']
    R['errores'] = errs; await ctx.close(); return R


async def q05(nueva):
    """(22) control: si lo anotado en Armá tu plan alcanza (60 000 + 50 000 ≥ 100 000), al terminar «Faltan de anotar» se va; total 110 000."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '100000', '20000', '900000')
    R['ok_termino'] = await wiz_con(pg, [('Tarjeta', '60000', '5000'), ('Préstamo', '50000', '5000')])
    R['S'] = await deudas_S(pg)
    R['ok_se_va'] = [x[0] for x in R['S']] == ['Préstamo', 'Tarjeta'] and await total_ui(pg) == 110000
    R['errores'] = errs; await ctx.close(); return R


# ---------- 23: error de dedo ----------
async def q06(nueva):
    """(23) el caso de la tarea: bienvenida 100 000, pago 20 000, salario 900 000; agregar Tarjeta 300 000 → solo Tarjeta, total 300 000;
       corregir Tarjeta a 30 000 → «Faltan de anotar» 70 000 (pago 14 000) + Tarjeta 30 000, total 100 000, con el aviso aprobado. Recargar no lo cambia."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '100000', '20000', '900000')
    await agregar_deuda(pg, 'Tarjeta', '300000', '15000')
    R['tras_agregar'] = await nombres_ui(pg); R['total_300'] = await total_ui(pg)
    R['ok_solo_tarjeta_300000'] = R['tras_agregar'] == ['Tarjeta'] and R['total_300'] == 300000
    tid = await pg.evaluate("S.debts.find(d=>d.name==='Tarjeta').id")
    R['aviso'] = await corregir_saldo(pg, tid, '30000')
    R['S'] = await deudas_S(pg); R['ui'] = await nombres_ui(pg); R['total'] = await total_ui(pg)
    R['ok_vuelve_70000_pago_14000'] = R['S'] == sorted([[FALTA, 70000, 14000], ['Tarjeta', 30000, 15000]])
    R['ok_ui_y_total_100000'] = R['ui'] == sorted([FALTA, 'Tarjeta']) and R['total'] == 100000
    R['ok_aviso'] = R['aviso'] == 'Volvió «Faltan de anotar»: ₡70,000.'
    await pg.reload(); await esperar(pg, 700)
    R['ok_recarga_igual'] = await deudas_S(pg) == R['S']
    # ya vuelta, se comporta como siempre: corregir Tarjeta a 100 000 la hace irse otra vez (sin aviso)
    R['aviso2'] = await corregir_saldo(pg, tid, '100000')
    R['ok_se_va_otra_vez'] = [x[0] for x in await deudas_S(pg)] == ['Tarjeta'] and R['aviso2'] == ''
    # y vuelve otra vez si se corrige de nuevo
    await corregir_saldo(pg, tid, '40000')
    R['ok_vuelve_otra_vez_60000'] = [x for x in await deudas_S(pg) if x[0] == FALTA] == [[FALTA, 60000, 12000]]
    R['errores'] = errs; await ctx.close(); return R


async def q07(nueva):
    """(23) con el interruptor apagado (const SW_DEDO=false en una copia de la app) queda el comportamiento de antes: solo Tarjeta 30 000, sin aviso."""
    R = {}
    url = app_sin_dedo()
    R['ok_hay_interruptor'] = url is not None
    if not url:
        return R
    ctx, pg, errs = await nueva()
    await pg.goto(url); await esperar(pg, 600)
    await bienvenida(pg, '100000', '20000', '900000')
    await agregar_deuda(pg, 'Tarjeta', '300000', '15000')
    tid = await pg.evaluate("S.debts.find(d=>d.name==='Tarjeta').id")
    R['aviso'] = await corregir_saldo(pg, tid, '30000')
    R['S'] = await deudas_S(pg)
    R['ok_solo_tarjeta_30000'] = R['S'] == [['Tarjeta', 30000, 15000]] and await total_ui(pg) == 30000 and R['aviso'] == ''
    R['ok_no_guarda_nada_nuevo'] = 'onbGone' not in (await estado(pg))['S']
    R['errores'] = errs; await ctx.close(); return R


async def q08(nueva):
    """(23) con lo que ya le pagaste a la de la bienvenida (10 000) antes de que se fuera: vuelve con 100 000 − 10 000 − 30 000 = 60 000
       y su pago en proporción (20 000 × 60 000 ÷ 90 000 = 13 333). Agregar una deuda nueva NO la hace volver; quitar una tuya tampoco."""
    ctx, pg, errs = await nueva(); R = {}
    w = WELCOME(balance=90000, min=20000)
    await inyectar(pg, estado_viejo([w], [dict(pago_a_bienvenida(), total=10000)], budget=20000))
    await agregar_deuda(pg, 'Tarjeta', '300000', '15000')
    R['ok_se_fue'] = [x[0] for x in await deudas_S(pg)] == ['Tarjeta']
    await agregar_deuda(pg, 'Préstamo', '5000', '1000', '20', '10', 'loan')
    R['ok_agregar_no_la_trae'] = [x[0] for x in await deudas_S(pg)] == ['Préstamo', 'Tarjeta']
    pid = await pg.evaluate("S.debts.find(d=>d.name==='Préstamo').id")
    await ir(pg, 'debts'); await pg.click(f'#view [data-action=dhist][data-id="{pid}"]'); await esperar(pg, 500)
    await pg.click('#sheet [data-action=edit]'); await esperar(pg, 500)
    await pg.click('[data-action=debt-remove]'); await esperar(pg, 400); await pg.click('#confirmYes'); await esperar(pg, 600); await cerrar_hoja(pg)
    R['ok_quitar_no_la_trae'] = [x[0] for x in await deudas_S(pg)] == ['Tarjeta']
    tid = await pg.evaluate("S.debts.find(d=>d.name==='Tarjeta').id")
    R['aviso'] = await corregir_saldo(pg, tid, '30000')
    R['S'] = await deudas_S(pg)
    R['ok_vuelve_60000_pago_13333'] = R['S'] == sorted([[FALTA, 60000, 13333], ['Tarjeta', 30000, 15000]])
    R['ok_historial_con_el_pago'] = [h[1] for h in await historial_ui(pg)] == [10000]
    R['errores'] = errs; await ctx.close(); return R


async def q09(nueva):
    """(23) «Borrar todo» no deja nada guardado de la que se fue; restaurar un archivo trae lo guardado (y el error de dedo sigue andando);
       un archivo con lo guardado roto (texto en vez de número) no se restaura."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '100000', '20000', '900000')
    await agregar_deuda(pg, 'Tarjeta', '300000', '15000')
    e = await estado(pg)
    R['ok_guardado_al_irse'] = isinstance(e['S'].get('onbGone'), dict) and e['S']['onbGone'].get('o0') == 100000 and e['S']['onbGone'].get('m0') == 20000
    R['ok_viaja_en_el_respaldo'] = await pg.evaluate("'onbGone' in shared()")
    respaldo = json.loads(json.dumps(e['S']))
    bueno = os.path.join(TMP, 'q09-bueno.json'); json.dump(respaldo, open(bueno, 'w'))
    malo_d = json.loads(json.dumps(respaldo)); malo_d['onbGone']['o0'] = 'mucho'
    malo = os.path.join(TMP, 'q09-malo.json'); json.dump(malo_d, open(malo, 'w'))
    # borrar todo
    await pg.click('header [data-action=settings]'); await esperar(pg, 450)
    await pg.click('[data-action=more]'); await esperar(pg, 450)
    await pg.click('[data-action=reset]'); await esperar(pg, 400); await pg.click('#confirmYes'); await esperar(pg, 800)
    e2 = await estado(pg)
    R['ok_borrar_todo_lo_quita'] = 'onbGone' not in e2['S'] and 'onbGone' not in (e2['LS'] or {})
    # otra vez a la app con un plan cualquiera y restaurar el archivo malo: no entra
    await bienvenida(pg, '50000', '10000', '900000')
    await restaurar_si(pg, malo)
    R['ok_malo_no_entra'] = 'onbGone' not in (await estado(pg))['S'] and [x[0] for x in await deudas_S(pg)] == ['Todas mis deudas']
    await restaurar(pg, bueno)
    R['ok_bueno_entra'] = (await estado(pg))['S'].get('onbGone', {}).get('o0') == 100000
    tid = await pg.evaluate("S.debts.find(d=>d.name==='Tarjeta').id")
    await corregir_saldo(pg, tid, '30000')
    R['ok_dedo_tras_restaurar'] = [x for x in await deudas_S(pg) if x[0] == FALTA] == [[FALTA, 70000, 14000]]
    R['errores'] = errs; await ctx.close(); return R


async def q10(nueva):
    """(23) dos teléfonos: A hace la bienvenida (100 000) y anota Tarjeta 300 000 (se va la de la bienvenida); B baja eso y corrige Tarjeta a 30 000:
       en B vuelve «Faltan de anotar» 70 000; al juntar, A también la tiene y los dos dan 100 000."""
    import subprocess as sp
    R = {}
    local = os.path.join(AQUI, '..', 'servidor', 'local.mjs')
    puerto = puerto_libre(); api = f'http://127.0.0.1:{puerto}'
    srv = sp.Popen(['node', local, str(puerto)], stdout=sp.PIPE, text=True)
    ctxs = []
    try:
        linea = await asyncio.get_event_loop().run_in_executor(None, srv.stdout.readline)
        R['ok_servidor_listo'] = 'listo' in linea
        init = f"window.HC_API='{api}'"
        ctxA, A, errA = await nueva(init=init); ctxs.append(ctxA)
        await bienvenida(A, '100000', '20000', '900000')
        await A.evaluate("closeSheet(true);shSettings();shSync()"); await esperar(A, 400)
        await A.click('[data-action=sync-on]'); await esperar(A, 400)
        clave = await A.inner_text('#syncKey')
        await A.click('[data-action=sync-saved]'); await esperar(A, 400)
        await A.fill('#syConf', clave[-4:]); await A.click('[data-action=sync-confirm]'); await esperar(A, 1500)
        await A.evaluate("closeSheet(true);shSettings();shSync()"); await esperar(A, 400)
        await A.click('[data-action=sync-pair]'); await esperar(A, 2500)
        codigo = await A.inner_text('#syncCode')
        await A.evaluate("closeSheet(true)")
        ctxB, B, errB = await nueva(init=init); ctxs.append(ctxB)
        await B.click('.linkbtn'); await esperar(B, 400)
        await B.fill('#syIn', codigo); await B.click('[data-action=sync-join-go]'); await esperar(B, 3500)
        await B.evaluate("S.tips={debts:true,money:true,progress:true};S.toured=true;save(true);closeSheet(true);render()"); await esperar(B, 500)
        for pg_ in (A, B):
            await pg_.evaluate("syncSoon=function(){}")
        await agregar_deuda(A, 'Tarjeta', '300000', '15000')
        await sincronizar(A); await sincronizar(B)
        R['B_antes'] = await deudas_S(B)
        R['ok_B_solo_tarjeta'] = [x[0] for x in R['B_antes']] == ['Tarjeta']
        tid = await B.evaluate("S.debts.find(d=>d.name==='Tarjeta').id")
        await corregir_saldo(B, tid, '30000')
        R['B_despues'] = await deudas_S(B)
        R['ok_B_vuelve'] = R['B_despues'] == sorted([[FALTA, 70000, 14000], ['Tarjeta', 30000, 15000]])
        await sincronizar(B); await sincronizar(A); await sincronizar(B)
        R['A_final'] = await deudas_S(A)
        R['ok_A_recibe'] = R['A_final'] == R['B_despues'] and await total_ui(A) == 100000 and await total_ui(B) == 100000
        R['ok_mismo_plan'] = await A.evaluate("JSON.stringify(shared())") == await B.evaluate("JSON.stringify(shared())")
        R['errores'] = [e for e in errA + errB if not ('Failed to load resource' in e and (api in e or 'ERR_INTERNET_DISCONNECTED' in e))]
    finally:
        for c in ctxs:
            try: await c.close()
            except Exception: pass
        srv.terminate()
    return R


CASOS_Q = {'q01': q01, 'q02': q02, 'q03': q03, 'q04': q04, 'q05': q05, 'q06': q06, 'q07': q07, 'q08': q08, 'q09': q09, 'q10': q10}

# (los casos de Ajustes y de 12.1 se agregan abajo)


async def principal():
    resumen = {}; fallos = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)

        async def nueva(W=390, reloj=None, init=None, **kw):
            ctx = await b.new_context(viewport={'width': W, 'height': 844}, locale='es-CR', service_workers='block', **kw)
            ctx.set_default_timeout(10000)
            if init: await ctx.add_init_script(init)
            pg = await ctx.new_page(); errs = []; vigilar(pg, errs)
            if reloj: await pg.clock.install(time=reloj)
            await pg.goto(APP); await esperar(pg, 600)
            return ctx, pg, errs
        for nombre, fn in CASOS_Q.items():
            if SOLO_Q and not any(nombre.startswith(s) for s in SOLO_Q.split(',')):
                continue
            try:
                R = await fn(nueva)
            except Exception as ex:
                import traceback; R = {'excepcion': (type(ex).__name__ + ': ' + str(ex).splitlines()[0])[:300], 'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'qtest.py' in l][-2:]}
            malos = [k for k, v in R.items() if k.startswith('ok_') and not v]
            if 'excepcion' in R: malos.append('excepcion')
            errs_ = [x for k, v in R.items() if k.startswith('errores') for x in v]
            if errs_: malos.append('errores de consola')
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos)
            print(json.dumps({'caso': nombre, **R}, ensure_ascii=False)); sys.stdout.flush()
            resumen[nombre] = R['_resultado']
            if malos: fallos.append((nombre, malos))
        await b.close()
    print('\nRESUMEN (' + FUENTE + ')')
    for k, v in resumen.items():
        print(f'  {k:6s} {v}')
    assert not fallos, 'fallan: ' + json.dumps(fallos, ensure_ascii=False)
    print('TODO PASA')


if __name__ == '__main__':
    asyncio.run(principal())
