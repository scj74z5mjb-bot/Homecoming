# qtest.py · spec 6l P y Q (Wilmer, 3 oct) (usa assert).
#   q01–q03  22: «Lo que falta anotar» pasa a llamarse «Faltan de anotar»; el nombre viejo guardado en teléfonos se sigue reconociendo
#   q04–q05  22: al terminar Armá tu plan, «Faltan de anotar» se queda si todavía falta plata (opción b de 6l O/P); se va si lo anotado alcanza
#   q06–q10  23: error de dedo (6l Q): si la de la bienvenida ya se fue y corregís el saldo de una deuda tuya de forma que vuelve a faltar plata,
#            «Faltan de anotar» vuelve con lo que falta y su pago proporcional, con el aviso aprobado; con el interruptor SW_DEDO en false, no
#   q11–q16  16a: Ajustes, una fila por dato; cada fila abre una hoja chica con un solo campo y «Guardar» que vuelve a Ajustes
#   q17–q21  12.1: en Armá tu plan, cuando lo de más no alcanza para que la deuda baje: frase y botón «Usar {need}» (pasos 2, 4 y 5)
#   q22–q46  arreglos de la revisión de v7.55 (spec 6l Q, «Arreglos de la revisión de v7.55»; hallazgos en revq/resultado.json), cada uno con el guion del
#            revisor que lo encontró: Armá tu plan cuenta «Faltan de anotar» (q22–q27), lo pagado no vuelve como deuda (q28–q36), un teléfono con la versión
#            anterior (q37–q39; q38 y q39 sacan a74c4c9 de git), paso 2 cuando 0 no alcanza, lector de pantalla y paso 5 nunca vacío (q40–q42), Ajustes y paso 2
#            a la vista (q43–q46)
#   q47–q52  cierre de la revisión de v7.55 (tres verificaciones de los arreglos: revq/trabajo-rep, trabajo-caza, trabajo-rev2): Deshacer el pago que dejó
#            «Faltan de anotar» en cero (q47), deudas guardadas sin b0 por una versión anterior (q48), el nombre de la que se fue al recargar (q49), céntimos de
#            lo de más en dólares (q50); y dos que solo cubren código que ninguna prueba distinguía: subir un saldo no la trae (q51) y lo que llega de otro
#            teléfono con Armá tu plan abierto (q52)
# Con a74c4c9 (la versión anterior) fallan q01–q21 menos q05, que es un control (pasa con las dos). Varios fallan por excepción (no existe el selector, la
# clave o SW_DEDO), no por el valor que buscan. Solo q01–q10 entraron en un commit anterior al cambio (cdb642c); q11–q21 entraron con el código.
# q22–q46 fallan todos con 475c08b (v7.55 antes de los arreglos): cada uno entró en un commit propio antes de su arreglo (q27–q36 en b396e79, junto con
# el arreglo 1).
# q47–q50 fallan con 980269d (los arreglos de la revisión antes del cierre), cada uno en su commit antes de su arreglo. q51 y q52 pasan con 980269d: fallan
# con un mutante (q51: el error de dedo con cualquier corrección; q52: sin la subida de lo del mes en renderWiz, que deja «Con ₡0 al mes… Usar ₡0»).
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
    await hoja_deuda(pg, did); await pg.fill('#dBal', saldo)
    await pg.evaluate("()=>{const e=document.getElementById('toast');if(e)e.classList.remove('on')}")   # spec 6l T8 E14: un «Logro nuevo» que esperó a que se cerrara la hoja del pago puede seguir a la vista; se quita para leer solo el aviso de este guardado
    await pg.click('[data-action=debt-save]'); await esperar(pg, 250)
    aviso = await pg.evaluate("(()=>{const e=document.getElementById('toast');return e&&e.classList.contains('on')?e.textContent:''})()")
    await esperar(pg, 500); await cerrar_hoja(pg)
    return aviso


async def restaurar_si(pg, ruta):
    """Como restaurar(), pero si el archivo no se acepta (no sale la pregunta) no toca «Sí»."""
    await pg.click('header [data-action=settings]'); await esperar(pg, 450)
    await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=datos] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla datos (fila 45, 6v8.40)');b.click()})()"); await esperar(pg, 450)
    async with pg.expect_file_chooser() as fc:
        await pg.click('#sheet.open [data-action=restore]')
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
        await pg.fill('#wName', n); await pg.fill('#wBal', bal); await pg.fill('#wApr', '30'); await pg.fill('#wMin', mn); await dia_wdue(pg, '10')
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
    await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=datos] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla datos (fila 45, 6v8.40)');b.click()})()"); await esperar(pg, 450)
    await pg.click('#sheet.open [data-action=reset]'); await esperar(pg, 400); await pg.click('#confirmYes'); await esperar(pg, 800)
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
        init = f"window.HC_RESPALDO=true;window.HC_API='{api}'"   # v7.62 · U1: respaldo encendido
        ctxA, A, errA = await nueva(init=init); ctxs.append(ctxA)
        await bienvenida(A, '100000', '20000', '900000')
        codigo = await respaldo_y_codigo(A)
        ctxB, B, errB = await nueva(init=init); ctxs.append(ctxB)
        await unirse(B, codigo)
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


# ---------- 16a: Ajustes, una fila por dato ----------
def est_ajustes(**k):
    e = estado_viejo([PROPIA()], budget=60000, planDone=True)
    e.update({'name': '', 'salary': 1450000, 'hours': 173, 'essentials': 800000, 'payday': 24, 'theme': 'light'})
    e['fund'] = {'balance': 0, 'monthly': 60000}
    e.update(k); return e


async def abrir_ajustes(pg):
    await pg.click('header [data-action=settings]'); await esperar(pg, 500)


VISTA45 = "(()=>{if(document.documentElement.dataset.reac!=='numeros-a-la-vista')throw new Error('Ajustes sin «Tus números a la vista» (fila 45, 6v8.40)')})()"
PANT45 = "(g=>{const b=document.querySelector('#view .aj-grupo[data-g='+g+'] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla '+g+' (fila 45, 6v8.40)');b.click()})"
PANTALLAS45 = ('app', 'datos', 'ayuda')   # «Preferencias», «Tus datos», «Ayuda», en el orden de Ajustes
FILAS45 = r"""(raiz=>[...document.querySelectorAll(raiz)].filter(b=>b.getClientRects().length).map(b=>b.innerText.replace(/\s+/g,' ').replace('›','').trim()))"""


async def abrir_grupos(pg):
    """Fila 45 (spec 6v8.40, «Tus números a la vista»): los seis datos están siempre arriba y «Preferencias», «Tus datos» y «Ayuda» abren cada una
       su pantalla. Ya no hay grupos que se abran en su lugar (fila 24). Sin la capa, falla."""
    await pg.evaluate(VISTA45)


async def pantalla(pg, g):
    """Toca la fila del grupo en Ajustes, como una persona, y espera su pantalla."""
    await pg.evaluate(PANT45 + "('%s')" % g); await pg.wait_for_selector('#sheet.open .reac-pant[data-g=%s]' % g); await esperar(pg, 300)


async def atras_a_ajustes(pg):
    await pg.click('#sheet.open .set-back [data-action=sheet-back]'); await esperar(pg, 500)


async def a_ajustes(pg):
    """Desde una hoja abierta en Ajustes, de vuelta a Ajustes: una hoja chica vuelve a su pantalla tocando el fondo; la pantalla, con «Atrás»."""
    for _ in range(3):
        if not await pg.evaluate("sheetOpen()"): return
        if await pg.locator('#sheet.open .reac-pant').count(): await atras_a_ajustes(pg)
        else: await pg.click('#shade', position={'x': 195, 'y': 8}); await esperar(pg, 500)
    raise AssertionError('no se pudo volver a Ajustes')


async def filas(pg):
    """Las filas de Ajustes como las ve una persona: las seis de arriba y, después, las de cada pantalla (se abre y se vuelve con «Atrás»)."""
    await abrir_grupos(pg)
    await a_ajustes(pg)
    o = await pg.evaluate(FILAS45 + "('#view .set-scr .door')")   # spec 6l T4d: Ajustes es una pantalla (#view)
    for g in PANTALLAS45:
        await pantalla(pg, g)
        o += await pg.evaluate(FILAS45 + "('#sheet.open .reac-pant .door')")
        await atras_a_ajustes(pg)
    return o


async def flechas45(pg):
    """Cada fila visible lleva «›» (menos «Borrar todo»): las de arriba y las de cada pantalla (fila 45)."""
    J = "(raiz=>[...document.querySelectorAll(raiz)].filter(b=>b.getClientRects().length).every(b=>b.querySelector('.chev')))"
    ok = await pg.evaluate(J + "('#view .set-scr .door:not(.aj-borrar)')")
    for g in PANTALLAS45:
        await pantalla(pg, g); ok = ok and await pg.evaluate(J + "('#sheet.open .reac-pant .door:not(.aj-borrar)')"); await atras_a_ajustes(pg)
    return ok


async def titulo(pg):
    return await pg.evaluate("(sheetOpen()?(document.querySelector('#sheetBody h3')||{}).textContent:(document.querySelector('#view .set-scr h1')||{}).textContent)||''")   # spec 6l T4d: el título de Ajustes va en la pantalla; el de cada dato, en su hoja


def de(lista, rotulo):
    """v8 (fila 24): el orden de las filas cambió con los grupos; se busca la fila por su rótulo."""
    return next((f for f in lista if f.startswith(rotulo)), None)


async def fila(pg, texto):
    """Toca la fila que dice «texto»: arriba si está ahí; si no, en la pantalla abierta o en la primera pantalla que la tenga (fila 45, 6v8.40)."""
    await abrir_grupos(pg)
    if await pg.evaluate("sheetOpen()"):
        if await pg.locator(f'#sheet.open .reac-pant .door:has-text("{texto}")').count():
            await pg.click(f'#sheet.open .reac-pant .door:has-text("{texto}")'); await esperar(pg, 500); return
        await a_ajustes(pg)
    if await pg.locator(f'#view .set-scr .door:visible:has-text("{texto}")').count():
        await pg.click(f'#view .set-scr .door:visible:has-text("{texto}")'); await esperar(pg, 500); return   # spec 6l T4d
    for g in PANTALLAS45:
        await pantalla(pg, g)
        if await pg.locator(f'#sheet.open .reac-pant .door:has-text("{texto}")').count():
            await pg.click(f'#sheet.open .reac-pant .door:has-text("{texto}")'); await esperar(pg, 500); return
        await atras_a_ajustes(pg)
    raise AssertionError('no hay fila «%s» en Ajustes ni en sus pantallas' % texto)


async def q11(nueva):
    """(16a) la hoja de Ajustes: una fila por dato con el valor a la derecha y «›», en este orden; nombre vacío «—»; montos con money();
       sin campos en la hoja; después «Tu respaldo», «Moneda» y «Más», y en la beta «Contanos» de última (U4). De noche igual."""
    ctx, pg, errs = await nueva(init='window.HC_RESPALDO=true'); R = {}   # v7.62 · U1: con «Tu respaldo ›», que en la beta está apagado
    await inyectar(pg, est_ajustes())
    await abrir_ajustes(pg)
    R['filas'] = await filas(pg)
    # v8 · spec 6v8.1 fila 24: cuatro grupos en este orden: «Tus números» (salario, día de pago, horas, lo básico, ahorro), «Preferencias» (nombre, idioma,
    # tema, moneda), «Tus datos» (respaldo, …, «Borrar todo» en rojo al final; «Privacidad y términos» primera, 6v8.10) y «Ayuda» («Datos de ejemplo», la fila que
    # antes decía «Más», y «Contanos»). «Ver el recorrido otra vez», «Descargar respaldo», «Exportar» y «Restaurar» son botones, no filas.
    # fila 45 (spec 6v8.40): arriba los seis datos en el orden votado (salario, lo básico, ahorro, horas, día de pago, nombre); después «Preferencias»
    R['ok_filas'] = R['filas'][:9] == ['Lo que te llega al mes ₡1,450,000', 'Lo básico al mes ₡800,000', 'Ahorro al mes ₡60,000', 'Horas que trabajás a la semana 40',
                                       'Día de pago 24', 'Cómo te llamo —', 'Idioma Español', 'Tema Claro', 'Moneda ₡']
    # v7.64 · spec 6m.13 b y c: «Moneda ₡ ›» (con el símbolo elegido a la derecha) va justo encima de «Más», con el aspecto de Idioma y Tema
    # v7.112 · spec U4: con BETA=true, «Contanos ›» con la bajada «¿Algo no se entiende? Escribinos.» va de última, debajo de «Más ›»; con BETA=false no se dibuja
    R['info_beta'] = await pg.evaluate("typeof BETA!=='undefined'&&BETA===true")
    cola = ['Contanos ¿Algo no se entiende? Escribinos.'] if R['info_beta'] else []
    R['ok_respaldo_y_mas'] = R['filas'][9:] == ['Privacidad y términos', 'Tu respaldo', 'Borrar todo y empezar de cero', 'Datos de ejemplo'] + cola   # v8 fila 24 (antes «Tu respaldo», «Moneda», «Más»); 6v8.10 punto 4: «Privacidad y términos», primera de «Tus datos»
    R['ok_sin_campos'] = await pg.evaluate("document.querySelectorAll('#view input').length") == 0 and not await pg.evaluate("sheetOpen()")   # spec 6l T4d
    R['ok_flechas'] = await flechas45(pg)   # v8 fila 24: «Borrar todo» es una fila roja sin «›»
    await pg.evaluate("S.theme='dark';save();applyTheme();shSettings()"); await esperar(pg, 400)
    R['ok_noche_tema_oscuro'] = de(await filas(pg), 'Tema') == 'Tema Oscuro'
    R['errores'] = errs; await ctx.close(); return R


async def q12(nueva):
    """(16a) «Cómo te llamo»: abre una hoja chica con ese solo campo y «Guardar»; guarda limpio y con tope 30; vuelve a Ajustes con el valor; Hoy saluda.
       HTML como texto. Vacío vuelve a «—»."""
    ctx, pg, errs = await nueva(); R = {}
    await inyectar(pg, est_ajustes())
    await abrir_ajustes(pg); await fila(pg, 'Cómo te llamo')
    R['titulo'] = await titulo(pg)
    R['ok_hoja_chica'] = R['titulo'] == 'Cómo te llamo' and await pg.evaluate("document.querySelectorAll('#sheetBody input').length") == 1 and await pg.locator('#sName').count() == 1
    R['ok_un_boton'] = await pg.evaluate("[...document.querySelectorAll('#sheetBody button.btn')].map(b=>b.textContent)") == ['Guardar', 'Atrás']   # spec 6l T4b: «Atrás» debajo de «Guardar» (antes «un solo botón»)
    await pg.evaluate("document.getElementById('sName').value='  Ana\u200E <b>x</b> 123456789012345678901234567890'")
    await pg.click('#sheetBody button.btn'); await esperar(pg, 500)
    R['vuelve'] = await titulo(pg)
    R['ok_vuelve_a_ajustes'] = R['vuelve'] == 'Ajustes'
    R['S_name'] = await pg.evaluate("S.name")
    R['ok_limpio_y_tope_30'] = R['S_name'] == 'Ana <b>x</b> 123456789012345678'[:30] and len(R['S_name']) <= 30
    R['ok_fila_con_nombre'] = de(await filas(pg), 'Cómo te llamo') == 'Cómo te llamo ' + R['S_name'].strip()
    R['ok_sin_html'] = await pg.evaluate("document.querySelectorAll('#view .set-scr .door b').length") == 0   # spec 6l T4d
    await cerrar_hoja(pg); await ir(pg, 'today')
    R['ok_hoy_saluda'] = await pg.evaluate("document.querySelector('#view > h1, #view > .cr-franja > h1').textContent") == 'Hola, ' + R['S_name']
    R['ok_nameAsked'] = await pg.evaluate("S.nameAsked") is True
    await abrir_ajustes(pg); await fila(pg, 'Cómo te llamo'); await pg.fill('#sName', ''); await pg.click('#sheetBody button.btn'); await esperar(pg, 500)
    R['ok_vacio_raya'] = de(await filas(pg), 'Cómo te llamo') == 'Cómo te llamo —'
    R['errores'] = errs; await ctx.close(); return R


async def q13(nueva):
    """(16a) los números, cada uno en su hoja, con la misma validación de antes: salario 0 no se guarda; «1,200,000» sí; horas vacías → 173;
       día 45 → 31 y 0 → 1 (v7.116 · 6bu.19: ya no, dicen day_range y el día queda); ahorro 75000.6 → 75001; lo básico. Cada uno vuelve a Ajustes con el valor nuevo."""
    ctx, pg, errs = await nueva(); R = {}
    await inyectar(pg, est_ajustes(hours=160))
    await abrir_ajustes(pg)

    async def poner(rotulo, campo, valor):
        await fila(pg, rotulo)
        if campo == 'sSal':   # v7.66 · spec 6o.2 b: la hoja del ingreso abre con cajitas; el campo está detrás de «Cambiar»
            await pg.click('#sheetBody [data-action=ing-edit]'); await esperar(pg, 450)
        ok = await pg.locator('#' + campo).count() == 1 and await titulo(pg) == rotulo
        if await pg.evaluate("t=>document.getElementById(t).tagName", campo) == 'SELECT':   # v8 · spec 6v8.23: el día de pago es una lista con los días 1 a 31
            ok = ok and await pg.evaluate("t=>[...document.getElementById(t).options].filter(o=>o.value).map(o=>+o.value).join()", campo) == ','.join(str(d) for d in range(1, 32))
            await pg.select_option('#' + campo, valor)
        else:
            await pg.fill('#' + campo, valor)
        await pg.click('#sheetBody button.btn'); await esperar(pg, 500)
        if campo == 'sSal' and await pg.locator('#sheetBody #ingRows').count():   # v7.101 · spec 6ba.9 1 d: «Guardar» vuelve a las filas (antes, las cajitas #ingCajitas, v7.66); su «Atrás», a Ajustes
            await pg.click('#sheetBody [data-action=sheet-back]'); await esperar(pg, 500)
        return ok and await titulo(pg) == 'Ajustes'
    R['ok_sal0'] = await poner('Lo que te llega al mes', 'sSal', '0') and await pg.evaluate("S.salary") == 1450000
    R['ok_sal'] = await poner('Lo que te llega al mes', 'sSal', '1,200,000') and await pg.evaluate("S.salary") == 1200000
    R['ok_hrs'] = await poner('Horas que trabajás a la semana', 'sHrs', '') and await pg.evaluate("S.hours") == 173
    R['ok_ess'] = await poner('Lo básico al mes', 'sEss', '500000') and await pg.evaluate("S.essentials") == 500000
    # v8 · spec 6v8.23: con la lista ya no se puede escribir 45 ni 0 (antes 45 → 31 y 0 → 1); se eligen los dos extremos y la lista trae solo 1 a 31
    R['ok_dia31'] = await poner('Día de pago', 'sPay', '31') and await pg.evaluate("S.payday") == 31
    R['ok_dia1'] = await poner('Día de pago', 'sPay', '1') and await pg.evaluate("S.payday") == 1
    R['ok_ahorro'] = await poner('Ahorro al mes', 'sFund', '75000.6') and await pg.evaluate("S.fund.monthly") == 75001
    R['filas'] = (await filas(pg))[:6]
    R['ok_filas_nuevas'] = R['filas'] == ['Lo que te llega al mes ₡1,200,000', 'Lo básico al mes ₡500,000', 'Ahorro al mes ₡75,001', 'Horas que trabajás a la semana 40', 'Día de pago 1', 'Cómo te llamo —']   # fila 45: orden votado   # v8 fila 24: orden de los grupos
    await pg.reload(); await esperar(pg, 700)
    R['ok_guardado'] = await pg.evaluate("[S.salary,S.hours,S.essentials,S.payday,S.fund.monthly]") == [1200000, 173, 500000, 1, 75001]   # v8 · spec 6v8.23: el día se elige en la lista y el 1 se guarda (ok_dia1); recargar lo deja en 1. Antes (v7.116, 6bu.19) se escribía 0 y quedaba 24
    R['errores'] = errs; await ctx.close(); return R


async def q14(nueva):
    """(16a) «Guardar» sin tocar el campo no pisa lo que llegó de otro teléfono con la hoja abierta (v7.43, syn-06), campo por campo: con la hoja chica
       de cada dato abierta llega un valor nuevo de ESE dato y «Guardar» sin tocar lo deja. (Revisión de v7.55, indep 5: antes las horas se cambiaban con la
       hoja del salario abierta, que no tiene ese campo, y esa parte no podía fallar.)"""
    ctx, pg, errs = await nueva(); R = {}
    await inyectar(pg, est_ajustes())
    await abrir_ajustes(pg)
    for rotulo, llega, lee, v in (('Lo que te llega al mes', 'S.salary=999000', 'S.salary', 999000), ('Horas que trabajás a la semana', 'S.hours=150', 'S.hours', 150),
                                  ('Lo básico al mes', 'S.essentials=700000', 'S.essentials', 700000), ('Día de pago', 'S.payday=12', 'S.payday', 12),
                                  ('Ahorro al mes', 'S.fund.monthly=55000', 'S.fund.monthly', 55000)):
        await fila(pg, rotulo)
        await pg.evaluate(llega)
        await pg.click('#sheetBody button.btn'); await esperar(pg, 500)
        R['ok_no_pisa_' + lee.split('.')[-1]] = await pg.evaluate(lee) == v and await titulo(pg) == 'Ajustes'
    R['errores'] = errs; await ctx.close(); return R


async def q15(nueva):
    """(16a) Idioma y Tema abren una hoja con el control segmentado de hoy: English cambia la hoja y, al volver, Ajustes está en inglés;
       Oscuro pone el tema y la fila dice «Oscuro»."""
    ctx, pg, errs = await nueva(); R = {}
    await inyectar(pg, est_ajustes())
    await abrir_ajustes(pg); await fila(pg, 'Tema')
    R['ok_tema_hoja'] = await titulo(pg) == 'Tema' and await pg.locator('#sheetBody [data-action=theme-set]').count() == 3
    await pg.click('#sheetBody [data-action=theme-set][data-t=dark]'); await esperar(pg, 400)
    R['ok_tema_puesto'] = await pg.evaluate("S.theme") == 'dark' and await titulo(pg) == 'Tema'
    await pg.click('#shade', position={'x': 195, 'y': 8}); await esperar(pg, 500)
    R['ok_vuelve_tema'] = await titulo(pg) == 'Preferencias' and de(await filas(pg), 'Tema') == 'Tema Oscuro'   # fila 45: la hoja vuelve a «Preferencias»
    await pantalla(pg, 'app'); await fila(pg, 'Idioma')   # fila 45: se entra por «Preferencias»
    R['ok_idioma_hoja'] = await titulo(pg) == 'Idioma' and await pg.locator('#sheetBody [data-action=lang]').count() == 2
    await pg.click('#sheetBody [data-action=lang][data-l=en]'); await esperar(pg, 400)
    R['ok_hoja_en_ingles'] = await titulo(pg) == 'Language'
    await pg.click('#shade', position={'x': 195, 'y': 8}); await esperar(pg, 500)
    R['vuelve'] = [await titulo(pg), (await filas(pg))[6:8]]   # en «Preferencias», Idioma y Tema son la 7.ª y la 8.ª fila; fila 45: la hoja vuelve a esa pantalla
    R['ok_ajustes_en_ingles'] = R['vuelve'] == ['Preferences', ['Language English', 'Theme Dark']]
    R['errores'] = errs; await ctx.close(); return R


async def q16(nueva):
    """(16a) desde el recibo de Tu plata, «Lo que te llega al mes» abre la hoja chica del salario y vuelve al recibo; a 320 px, de día y de noche,
       ninguna fila de Ajustes se sale ni se corta."""
    ctx, pg, errs = await nueva(); R = {}
    await inyectar(pg, est_ajustes())
    # spec 6l T6 opción A: el recibo se quitó; «Te llega al mes» de «Tu mes» (Tu plata) abre la misma hoja chica
    await pg.evaluate("tab='savings';render()"); await esperar(pg, 500)
    await pg.click('#payOrder [data-action=settings][data-f=sSal]'); await esperar(pg, 500)
    await pg.click('#sheetBody [data-action=ing-edit]'); await esperar(pg, 450)   # v7.66 · spec 6o.2 b: el campo, detrás de «Cambiar»
    R['ok_abre_salario'] = await titulo(pg) == 'Lo que te llega al mes' and await pg.locator('#sSal').count() == 1
    await pg.fill('#sSal', '1300000'); await pg.click('#sheetBody button.btn'); await esperar(pg, 500)
    await pg.click('#sheetBody [data-action=sheet-back]'); await esperar(pg, 500)   # v7.66 · «Guardar» vuelve a las cajitas; su «Atrás» cierra
    R['ok_tu_mes_al_dia'] = not await pg.evaluate("sheetOpen()") and '₡1,300,000' in await pg.inner_text('#payOrder') and await pg.evaluate("S.salary") == 1300000   # antes ok_vuelve_al_recibo
    await ctx.close()
    for W in (320, 360, 390):
        for th in ('light', 'dark'):
            ctx, pg, e2 = await nueva(W=W); errs += e2
            await inyectar(pg, est_ajustes(name='Fulanita de Tal Menganita Zeta', salary=123456789, essentials=98765432, theme=th, lang='es'))
            await abrir_ajustes(pg); await abrir_grupos(pg)   # fila 45 (6v8.40): se mide cada fila visible, arriba y en cada pantalla
            MID = """(raiz=>{const W=innerWidth,o=[];document.querySelectorAll(raiz).forEach(b=>{if(!b.getClientRects().length)return;
              b.querySelectorAll('.dl,.val,.chev').forEach(x=>{if(!x.getClientRects().length)return;const q=x.getBoundingClientRect();if(q.right>W-15.5||q.left<15.5||x.scrollWidth>x.clientWidth+1)o.push(b.innerText.slice(0,30)+' '+x.className);});});
              const s=document.documentElement;if(s.scrollWidth>s.clientWidth+1)o.push('page scroll');return o})"""   # spec 6l T4d: Ajustes es una pantalla
            mal = await pg.evaluate(MID + "('#view .set-scr .door')")
            for g in PANTALLAS45:
                await pantalla(pg, g); mal += [g + ': ' + x for x in await pg.evaluate(MID + "('#sheet.open .reac-pant .door')")]; await atras_a_ajustes(pg)
            R[f'ok_{W}_{th}'] = mal == []
            if mal: R[f'mal_{W}_{th}'] = mal
            await ctx.close()
    R['errores'] = errs; return R


CASOS_Q.update({'q11': q11, 'q12': q12, 'q13': q13, 'q14': q14, 'q15': q15, 'q16': q16})


# ---------- 12.1: cuando lo de más no alcanza para que la deuda baje ----------
async def wiz_paso2(pg, deudas):
    """Bienvenida y Armá tu plan con clics hasta el paso 2; deudas = [(nombre, saldo, tasa, mínimo)]."""
    await bienvenida(pg, '100000', '20000', '900000')
    await ir(pg, 'debts'); await pg.click('#view [data-action=wiz-open]'); await esperar(pg, 500)
    await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 450)
    for i, (n, bal, apr, mn) in enumerate(deudas):
        await pg.click('#wType [data-v=card]')
        await pg.fill('#wName', n); await pg.fill('#wBal', bal); await pg.fill('#wApr', apr); await pg.fill('#wMin', mn); await dia_wdue(pg, '10')
        await pg.click('.wiz [data-action=wiz-add]' if i < len(deudas) - 1 else '.wiz [data-action=wiz-next]'); await esperar(pg, 450)


async def paso(pg):
    return await pg.evaluate("wiz?wiz.step:null")


async def frase_need(pg):
    """El texto de la frase y del botón de 12.1 que están a la vista (o None)."""
    return await pg.evaluate("""(()=>{const b=document.querySelector('.wiz [data-action=wiz-use-need]');if(!b)return null;const p=b.previousElementSibling;
      return {frase:p?p.textContent.trim():'',boton:b.textContent.trim(),v:+b.dataset.v}})()""")


async def alcanza(pg, mas, metodos=('snowball', 'avalanche')):
    """¿Con «lo de más» = mas, el motor termina la deuda (con todos los caminos dados)? Solo para LEER (simulate lo verifica mathcheck.py)."""
    return await pg.evaluate("([b,ms])=>ms.every(m=>simulate(wiz.debts,wizMins()+b,m).ok)", [mas, list(metodos)])


async def q17(nueva):
    """(12.1, paso 2, una deuda) con el campo vacío y «Siguiente»: no avanza, el campo se sacude y sale «Con ₡N al mes ya empieza a bajar.» con «Usar ₡N»;
       N es lo menos (a mil) con que la deuda baja. «Usar» pone N en el campo; con eso «Siguiente» sí avanza. wz2_never ya no está."""
    ctx, pg, errs = await nueva(); R = {}
    await wiz_paso2(pg, [('Tarjeta cara', '1000000', '36', '20000')])
    R['ok_en_paso_2'] = await paso(pg) == 2
    await pg.evaluate("window.__sh=0;document.getElementById('wBudget').addEventListener('animationstart',()=>window.__sh++)")
    await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 500)
    R['paso_tras_siguiente'] = await paso(pg)
    R['ok_no_avanza'] = R['paso_tras_siguiente'] == 2
    R['ok_se_sacude'] = await pg.evaluate("window.__sh") >= 1 or await pg.evaluate("document.getElementById('wBudget').classList.contains('shake')")
    R['f'] = await frase_need(pg)
    n = R['f']['v'] if R['f'] else 0
    R['ok_frase'] = bool(R['f']) and R['f']['frase'] == f'Con ₡{n:,} al mes ya empieza a bajar.' and R['f']['boton'] == f'Usar ₡{n:,}'
    R['ok_N_es_lo_menos_a_mil'] = n > 0 and n % 1000 == 0 and await alcanza(pg, n, ('snowball',)) and not await alcanza(pg, n - 1000, ('snowball',))
    R['ok_sin_wz2_never'] = 'Ojo: con eso' not in await pg.evaluate("document.body.innerText") and await pg.evaluate("!('wz2_never' in I18N.es)&&!('wz2_never' in I18N.en)")
    await pg.click('.wiz [data-action=wiz-use-need]'); await esperar(pg, 300)
    R['campo'] = await pg.evaluate("document.getElementById('wBudget').value")
    R['ok_usar_pone_N'] = R['campo'] == f'{n:,}' and await paso(pg) == 2 and await frase_need(pg) is None
    await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 500)
    R['ok_avanza_con_N'] = await paso(pg) == 3 and await pg.evaluate("wiz.more") == n
    R['errores'] = errs; await ctx.close(); return R


async def q18(nueva):
    """(12.1, paso 2, varias deudas) al escribir muy poco sale la misma frase con el botón (los dos caminos tienen que terminar, como el paso 4);
       0 escrito a mano tampoco deja pasar (y como 0 no alcanza, «Nada por ahora» no se ofrece: revisión de v7.55, indep 3)."""
    ctx, pg, errs = await nueva(); R = {}
    await wiz_paso2(pg, [('Tarjeta A', '800000', '36', '15000'), ('Tarjeta B', '300000', '30', '5000')])
    await pg.fill('#wBudget', '1000'); await esperar(pg, 300)
    R['f'] = await frase_need(pg)
    n = R['f']['v'] if R['f'] else 0
    R['ok_frase_al_escribir'] = bool(R['f']) and R['f']['frase'] == f'Con ₡{n:,} al mes ya empieza a bajar.'
    R['ok_N_los_dos_caminos'] = n > 0 and await alcanza(pg, n) and not await alcanza(pg, n - 1000)
    R['ok_sin_nada_por_ahora'] = await pg.locator('.wiz [data-action=wiz-more-zero]').count() == 0
    await pg.fill('#wBudget', '0'); await esperar(pg, 200)
    await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 500)
    R['ok_cero_no_pasa'] = await paso(pg) == 2 and (await frase_need(pg) or {}).get('v') == n
    await pg.click('.wiz [data-action=wiz-use-need]'); await esperar(pg, 300)
    await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 500)
    R['ok_con_N_pasa'] = await paso(pg) == 3
    R['errores'] = errs; await ctx.close(); return R


async def al_paso5_y_estropear(pg):
    """Dos deudas que alcanzan; en el paso 5 se toca una deuda y se le pone un saldo enorme (Cambiar desde el paso 5, sin pasar por el paso 2)."""
    await wiz_paso2(pg, [('Tarjeta A', '200000', '30', '15000'), ('Préstamo', '300000', '20', '20000')])
    await pg.fill('#wBudget', '5000')
    for _ in range(4):
        if await paso(pg) == 5: break
        sel = '.wiz [data-action=wiz-choose]' if await pg.locator('.wiz [data-action=wiz-choose]').count() else '.wiz [data-action=wiz-next]'
        await pg.click(sel); await esperar(pg, 450)
    ok5 = await paso(pg) == 5 and await pg.locator('.wiz [data-action=wiz-finish]').count() == 1
    await pg.click('.wiz [data-action=wiz-edit5]:has-text("Tarjeta A")'); await esperar(pg, 450)
    await pg.fill('#wBal', '9000000'); await pg.fill('#wApr', '36')
    await pg.click('.wiz [data-action=wiz-add]'); await esperar(pg, 500)
    return ok5


async def q19(nueva):
    """(12.1, paso 5 desde «Cambiar», wiz.ret 5) el plan deja de alcanzar: en vez del aviso sin salida, la frase y «Usar ₡N»; al tocarlo se guarda
       lo de más (wiz.more y wiz.budget) y se ve el plan en el mismo paso, con «Empezar mi plan»."""
    ctx, pg, errs = await nueva(); R = {}
    R['ok_llego_al_5'] = await al_paso5_y_estropear(pg)
    R['paso'] = await paso(pg)
    R['ok_sigue_en_5'] = R['paso'] == 5
    R['f'] = await frase_need(pg)
    n = R['f']['v'] if R['f'] else 0
    R['ok_frase_y_boton'] = bool(R['f']) and R['f']['frase'] == f'Con ₡{n:,} al mes ya empieza a bajar.' and R['f']['boton'] == f'Usar ₡{n:,}'
    R['ok_sin_aviso_viejo'] = 'Volvé al paso 2' not in await pg.evaluate("document.body.innerText") and await pg.evaluate("!('wz_plan_bad' in I18N.es)&&!('wz_plan_bad' in I18N.en)")
    R['ok_N'] = n > 0 and await alcanza(pg, n) and not await alcanza(pg, n - 1000)
    await pg.click('.wiz [data-action=wiz-use-need]'); await esperar(pg, 500)
    R['ok_plan_en_el_5'] = await paso(pg) == 5 and await pg.locator('.wiz [data-action=wiz-finish]').count() == 1 and await frase_need(pg) is None
    R['ok_guardado'] = await pg.evaluate("[wiz.more,wiz.budget===wizMins()+wiz.more]") == [n, True]
    R['ok_fila_lo_de_mas'] = f'₡{n:,}' in await pg.inner_text('#wSum')
    R['errores'] = errs; await ctx.close(); return R


async def q20(nueva):
    """(12.1, paso 4) desde ahí, «‹ Atrás» lleva al paso 4 (elegir camino) que tampoco alcanza: la misma frase y el botón; al tocarlo, el paso 4 muestra los caminos."""
    ctx, pg, errs = await nueva(); R = {}
    await al_paso5_y_estropear(pg)
    await pg.click('.wiz [data-action=wiz-back]'); await esperar(pg, 500)
    R['paso'] = await paso(pg)
    R['ok_en_4'] = R['paso'] == 4
    R['f'] = await frase_need(pg)
    n = R['f']['v'] if R['f'] else 0
    R['ok_frase'] = bool(R['f']) and R['f']['frase'] == f'Con ₡{n:,} al mes ya empieza a bajar.'
    await pg.click('.wiz [data-action=wiz-use-need]'); await esperar(pg, 500)
    # v7.58 · D5: un botón por camino (uno solo si los dos órdenes son el mismo)
    R['ok_caminos_en_el_4'] = await paso(pg) == 4 and await pg.locator('.wiz [data-action=wiz-choose]').count() in (1, 2) and await pg.evaluate("wiz.more") == n
    R['errores'] = errs; await ctx.close(); return R


async def q21(nueva):
    """(12.1, dólares, en inglés) una deuda de $10,000 al 30 % con mínimo $200 (los intereses, $250, le ganan): la frase en inglés y N redondeado a $10
       (en dólares, redondear a mil daría $1,000 por $50 que faltan).
       Bienvenida de 10 000: la tarjeta la alcanza y «Faltan de anotar» no se queda (con 100 000 se quedaba con 90 000 y su pago; desde la revisión de v7.55
       el paso 2 la cuenta y con ella 0 ya alcanza, así que el caso no probaba el redondeo)."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '10000', '2000', '900000')
    await pg.evaluate("S.cur='$';S.lang='en';save();render()"); await esperar(pg, 300)
    await ir(pg, 'debts'); await pg.click('#view [data-action=wiz-open]'); await esperar(pg, 500)
    await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 450)
    await pg.click('#wType [data-v=card]')
    await pg.fill('#wName', 'Card'); await pg.fill('#wBal', '10000'); await pg.fill('#wApr', '30'); await pg.fill('#wMin', '200'); await dia_wdue(pg, '10')
    await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 450)
    await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 500)
    R['f'] = await frase_need(pg)
    n = R['f']['v'] if R['f'] else 0
    R['ok_ingles'] = bool(R['f']) and R['f']['frase'] == f'With ${n:,} a month it starts going down.' and R['f']['boton'] == f'Use ${n:,}'
    R['ok_N_a_diez'] = 0 < n <= 100 and n % 10 == 0 and await alcanza(pg, n, ('snowball',)) and not await alcanza(pg, n - 10, ('snowball',))
    R['errores'] = errs; await ctx.close(); return R


CASOS_Q.update({'q17': q17, 'q18': q18, 'q19': q19, 'q20': q20, 'q21': q21})


# ---------- revisión de v7.55 (3 oct; revq/resultado.json): cada caso copia el guion del revisor que lo encontró y falla con 475c08b ----------
# Ayudas con clics de verdad, como las de los revisores (trabajo-vk22/h.py y trabajo-k22/comun.py). Para LEER lo guardado se usan S, mins(),
# monthPayments() y planEndLabel(), las mismas funciones con que la app dibuja Hoy, Deudas y Tu plata.
async def wz_abrir(pg):
    await ir(pg, 'debts'); await pg.click('#view [data-action=wiz-open] >> nth=-1'); await esperar(pg, 500)
    if await pg.evaluate("!!wiz&&wiz.step===0"):
        await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 450)


async def dia_wdue(pg, valor):
    """v8 · spec 6v8.23: el día es una lista; en una versión vieja (q38 abre a74c4c9) sigue siendo un campo."""
    if await pg.evaluate("document.getElementById('wDue').tagName") == 'SELECT': await pg.select_option('#wDue', str(valor))
    else: await pg.fill('#wDue', str(valor))


async def wz_deuda(pg, name, bal, apr, mn, due, tipo='card'):
    await pg.click(f'#wType [data-v={tipo}]'); await esperar(pg, 120)
    await pg.fill('#wName', name); await pg.fill('#wBal', str(bal)); await pg.fill('#wApr', str(apr)); await pg.fill('#wMin', str(mn)); await dia_wdue(pg, str(due))
    await pg.click('.wiz [data-action=wiz-add]'); await esperar(pg, 400)


async def wz_listo(pg):
    await pg.click('.wiz .onb-2nd[data-action=wiz-next]'); await esperar(pg, 450)


async def wz_p2(pg, mas=None):
    if mas is not None:
        await pg.fill('#wBudget', str(mas)); await esperar(pg, 150)
    await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 450)
    return await paso(pg)


async def wz_p3(pg, fondo='0'):
    if fondo is not None:
        await pg.fill('#wFund', str(fondo))
    await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 450)


async def wz_p4(pg):
    """Si sale el paso 4, toca la sugerida. Devuelve si salió."""
    if await paso(pg) == 4 and await pg.locator('.wiz [data-action=wiz-choose]').count():
        await pg.click('.wiz [data-action=wiz-choose]'); await esperar(pg, 450); return True
    return False


async def leer5(pg):
    """El paso 5 tal como se ve: el total («Al mes»; hasta v7.60.1 la fila «Al mes, en total» del recibo, desde v7.60.2 la cajita de arriba), «Lo de más», las filas del mes (nombre, monto, si es fija) y el texto."""
    return await pg.evaluate("""(()=>{const v=document.querySelector('.wiz'),n=s=>+String(s||'').replace(/\\D/g,'')||0,r=[...document.querySelectorAll('#wSum .brk-row')];
      return {paso:wiz&&wiz.step,texto:v?v.innerText.replace(/\\s+/g,' '):'',total:n((document.querySelector('.wiz .wz-top .wz-stat .wz-v')||{}).textContent),
        mas:n(((r[1]||{}).querySelector&&r[1].querySelector('strong')||{}).textContent),
        filas:[...document.querySelectorAll('.wiz .wz-rows .wz-row')].map(e=>[e.querySelector('span').childNodes[0].textContent.trim(),n(e.querySelector('strong').textContent),e.classList.contains('wz-still')])}})()""")


async def fin(pg):
    await pg.click('.wiz [data-action=wiz-finish]'); await esperar(pg, 900)
    # v8 · spec 6v8.54 (K123, capa 84): al cerrar Armá tu plan, si alguna deuda nueva tocaba pagar antes de hoy, sale encima de Deudas «¿Ya pagaste alguna de estas este mes?» (q54_t).
    # La persona la contesta: «Guardar» con las casillas sin marcar vale «ninguna» (punto 2: empiezan sin marcar; cerrar vale lo mismo), no anota ningún pago y deja el saldo y el plan como están,
    # que es lo que estos casos miden. Sin ella las pestañas quedan inertes debajo de la hoja
    if await pg.locator('#q54Save').count():
        await pg.click('#q54Save'); await esperar(pg, 900)


async def guardado(pg):
    """Lo que queda guardado y lo que dibujan Deudas y Hoy con eso."""
    g = await pg.evaluate("""(()=>{const R=plan();return {budget:S.budget,mins:mins(),method:S.method,ok:R.ok,fin:R.ok?planEndLabel(S.debts,R):null,
      filas:monthPayments().map(x=>[x.d.name,Math.round(x.amount)]),deudas:S.debts.map(d=>[d.name,d.balance,d.min])}})()""")
    g['plan_ui'] = await plan_ui(pg)
    g['mas_ui'] = await pg.evaluate("(()=>{const r=[...document.querySelectorAll('#planSum .brk-row')][1];return r?+r.querySelector('strong').textContent.replace(/\\D/g,''):null})()")
    return g


_CORTO = {'enero': 'ene.', 'febrero': 'feb.', 'marzo': 'mar.', 'abril': 'abr.', 'mayo': 'may.', 'junio': 'jun.', 'julio': 'jul.', 'agosto': 'ago.', 'setiembre': 'set.', 'octubre': 'oct.', 'noviembre': 'nov.', 'diciembre': 'dic.'}


def _fin5(fin):
    """«en 3 meses (diciembre de 2026)» (planEndLabel) → «Terminás dic. 2026 en 3 meses» (la cajita «Terminás» del paso 5; fecha corta desde v7.60.2 p21 B, la tabla de meses está aquí, no sale del código)."""
    # v7.113 · spec 6bl.3: planEndLabel ya dice «en 3 meses (…)», «en 1 mes (…)» o «este mes (…)» (N de calendario) y la cajita «Terminás» del paso 5 lo repite igual
    m = re.fullmatch(r'(este mes|en 1 mes|en \d+ meses) \((\w+) de (\d{4})\)', fin or '')
    return f'Terminás {_CORTO[m.group(2)]} {m.group(3)} {m.group(1)}' if m else '\u0000sin fecha'


def _n_de_calendario(texto):
    """v7.113 · spec 6bl.3: el N de «Terminás {mes corto} {año} en N meses» es (mes de esa fecha) − (este mes), contado aquí con el reloj de la máquina
    (esta prueba no fija el reloj); «este mes» es 0 y «en 1 mes» es 1. Así la prueba falla con N = meses del plan (uno de más), aunque la fecha y el N
    salgan de la misma cuenta equivocada."""
    import datetime
    m = re.search(r'Terminás (\S+) (\d{4}) (este mes|en 1 mes|en (\d+) meses)', texto or '')
    if not m or m.group(1) not in _CORTO.values():
        return False
    i = list(_CORTO.values()).index(m.group(1))
    hoy = datetime.date.today()
    n = 0 if m.group(3) == 'este mes' else 1 if m.group(3) == 'en 1 mes' else int(m.group(4))
    return int(m.group(2)) * 12 + i - (hoy.year * 12 + hoy.month - 1) == n


def cuadra(p5, g):
    """Regla 10: lo que dijo el paso 5 es lo que queda guardado (total, cada deuda, fecha de fin)."""
    return {'ok_total_igual': p5['total'] == g['budget'] == g['plan_ui'],
            'ok_cada_deuda_igual': sorted(f[:2] for f in p5['filas']) == sorted(g['filas']),
            'ok_fecha_igual': bool(g['fin']) and _fin5(g['fin']) in p5['texto'],
            'ok_n_de_calendario': _n_de_calendario(p5['texto'])}   # v7.60.2 · «Terminás {mes de año} en N meses» (la cajita) dice lo mismo que planEndLabel «N meses ({mes de año})»


async def plan_k22(pg, bien, deudas, mas, fondo='0'):
    """Guion de k22-01/03/04 (trabajo-vk22/v3.py): bienvenida, Armá tu plan con «+ Agregar» por deuda y «Listo», paso 2, paso 3, paso 4 (la sugerida), paso 5."""
    await bienvenida(pg, *bien)
    await wz_abrir(pg)
    for d in deudas:
        await wz_deuda(pg, *d)
    await wz_listo(pg)
    paso_tras_2 = await wz_p2(pg, mas)
    return paso_tras_2


TARJ_BAC = ('Tarjeta BAC', 300000, 36, 15000, 10, 'card')
PREST = ('Préstamo', 200000, 24, 10000, 20, 'loan')


async def q22(nueva):
    """(k22-01 A) bienvenida 1 000 000 / 50 000 / 500 000; Armá tu plan con Tarjeta BAC 300 000 y Préstamo 200 000; lo de más 10 000; paso 3 en 0; la sugerida.
       Lo que dice el paso 5 (total, cada deuda, fecha) es lo que queda guardado; «Faltan de anotar» sale en el paso 5 como fila fija con su pago; lo de más sigue en 10 000."""
    ctx, pg, errs = await nueva(); R = {}
    await plan_k22(pg, ('1000000', '50000', '500000'), [TARJ_BAC, PREST], '10000')
    await wz_p3(pg); R['paso4'] = await wz_p4(pg)
    R['p5'] = await leer5(pg); await fin(pg); R['g'] = await guardado(pg)
    R.update(cuadra(R['p5'], R['g']))
    R['ok_faltan_fila_fija'] = any(f[0] == FALTA and f[2] and f[1] > 0 for f in R['p5']['filas'])
    R['ok_lo_de_mas_10000'] = R['p5']['mas'] == 10000 and R['g']['budget'] - R['g']['mins'] == 10000 and R['g']['mas_ui'] == 10000
    R['errores'] = errs; await ctx.close(); return R


async def q23(nueva):
    """(k22-01 B) lo mismo con lo de más 40 000: el total, lo de más (40 000), lo que va a cada deuda y la fecha del paso 5 no cambian al guardar."""
    ctx, pg, errs = await nueva(); R = {}
    await plan_k22(pg, ('1000000', '50000', '500000'), [TARJ_BAC, PREST], '40000')
    await wz_p3(pg); R['paso4'] = await wz_p4(pg)
    R['p5'] = await leer5(pg); await fin(pg); R['g'] = await guardado(pg)
    R.update(cuadra(R['p5'], R['g']))
    R['ok_lo_de_mas_40000'] = R['p5']['mas'] == 40000 and R['g']['budget'] - R['g']['mins'] == 40000 and R['g']['mas_ui'] == 40000
    R['errores'] = errs; await ctx.close(); return R


async def q24(nueva):
    """(k22-03) bienvenida 1 000 000 / 15 000 / 500 000; solo Tarjeta 100 000 al 36 % con mínimo 4 000; paso 2 con 0: no avanza y sale «Usar»
       (con «Faltan de anotar» la deuda no baja). Con «Usar», el plan guardado termina (plan() ok) y su fecha es la del paso 5."""
    ctx, pg, errs = await nueva(); R = {}
    R['paso_tras_cero'] = await plan_k22(pg, ('1000000', '15000', '500000'), [('Tarjeta', 100000, 36, 4000, 10, 'card')], '0')
    R['f'] = await frase_need(pg)
    R['ok_cero_no_pasa'] = R['paso_tras_cero'] == 2 and bool(R['f'])
    if R['paso_tras_cero'] == 2 and R['f']:
        await pg.click('.wiz [data-action=wiz-use-need]'); await esperar(pg, 300)
        await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 450)
    await wz_p3(pg); await wz_p4(pg)
    R['p5'] = await leer5(pg); await fin(pg); R['g'] = await guardado(pg)
    R['ok_plan_guardado_termina'] = R['g']['ok'] is True
    R.update(cuadra(R['p5'], R['g']))
    R['errores'] = errs; await ctx.close(); return R


async def q25(nueva):
    """(k22-04) bienvenida 1 000 000 / 50 000 / 500 000; solo Tarjeta BAC 700 000 al 36 % con mínimo 28 000; lo de más 30 000.
       Con «Faltan de anotar» hay dos deudas: sale el paso 4 (elegís el camino) y lo que dice el paso 5 es lo que queda guardado."""
    ctx, pg, errs = await nueva(); R = {}
    await plan_k22(pg, ('1000000', '50000', '500000'), [('Tarjeta BAC', 700000, 36, 28000, 10, 'card')], '30000')
    await wz_p3(pg)
    R['metodo_4'] = await pg.evaluate("wiz&&wiz.step===4?(wiz.pick||null):null")
    R['ok_sale_paso_4'] = await wz_p4(pg)
    R['p5'] = await leer5(pg); R['metodo_5'] = await pg.evaluate("wiz.method")
    await fin(pg); R['g'] = await guardado(pg)
    R.update(cuadra(R['p5'], R['g']))
    R['ok_camino_elegido'] = R['g']['method'] == R['metodo_5'] and (R['metodo_4'] is None or R['metodo_4'] == R['metodo_5'])
    R['errores'] = errs; await ctx.close(); return R


async def q26(nueva):
    """(indep 2) bienvenida 100 000 / 20 000 / 900 000; Tarjeta 30 000 con mínimo 5 000 y «Listo»; lo de más vacío. El paso 5 dice «Al mes, en total»
       lo mismo que queda en Tu plan (antes ₡5,000 contra ₡19,000), con «Faltan de anotar» en una fila fija con su pago (14 000)."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '100000', '20000', '900000')
    await wz_abrir(pg)
    await pg.click('#wType [data-v=card]'); await pg.fill('#wName', 'Tarjeta'); await pg.fill('#wBal', '30000'); await pg.fill('#wApr', '30'); await pg.fill('#wMin', '5000'); await dia_wdue(pg, '10')
    await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 450)
    await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 450)   # lo de más vacío
    for _ in range(4):
        if await pg.locator('.wiz [data-action=wiz-finish]').count(): break
        sel = '.wiz [data-action=wiz-choose]' if await pg.locator('.wiz [data-action=wiz-choose]').count() else '.wiz [data-action=wiz-next]'
        await pg.click(sel); await esperar(pg, 450)
    R['p5'] = await leer5(pg); await fin(pg); R['g'] = await guardado(pg)
    R.update(cuadra(R['p5'], R['g']))
    R['ok_faltan_14000_fija'] = [f for f in R['p5']['filas'] if f[0] == FALTA] == [[FALTA, 14000, True]]
    R['errores'] = errs; await ctx.close(); return R


CASOS_Q.update({'q22': q22, 'q23': q23, 'q24': q24, 'q25': q25, 'q26': q26})


async def q27(nueva):
    """(k22-02, guion de trabajo-vk22/v2.py k02) el plan de q23 (lo de más 40 000, «Faltan de anotar» se queda); después «Revisar mi plan paso a paso»
       › «Listo» sin cambiar deudas › paso 2 sin tocar › paso 3 › paso 4 › paso 5 › «Empezar mi plan». El paso 2 trae los 40 000 y el plan no cambia."""
    ctx, pg, errs = await nueva(); R = {}
    await plan_k22(pg, ('1000000', '50000', '500000'), [TARJ_BAC, PREST], '40000')
    await wz_p3(pg); await wz_p4(pg); await fin(pg)
    R['antes'] = await guardado(pg)
    await wz_abrir(pg); await wz_listo(pg)
    R['campo_paso2'] = await pg.input_value('#wBudget')
    R['ok_paso2_trae_40000'] = R['campo_paso2'] == '40,000'
    await wz_p2(pg, None); await wz_p3(pg, None); await wz_p4(pg)
    R['p5'] = await leer5(pg); await fin(pg)
    R['despues'] = await guardado(pg)
    R['ok_plan_igual'] = all(R['antes'][k] == R['despues'][k] for k in ('budget', 'fin', 'filas', 'deudas', 'method')) and R['despues']['mas_ui'] == 40000
    R.update(cuadra(R['p5'], R['despues']))
    R['errores'] = errs; await ctx.close(); return R


CASOS_Q.update({'q27': q27})


# ---------- revisión de v7.55: lo pagado nunca vuelve como deuda (k22-05, k22-06, k22-07, e23-01, e23-02, e23-03, e23-05, indep 1) ----------
async def pagar(pg, did, monto):
    """«Ya pagué» desde la lista del mes (trabajo-ve23/v.py): el botón de esa deuda, el monto, intereses 0, «Confirmar»."""
    await ir(pg, 'today'); await pg.evaluate("closeSheet(true)")
    await pg.evaluate("shMonth()"); await esperar(pg, 500)
    # v7.64 · P23 (L32 5c): se elige la fila de esa deuda y se toca el único «Ya pagué» (#mpPay). Si la fila no está, la prueba falla;
    # si ya está pagada este mes (no se puede elegir), se anota como antes desde su hoja de pago
    fila = pg.locator(f'#payList .mp-row[data-id="{did}"]')
    assert await fila.count(), f'qtest.pagar: no está la fila de {did} en «Pagos de este mes»'
    if 'done' in (await fila.first.get_attribute('class') or ''):
        await pg.evaluate("d=>shPay(d,0)", did)
    else:
        # se toca la fila del lado del monto: junto al nombre está la flechita «›» (otro botón, 44 × 44, abre la deuda; 6m.9)
        pk = fila.first.locator('.mp-pick'); bb = await pk.bounding_box()
        await pk.click(position={'x': bb['width'] - 24, 'y': bb['height'] / 2}); await esperar(pg, 200)
        assert await pg.locator(f'#mpPay[data-id="{did}"]').count(), f'qtest.pagar: «Ya pagué» no quedó en {did}'
        await pg.click('#mpPay')
    await esperar(pg, 500)
    await pg.fill('#pTotal', str(monto))
    await pg.evaluate("()=>document.querySelectorAll('#sheet details').forEach(x=>x.open=true)")   # v7.65 · 6n.10: intereses y póliza van en «Cambiar intereses o fecha»; se abre como lo haría la persona
    for c in ('#pInt', '#pIns'):
        if await pg.locator(c).count(): await pg.fill(c, '0')
    await pg.click('[data-action=pay-confirm]'); await esperar(pg, 1500)
    await cerrar_hoja(pg)


async def quitar(pg, did):
    await hoja_deuda(pg, did)
    await pg.click('[data-action=debt-remove]'); await esperar(pg, 400); await pg.click('#confirmYes'); await esperar(pg, 700); await cerrar_hoja(pg)


async def did_de(pg, nombre):
    return await pg.evaluate("n=>(S.debts.find(d=>d.name===n)||{}).id", nombre)


async def falta(pg):
    return [x for x in await deudas_S(pg) if x[0] == FALTA]


async def q28(nueva):
    """(k22-05, por la hoja) plan de q23 («Faltan de anotar» 500 000); «Ya pagué» 100 000 a Tarjeta BAC (total 900 000); el estado de cuenta dice 205 000:
       Cambiar › saldo 205 000. Lo pagado no vuelve: «Faltan de anotar» 495 000 (lo anotado de la tarjeta sube 5 000) con su pago en proporción
       (50 000 × 495 000 ÷ 1 000 000 = 24 750); «Debés en total» 900 000, no 1 000 000."""
    ctx, pg, errs = await nueva(); R = {}
    await plan_k22(pg, ('1000000', '50000', '500000'), [TARJ_BAC, PREST], '40000')
    await wz_p3(pg); await wz_p4(pg); await fin(pg)
    tid = await did_de(pg, 'Tarjeta BAC')
    await pagar(pg, tid, 100000); R['total_tras_pago'] = await total_ui(pg)
    R['aviso'] = await corregir_saldo(pg, tid, '205000')
    R['S'] = await deudas_S(pg); R['total'] = await total_ui(pg)
    R['ok_total_900000'] = R['total_tras_pago'] == 900000 and R['total'] == 900000
    R['ok_faltan_495000_pago_24750'] = await falta(pg) == [[FALTA, 495000, 24750]] and R['aviso'] == ''
    R['errores'] = errs; await ctx.close(); return R


async def q29(nueva):
    """(k22-05, por Armá tu plan) lo mismo, pero el saldo se corrige en «Revisar mi plan paso a paso» › Tarjeta BAC › 205 000 › «Guardar cambios» › hasta el final:
       «Debés en total» 900 000, no 1 000 000."""
    ctx, pg, errs = await nueva(); R = {}
    await plan_k22(pg, ('1000000', '50000', '500000'), [TARJ_BAC, PREST], '40000')
    await wz_p3(pg); await wz_p4(pg); await fin(pg)
    tid = await did_de(pg, 'Tarjeta BAC')
    await pagar(pg, tid, 100000)
    await wz_abrir(pg)
    i = await pg.evaluate("wiz.debts.findIndex(d=>d.name==='Tarjeta BAC')")
    await pg.click(f'.wiz [data-action=wiz-edit][data-i="{i}"]'); await esperar(pg, 400)
    await pg.fill('#wBal', '205000'); await pg.click('.wiz [data-action=wiz-add]'); await esperar(pg, 450)
    await wz_listo(pg); R['ok_termino'] = await terminar_wiz(pg)
    R['S'] = await deudas_S(pg); R['total'] = await total_ui(pg)
    R['ok_total_900000'] = R['total'] == 900000
    R['ok_faltan_495000'] = [x[1] for x in await falta(pg)] == [495000]
    R['errores'] = errs; await ctx.close(); return R


async def q30(nueva):
    """(k22-06) bienvenida 500 000 / 25 000 / 500 000; Armá tu plan con Tarjeta BAC 300 000 y Préstamo 200 000, lo de más 40 000 («Faltan de anotar» se va);
       «Ya pagué» 100 000 a Tarjeta BAC; corregir su saldo a 205 000: no vuelve «Faltan de anotar», sin aviso, total 405 000 (no 500 000)."""
    ctx, pg, errs = await nueva(); R = {}
    await plan_k22(pg, ('500000', '25000', '500000'), [TARJ_BAC, PREST], '40000')
    await wz_p3(pg); await wz_p4(pg); await fin(pg)
    R['ok_se_fue'] = await falta(pg) == []
    tid = await did_de(pg, 'Tarjeta BAC')
    await pagar(pg, tid, 100000)
    R['aviso'] = await corregir_saldo(pg, tid, '205000')
    R['S'] = await deudas_S(pg); R['total'] = await total_ui(pg)
    R['ok_no_vuelve_405000'] = R['aviso'] == '' and await falta(pg) == [] and R['total'] == 405000
    R['errores'] = errs; await ctx.close(); return R


async def q31(nueva):
    """(k22-07) plan de q23 («Faltan de anotar» 500 000 con pago 25 000); «Ya pagué» 200 000 al Préstamo (queda en 0) y Quitar: «Faltan de anotar» no crece
       con lo pagado (sigue 500 000) y su pago en proporción no cambia (25 000); total 800 000, no 1 000 000."""
    ctx, pg, errs = await nueva(); R = {}
    await plan_k22(pg, ('1000000', '50000', '500000'), [TARJ_BAC, PREST], '40000')
    await wz_p3(pg); await wz_p4(pg); await fin(pg)
    R['antes'] = await falta(pg)
    pid = await did_de(pg, 'Préstamo')
    await pagar(pg, pid, 200000); R['total_tras_pago'] = await total_ui(pg)
    await quitar(pg, pid)
    R['S'] = await deudas_S(pg); R['total'] = await total_ui(pg)
    R['ok_total_800000'] = R['total_tras_pago'] == 800000 and R['total'] == 800000
    R['ok_faltan_igual_500000_pago_25000'] = R['antes'] == [[FALTA, 500000, 25000]] and await falta(pg) == [[FALTA, 500000, 25000]]
    R['errores'] = errs; await ctx.close(); return R


async def q32(nueva):
    """(e23-01, guion de trabajo-ve23/v.py a y a2) bienvenida 100 000 / 20 000 / 900 000; Tarjeta 60 000 y Préstamo 50 000 desde Deudas («Faltan de anotar» se va);
       «Ya pagué» 40 000 a la Tarjeta (queda en 20 000); Cambiar › 21 000: no vuelve nada y el total es 71 000. Con 19 000 (a2): tampoco, total 69 000."""
    R = {}
    for etq, saldo, total in (('a', '21000', 71000), ('a2', '19000', 69000)):
        ctx, pg, errs = await nueva()
        await bienvenida(pg, '100000', '20000', '900000')
        await agregar_deuda(pg, 'Tarjeta', '60000', '10000', '30', '10', 'card')
        await agregar_deuda(pg, 'Préstamo', '50000', '5000', '20', '10', 'loan')
        tid = await did_de(pg, 'Tarjeta')
        await pagar(pg, tid, 40000)
        R[etq + '_aviso'] = await corregir_saldo(pg, tid, saldo)
        R[etq + '_S'] = await deudas_S(pg); R[etq + '_total'] = await total_ui(pg)
        R[f'ok_{etq}_no_vuelve_{total}'] = R[etq + '_aviso'] == '' and await falta(pg) == [] and R[etq + '_total'] == total
        R['errores_' + etq] = errs; await ctx.close()
    return R


async def q33(nueva):
    """(e23-02, guion de trabajo-ve23/v.py b y bctl) bienvenida 100 000; Tarjeta 300 000 desde Deudas (error de dedo; «Faltan de anotar» se va); Préstamo 50 000
       anotado en Armá tu plan; «Ya pagué» 20 000 al Préstamo; Tarjeta › Cambiar › 30 000: vuelve con 100 000 − (30 000 + 50 000) = 20 000 (pago 4 000), total 80 000,
       igual que si el Préstamo se anota desde Deudas (control)."""
    R = {}
    for via in ('wiz', 'deudas'):
        ctx, pg, errs = await nueva()
        await bienvenida(pg, '100000', '20000', '900000')
        await agregar_deuda(pg, 'Tarjeta', '300000', '15000', '30', '10', 'card')
        if via == 'wiz':
            await wz_abrir(pg)
            await wz_deuda(pg, 'Préstamo', 50000, 20, 5000, 10, 'loan')
            await wz_listo(pg); R['ok_termino_wiz'] = await terminar_wiz(pg)
        else:
            await agregar_deuda(pg, 'Préstamo', '50000', '5000', '20', '10', 'loan')
        await pagar(pg, await did_de(pg, 'Préstamo'), 20000)
        R[via + '_aviso'] = await corregir_saldo(pg, await did_de(pg, 'Tarjeta'), '30000')
        R[via + '_S'] = await deudas_S(pg); R[via + '_total'] = await total_ui(pg)
        R[f'ok_{via}_vuelve_20000'] = await falta(pg) == [[FALTA, 20000, 4000]] and R[via + '_total'] == 80000 and R[via + '_aviso'] == 'Volvió «Faltan de anotar»: ₡20,000.'
        R['errores_' + via] = errs; await ctx.close()
    return R


async def q34(nueva):
    """(e23-03, guion de trabajo-ve23/v.py c y c2) bienvenida 100 000; Tarjeta 60 000 y Préstamo 50 000 («Faltan de anotar» se va); «Ya pagué» 50 000 al Préstamo
       (queda en 0) y Quitar; Tarjeta › Cambiar › 61 000 (sube): no vuelve, total 61 000. Con 59 000: tampoco (lo pagado al Préstamo no vuelve), total 59 000."""
    R = {}
    for etq, saldo, total in (('c', '61000', 61000), ('c2', '59000', 59000)):
        ctx, pg, errs = await nueva()
        await bienvenida(pg, '100000', '20000', '900000')
        await agregar_deuda(pg, 'Tarjeta', '60000', '10000', '30', '10', 'card')
        await agregar_deuda(pg, 'Préstamo', '50000', '5000', '20', '10', 'loan')
        pid = await did_de(pg, 'Préstamo')
        await pagar(pg, pid, 50000); await quitar(pg, pid)
        R[etq + '_total_tras_quitar'] = await total_ui(pg)
        R[etq + '_aviso'] = await corregir_saldo(pg, await did_de(pg, 'Tarjeta'), saldo)
        R[etq + '_S'] = await deudas_S(pg); R[etq + '_total'] = await total_ui(pg)
        R[f'ok_{etq}_no_vuelve_{total}'] = R[etq + '_total_tras_quitar'] == 60000 and R[etq + '_aviso'] == '' and await falta(pg) == [] and R[etq + '_total'] == total
        R['errores_' + etq] = errs; await ctx.close()
    return R


async def q35(nueva):
    """(e23-05, guion de trabajo-ve23/v2.py e) dos teléfonos; A anota Tarjeta 50 000 y los dos se juntan; a la vez, A anota Préstamo 60 000 («Faltan de anotar» se va sola)
       y B quita «Faltan de anotar» a mano; se juntan; B corrige el Préstamo a 6 000: no vuelve (quitarla a mano la borra para siempre, también en el otro teléfono)."""
    import subprocess as sp
    R = {}
    local = os.path.join(AQUI, '..', 'servidor', 'local.mjs')
    import random
    puerto = random.randint(20000, 60000); api = f'http://127.0.0.1:{puerto}'
    srv = sp.Popen(['node', local, str(puerto)], stdout=sp.PIPE, text=True)
    ctxs = []
    try:
        linea = await asyncio.get_event_loop().run_in_executor(None, srv.stdout.readline)
        R['ok_servidor_listo'] = 'listo' in linea
        init = f"window.HC_RESPALDO=true;window.HC_API='{api}'"   # v7.62 · U1: respaldo encendido
        ctxA, A, errA = await nueva(init=init); ctxs.append(ctxA)
        await bienvenida(A, '100000', '20000', '900000')
        codigo = await respaldo_y_codigo(A)
        ctxB, B, errB = await nueva(init=init); ctxs.append(ctxB)
        await unirse(B, codigo)
        await B.evaluate("S.tips={debts:true,money:true,progress:true};S.toured=true;save(true);closeSheet(true);render()"); await esperar(B, 500)
        for pg_ in (A, B):
            await pg_.evaluate("syncSoon=function(){}")
        await agregar_deuda(A, 'Tarjeta', '50000', '10000', '30', '10', 'card')
        await sincronizar(A); await sincronizar(B)
        R['B_base'] = await deudas_S(B)
        await agregar_deuda(A, 'Préstamo', '60000', '5000', '20', '10', 'loan')
        R['A_local'] = await deudas_S(A)
        await quitar(B, await B.evaluate("S.debts.find(d=>d.onb===true).id"))
        R['B_local'] = await deudas_S(B)
        await sincronizar(B); await sincronizar(A); await sincronizar(B)
        R['aviso_B'] = await corregir_saldo(B, await did_de(B, 'Préstamo'), '6000')
        R['B_final'] = await deudas_S(B)
        await sincronizar(B); await sincronizar(A)
        R['A_final'] = await deudas_S(A)
        R['ok_quitada_a_mano_no_vuelve'] = R['aviso_B'] == '' and await falta(B) == [] and await falta(A) == []
        R['ok_mismo_plan'] = await A.evaluate("JSON.stringify(shared())") == await B.evaluate("JSON.stringify(shared())")
        R['errores'] = [e for e in errA + errB if not ('Failed to load resource' in e and (api in e or 'ERR_INTERNET_DISCONNECTED' in e))]
    finally:
        for c in ctxs:
            try: await c.close()
            except Exception: pass
        srv.terminate()
    return R


async def q36(nueva):
    """(indep 1, guion de trabajo-revisor/mio.py m10 y m1) bienvenida 100 000 / 20 000; Tarjeta 100 000.
       A: la pagás entera («Ya pagué» 102 500) y después anotás en su hoja el saldo nuevo, 5 000: total 5 000, sin aviso (no vuelven los 100 000 pagados).
       B: pagás 20 000 y corregís el saldo 1 000 abajo (79 000): lo pagado no vuelve, el total sigue en 80 000 (antes 100 000)."""
    R = {}
    ctx, pg, errs = await nueva()
    await bienvenida(pg, '100000', '20000', '900000')
    await agregar_deuda(pg, 'Tarjeta', '100000', '10000', '30')
    tid = await did_de(pg, 'Tarjeta')
    await pagar(pg, tid, 102500)
    R['A_total_tras_pagar'] = await total_ui(pg)
    R['A_aviso'] = await corregir_saldo(pg, tid, '5000')
    R['A_S'] = await deudas_S(pg); R['A_total'] = await total_ui(pg)
    R['ok_A_total_5000_sin_aviso'] = R['A_total_tras_pagar'] == 0 and R['A_aviso'] == '' and R['A_total'] == 5000
    R['errores_A'] = errs; await ctx.close()
    ctx, pg, errs = await nueva()
    await bienvenida(pg, '100000', '20000', '900000')
    await agregar_deuda(pg, 'Tarjeta', '100000', '10000', '30')
    tid = await did_de(pg, 'Tarjeta')
    await pagar(pg, tid, 20000)
    R['B_total_tras_pagar'] = await total_ui(pg)
    R['B_aviso'] = await corregir_saldo(pg, tid, '79000')
    R['B_S'] = await deudas_S(pg); R['B_total'] = await total_ui(pg)
    # spec 6l Q decidido (2, 5 oct): faltan ₡1,000 (< ₡5,000): «Faltan de anotar» no vuelve y no hay aviso; lo pagado tampoco vuelve (antes ok_B_total_sigue_80000)
    R['ok_B_total_79000_sin_volver'] = R['B_total_tras_pagar'] == 80000 and R['B_total'] == 79000 and R['B_aviso'] == '' and R['B_S'] == [['Tarjeta', 79000, 10000]]
    R['errores_B'] = errs; await ctx.close()
    return R


CASOS_Q.update({'q28': q28, 'q29': q29, 'q30': q30, 'q31': q31, 'q32': q32, 'q33': q33, 'q34': q34, 'q35': q35, 'q36': q36})


# ---------- revisión de v7.55: un teléfono con la versión anterior (k22-08, indep 6) ----------
NOMBRES_V754 = ['todas mis deudas', 'all my debts', 'lo que falta anotar', 'still to write down']   # los nombres que reconoce onbNames() de a74c4c9 (v7.54)
_VIEJA = {}


def app_vieja():
    """La app de a74c4c9 (v7.54) sacada de git y servida en un puerto al azar entre 20000 y 60000. Devuelve la dirección base, o None si no se puede."""
    if 'base' in _VIEJA:
        return _VIEJA['base']
    import subprocess, random
    d = tempfile.mkdtemp(prefix='qtest-v754-'); atexit.register(shutil.rmtree, d, True)
    import tarfile, io
    r = subprocess.run(['git', '-C', os.path.join(AQUI, '..'), 'archive', '--format=tar', 'a74c4c9', 'app'], capture_output=True)   # desde la raíz: desde pruebas/ git filtra por la carpeta
    if r.returncode:
        _VIEJA['base'] = None; return None
    tarfile.open(fileobj=io.BytesIO(r.stdout)).extractall(d)
    if not os.path.exists(os.path.join(d, 'app', 'index.html')):
        _VIEJA['base'] = None; return None

    class H(SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    for _ in range(50):
        try:
            srv = ThreadingHTTPServer(('127.0.0.1', random.randint(20000, 60000)), functools.partial(H, directory=os.path.join(d, 'app')))
            break
        except OSError:
            continue
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    _VIEJA['base'] = f'http://127.0.0.1:{srv.server_address[1]}'
    return _VIEJA['base']


def onb_guardadas(est):
    return [d['name'] for d in (est or {}).get('debts', []) if d.get('onb') is True]


async def q37(nueva):
    """(k22-08 e indep 6) bienvenida 1 000 000 / 50 000 / 500 000 y Tarjeta BAC 300 000: en pantalla «Faltan de anotar» 700 000, pero lo que sale del teléfono
       (localStorage, el respaldo que viaja y el archivo de «Guardar respaldo») la lleva con un nombre que la versión anterior reconoce («Lo que falta anotar»).
       Al recargar, en pantalla sigue «Faltan de anotar»."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '1000000', '50000', '500000')
    await agregar_deuda(pg, 'Tarjeta BAC', '300000', '15000', '36', '10')
    R['ui'] = await nombres_ui(pg)
    R['ok_pantalla_nombre_nuevo'] = R['ui'] == sorted([FALTA, 'Tarjeta BAC'])
    R['ls'] = onb_guardadas((await estado(pg))['LS'])
    R['respaldo'] = onb_guardadas(await pg.evaluate("shared()"))
    await pg.click('header [data-action=settings]'); await esperar(pg, 450)
    await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=datos] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla datos (fila 45, 6v8.40)');b.click()})()"); await esperar(pg, 450)
    async with pg.expect_download() as dl:
        await pg.click('#sheet.open [data-action=backup]')
    R['archivo'] = onb_guardadas(json.loads(open(await (await dl.value).path(), encoding='utf-8').read()))
    await cerrar_hoja(pg)
    R['ok_lo_que_sale_lo_reconoce_v754'] = all(len(R[k]) == 1 and R[k][0].lower() in NOMBRES_V754 for k in ('ls', 'respaldo', 'archivo'))
    await pg.reload(); await esperar(pg, 800)
    R['ok_recarga_nombre_nuevo'] = await nombres_ui(pg) == sorted([FALTA, 'Tarjeta BAC']) and await total_ui(pg) == 1000000
    R['errores'] = errs; await ctx.close(); return R


async def q38(nueva):
    """(indep 6, ida y vuelta) lo guardado por esta versión (bienvenida 100 000, Tarjeta 50 000: «Faltan de anotar» 50 000) se abre con la versión anterior
       (a74c4c9, el mismo localStorage) y ahí se anota Préstamo 20 000: el total sigue en 100 000 (antes 120 000). De vuelta en esta versión: «Faltan de anotar» 30 000."""
    R = {}
    vieja = app_vieja()
    R['ok_hay_version_anterior'] = vieja is not None
    if not vieja:
        return R
    ctx, pg, errs = await nueva(); R = {'ok_hay_version_anterior': True}
    await bienvenida(pg, '100000', '20000', '900000')
    await agregar_deuda(pg, 'Tarjeta', '50000', '10000')
    ls = await pg.evaluate("localStorage.getItem(KEY)")
    await pg.goto(vieja + '/manifest.webmanifest')
    await pg.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY, ls])
    await pg.goto(vieja + '/index.html'); await esperar(pg, 900)
    R['vieja_abre'] = await deudas_S(pg)
    await agregar_deuda(pg, 'Préstamo', '20000', '5000', '20', '10', 'loan')
    R['vieja_tras_anotar'] = await deudas_S(pg); R['vieja_total'] = await total_ui(pg)
    R['ok_vieja_total_100000'] = R['vieja_total'] == 100000
    ls2 = await pg.evaluate("localStorage.getItem(KEY)")
    await inyectar(pg, json.loads(ls2))
    R['nueva_vuelve'] = await deudas_S(pg); R['nueva_total'] = await total_ui(pg)
    R['ok_nueva_faltan_30000'] = [x[:2] for x in await falta(pg)] == [[FALTA, 30000]] and R['nueva_total'] == 100000
    R['errores'] = errs; await ctx.close(); return R


async def q39(nueva):
    """(k22-08, guion de trabajo-k22/e9.py) dos teléfonos con el respaldo: A con esta versión, B con la anterior (a74c4c9). A: bienvenida 1 000 000 y Tarjeta BAC 300 000
       («Faltan de anotar» 700 000); B baja eso y abre la app dos veces; A también; A anota Préstamo 700 000: «Faltan de anotar» se va y los dos dan 1 000 000 (antes 1 700 000)."""
    import subprocess as sp, random
    R = {}
    vieja = app_vieja()
    R['ok_hay_version_anterior'] = vieja is not None
    if not vieja:
        return R
    local = os.path.join(AQUI, '..', 'servidor', 'local.mjs')
    puerto = random.randint(20000, 60000); api = f'http://127.0.0.1:{puerto}'
    srv = sp.Popen(['node', local, str(puerto)], stdout=sp.PIPE, text=True)
    ctxs = []
    try:
        linea = await asyncio.get_event_loop().run_in_executor(None, srv.stdout.readline)
        R['ok_servidor_listo'] = 'listo' in linea
        init = f"window.HC_RESPALDO=true;window.HC_API='{api}'"   # v7.62 · U1: respaldo encendido
        ctxA, A, errA = await nueva(init=init); ctxs.append(ctxA)
        await bienvenida(A, '1000000', '50000', '500000')
        codigo = await respaldo_y_codigo(A)
        ctxB, B, errB = await nueva(init=init); ctxs.append(ctxB)
        await B.goto(vieja + '/index.html'); await esperar(B, 800)
        await unirse(B, codigo)
        await B.evaluate("S.tips={debts:true,money:true,progress:true};S.toured=true;save(true);closeSheet(true);render()"); await esperar(B, 500)
        await A.evaluate("syncSoon=function(){}")
        await agregar_deuda(A, 'Tarjeta BAC', '300000', '15000', '36', '10')
        await sincronizar(A)
        for _ in range(2):
            await B.reload(); await esperar(B, 1500); await sincronizar(B)
        R['B_tras_abrir'] = await B.evaluate("S.debts.map(d=>[d.name,d.balance,d.onb===true])")
        for _ in range(2):
            await A.reload(); await esperar(A, 1500); await A.evaluate("syncSoon=function(){}"); await sincronizar(A)
        R['A_tras_volver'] = await A.evaluate("S.debts.map(d=>[d.name,d.balance,d.onb===true])")
        await agregar_deuda(A, 'Préstamo', '700000', '20000', '24', '20', 'loan')
        await sincronizar(A); await sincronizar(B); await sincronizar(A)
        R['A_final'] = await deudas_S(A); R['A_total'] = await total_ui(A); R['B_total'] = await total_ui(B)
        R['ok_total_1000000_en_los_dos'] = R['A_total'] == 1000000 and R['B_total'] == 1000000
        R['errores'] = [e for e in errA + errB if not ('Failed to load resource' in e and (api in e or 'ERR_INTERNET_DISCONNECTED' in e))]
    finally:
        for c in ctxs:
            try: await c.close()
            except Exception: pass
        srv.terminate()
    return R


CASOS_Q.update({'q37': q37, 'q38': q38, 'q39': q39})


# ---------- revisión de v7.55: paso 2 cuando 0 no alcanza (indep 3), la frase con lector de pantalla (w12-03), el paso 5 nunca vacío (indep 8) ----------
async def wiz_tarjeta_cara(pg, saldo='1000000', apr='36', minimo='20000'):
    """Guion de trabajo-revisor/mio.py m3 y trabajo-w12: bienvenida 100 000 / 20 000 / 900 000; Armá tu plan con una tarjeta y «Listo» con el formulario lleno."""
    await bienvenida(pg, '100000', '20000', '900000')
    await wz_abrir(pg)
    await pg.click('#wType [data-v=card]'); await pg.fill('#wName', 'Tarjeta cara'); await pg.fill('#wBal', saldo); await pg.fill('#wApr', apr); await pg.fill('#wMin', minimo); await dia_wdue(pg, '10')
    await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 450)


async def q40(nueva):
    """(indep 3) paso 2 con Tarjeta cara 1 000 000 al 36 % con mínimo 20 000 (los intereses le ganan al mínimo, así que 0 no deja pasar): no se ofrece
       «Nada por ahora» ni la frase «Si ahora no podés, poné 0» (sí la primera frase de la pista). Control: con Tarjeta 30 000 (0 sí alcanza) siguen las dos."""
    R = {}
    ctx, pg, errs = await nueva()
    await wiz_tarjeta_cara(pg)
    R['paso'] = await paso(pg)
    R['pista'] = await pg.evaluate("[...document.querySelectorAll('.wiz .hint')].map(e=>e.textContent).join(' | ')")
    R['boton_cero'] = await pg.locator('.wiz [data-action=wiz-more-zero]').count()
    R['ok_sin_nada_por_ahora'] = R['paso'] == 2 and R['boton_cero'] == 0
    R['ok_sin_frase_del_cero'] = 'poné 0' not in R['pista'] and 'Así terminás antes.' in R['pista']   # v7.65 · spec 6n.9, anexo A n.º 48; desde 6v8.96 (B091) «Así terminás antes.»
    R['errores'] = errs; await ctx.close()
    ctx, pg, errs = await nueva()
    await wiz_tarjeta_cara(pg, '30000', '30', '5000')
    R['ctl_pista'] = await pg.evaluate("[...document.querySelectorAll('.wiz .hint')].map(e=>e.textContent).join(' | ')")
    R['ok_control_con_cero'] = await pg.locator('.wiz [data-action=wiz-more-zero]').count() == 1 and 'poné 0' in R['ctl_pista']
    R['errores_ctl'] = errs; await ctx.close()
    return R


async def q41(nueva):
    """(w12-03, guion de trabajo-w12/ui1.py) paso 2 con Tarjeta cara y el campo vacío: «Siguiente» (y también Intro en el campo) no avanza y la frase
       «Con ₡N al mes ya empieza a bajar.» queda en una región que el lector de pantalla anuncia (role=alert o aria-live). Al escribir, el aviso se borra."""
    ctx, pg, errs = await nueva(); R = {}
    await wiz_tarjeta_cara(pg)
    VIVO = "[...document.querySelectorAll('[role=alert],[aria-live]')].filter(e=>e.closest('#view')).map(e=>e.textContent.trim()).filter(Boolean)"
    await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 500)
    R['paso_clic'] = await paso(pg); R['vivo_clic'] = await pg.evaluate(VIVO)
    R['ok_clic_anuncia'] = R['paso_clic'] == 2 and any('ya empieza a bajar' in x for x in R['vivo_clic'])
    await pg.fill('#wBudget', '5'); await esperar(pg, 300)
    R['vivo_al_escribir'] = await pg.evaluate(VIVO)
    R['ok_se_borra_al_escribir'] = not any('ya empieza a bajar' in x for x in R['vivo_al_escribir'])
    await pg.fill('#wBudget', ''); await pg.focus('#wBudget'); await pg.keyboard.press('Enter'); await esperar(pg, 500)
    R['paso_intro'] = await paso(pg); R['vivo_intro'] = await pg.evaluate(VIVO)
    R['ok_intro_anuncia'] = R['paso_intro'] == 2 and any('ya empieza a bajar' in x for x in R['vivo_intro'])
    R['ok_no_se_ve_dos_veces'] = await pg.evaluate("(()=>{const e=document.getElementById('wErr');return !e||[...e.childNodes].every(n=>n.nodeType===1&&n.classList.contains('sr'))})()")
    R['errores'] = errs; await ctx.close(); return R


async def q42(nueva):
    """(indep 8, guion de trabajo-revisor/mio.py m8) Tarjeta A 200 000 al 30 % con mínimo 15 000, lo de más vacío, hasta el paso 5; ahí lo que pagás al mes
       queda por debajo de los mínimos (wiz.budget = wizMins() − 1000, a mano: no se encontró un camino con clics). El paso 5 no queda sin texto ni botón."""
    ctx, pg, errs = await nueva(); R = {}
    await wiz_tarjeta_cara(pg, '200000', '30', '15000')
    await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 450)
    for _ in range(4):
        if await pg.locator('.wiz [data-action=wiz-finish]').count(): break
        sel = '.wiz [data-action=wiz-choose]' if await pg.locator('.wiz [data-action=wiz-choose]').count() else '.wiz [data-action=wiz-next]'
        await pg.click(sel); await esperar(pg, 450)
    R['paso'] = await paso(pg)
    await pg.evaluate("wiz.budget=wizMins()-1000;render()"); await esperar(pg, 400)
    R['texto'] = await pg.evaluate("document.querySelector('.wiz').innerText.replace(/\\s+/g,' ')")
    R['botones'] = await pg.evaluate("[...document.querySelectorAll('.wiz [data-action=wiz-finish],.wiz [data-action=wiz-use-need]')].map(b=>b.textContent.trim())")
    R['ok_texto_y_boton'] = R['paso'] == 5 and len(R['botones']) >= 1 and await pg.evaluate("[...document.querySelectorAll('.wiz .result,.wiz .wz-rows,.wiz p.body')].some(e=>e.textContent.trim())")
    if await pg.locator('.wiz [data-action=wiz-use-need]').count():
        await pg.click('.wiz [data-action=wiz-use-need]'); await esperar(pg, 400)
    R['ok_se_puede_terminar'] = await pg.locator('.wiz [data-action=wiz-finish]').count() == 1
    if R['ok_se_puede_terminar']:
        await fin(pg); g = await guardado(pg)
        R['ok_guardado_cubre_minimos'] = g['ok'] is True and g['budget'] >= g['mins']
    R['errores'] = errs; await ctx.close(); return R


CASOS_Q.update({'q40': q40, 'q41': q41, 'q42': q42})


# ---------- revisión de v7.55: Ajustes y paso 2 a la vista (revisor-iphone 1 y 2, a16-01, a16-02) ----------
UA_IPHONE = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1'
IPHONES = {'SE': (375, 667), '14': (390, 844), 'ProMax': (430, 932), 'mini320': (320, 568)}


async def nueva_iphone(nueva, nom, tema='light'):
    W, H = IPHONES[nom]
    return await nueva(W=W, H=H, device_scale_factor=2, is_mobile=True, has_touch=True, user_agent=UA_IPHONE, color_scheme=tema)


async def q43(nueva):
    """(revisor-iphone 1, guion de trabajo-iphone/fila1.py) Ajustes en SE, 14, Pro Max y 320, de día y de noche: de la raya al texto, la primera fila
       («Cómo te llamo») queda igual que las demás (antes 31 px contra 9) y el dibujo no cruza la raya."""
    R = {}
    # v8 · spec 6v8.1 fila 24: Ajustes va en grupos, sin el dibujo de la llave. Se mide lo mismo en cada grupo de solo filas («Tus números» y «Preferencias»):
    # de la raya de arriba del grupo al texto, la primera fila queda igual que las demás; y el dibujo no se ve (antes: no cruzaba la raya).
    # fila 45 (spec 6v8.40): «Tus números» es un bloque de seis casillas (dos columnas desde 360) y «Preferencias» es una pantalla. En el bloque se mide,
    # en cada casilla, de su borde de arriba al texto (la primera igual que las demás); en la pantalla «Preferencias», lo mismo que antes, de la raya al texto.
    J = """()=>{const art=document.querySelector('#view .set-scr .card-art');const o={arte_visible:!!art&&art.getClientRects().length>0&&art.getBoundingClientRect().height>0,grupos:{}};
      o.grupos.num=[...document.querySelectorAll('#view .aj-grupo[data-g=num] .aj-filas > .reac-dato')].filter(x=>x.checkVisibility()).map(x=>Math.round(x.querySelector('.dl').getBoundingClientRect().top-x.getBoundingClientRect().top));
      if(o.grupos.num.length!==6)o.grupos.num=null;
      const d=document.querySelector('#sheet.open .reac-pant[data-g=app] .aj-filas');if(!d){o.grupos.app=null;return o;}const rd=d.getBoundingClientRect();let prev=rd.top+1;
      o.grupos.app=[...d.querySelectorAll(':scope > .door')].map(x=>{const r=x.getBoundingClientRect(),t=x.querySelector('.dl').getBoundingClientRect();const v=Math.round(t.top-prev);prev=r.bottom+1;return v;});
      return o;}"""
    malos = []
    for nom in IPHONES:
        for tema in ('light', 'dark'):
            ctx, pg, errs = await nueva_iphone(nueva, nom, tema)
            await pg.evaluate("S=sample();S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};S.theme='%s';save(true);applyTheme();render();shSettings()" % tema); await esperar(pg, 600)
            await abrir_grupos(pg); await pantalla(pg, 'app'); await esperar(pg, 200)   # fila 45: «Preferencias» se mide en su pantalla
            m = await pg.evaluate(J)
            R[f'{nom}_{tema}'] = m
            g = m['grupos']
            if m['arte_visible'] or any(not g[k] or len(g[k]) < 2 or max(g[k]) - min(g[k]) > 3 if k == 'num' else not g[k] or len(g[k]) < 2 or abs(g[k][0] - g[k][1]) > 3 for k in ('num', 'app')):
                malos.append(f'{nom}_{tema}')
            R['errores_' + nom + tema] = errs; await ctx.close()
    R['malos'] = malos
    R['ok_primera_fila_como_las_demas'] = malos == []
    return R


POCO2 = "S.debts=[{id:'p1',name:'Tarjeta BAC',type:'card',balance:1500000,apr:48,aprUnknown:false,min:40000,due:15,ins:0},{id:'p2',name:'Préstamo Coopenae',type:'loan',balance:300000,apr:24,aprUnknown:false,min:15000,due:5,ins:0}];S.budget=0;"


async def q44(nueva):
    """(revisor-iphone 2, guion de trabajo-iphone/pildora.py) paso 2 con dos deudas cuyos mínimos no bajan la deuda, en SE, 14, Pro Max y 320, de día y de noche:
       al escribir 1000 sale «Con ₡N al mes ya empieza a bajar.»; la píldora «Más abajo» no la tapa (antes, en SE, tapaba el monto)."""
    R = {}
    M = """()=>{const c=document.getElementById('moreCue');const r=c&&!c.hidden&&getComputedStyle(c).visibility!=='hidden'?c.getBoundingClientRect():null;
      return {pildora:r?[Math.round(r.top),Math.round(r.bottom)]:null,tapa:[...document.querySelectorAll('#wBudgetR .brk-note')].filter(e=>{const q=e.getBoundingClientRect();return !!r&&q.width>0&&q.bottom>r.top&&q.top<r.bottom&&q.right>r.left&&q.left<r.right;}).map(e=>e.textContent.trim().slice(0,30)),
        frase:[...document.querySelectorAll('#wBudgetR .brk-note')].map(e=>e.textContent.trim().slice(0,40))};}"""
    malos = []
    for nom in IPHONES:
        for tema in ('light', 'dark'):
            ctx, pg, errs = await nueva_iphone(nueva, nom, tema)
            await pg.evaluate("S=sample();S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,savings:1,progress:1,money:1};S.theme='%s';%s save(true);applyTheme();render();wizOpen();wiz.step=2;wizDir='none';render()" % (tema, POCO2))
            await esperar(pg, 1600)
            await pg.type('#wBudget', '1000', delay=80); await esperar(pg, 1600)
            m = await pg.evaluate(M)
            R[f'{nom}_{tema}'] = m
            if m['tapa'] or not m['frase'] or m['pildora']:   # v7.66.2 · spec 6r.2: la píldora ya no sale (antes solo se pedía que no tapara)
                malos.append(f'{nom}_{tema}')
            R['errores_' + nom + tema] = errs; await ctx.close()
    R['malos'] = malos
    R['ok_pildora_no_tapa_la_frase'] = malos == []
    return R


async def q45(nueva):
    """(a16-01, guion de trabajo-va16/va.py caso1) restaurar un respaldo con «payday»: null y «hours»: null: Ajustes no dice «null»; el día de pago es el que
       la app usa (1) y las horas, «—»."""
    ctx, pg, errs = await nueva(); R = {}
    await inyectar(pg, est_ajustes(name='Ana'))
    d = est_ajustes(name='Ana', payday=None, hours=None)
    ruta = os.path.join(TMP, 'q45-nulos.json'); json.dump(d, open(ruta, 'w'))
    await restaurar(pg, ruta)
    R['S'] = await pg.evaluate("[S.payday,S.hours]")
    await abrir_ajustes(pg)
    R['filas'] = (await filas(pg))[:6]
    R['ok_sin_null'] = not any('null' in f for f in R['filas']) and 'null' not in await pg.evaluate("document.getElementById('view').innerText")   # spec 6l T4d
    R['ok_dia_1_y_horas_raya'] = 'Día de pago 1' in R['filas'] and 'Horas que trabajás a la semana —' in R['filas']
    R['errores'] = errs; await ctx.close(); return R


async def q46(nueva):
    """(a16-02, guion de trabajo-va16/va.py caso2) a 320 y 360: Ajustes › «Lo que te llega al mes» › 1000000000000000000000 (22 cifras) › «Guardar»:
       el rótulo de la fila no queda aplastado (antes 0 px de ancho y una letra por renglón a 320, 33 px a 360) y nada se sale."""
    R = {}
    for W in (320, 360):
        ctx, pg, errs = await nueva(W=W, H=700)
        await inyectar(pg, est_ajustes(name='Ana'))
        await abrir_ajustes(pg)
        await pg.click('#view .set-scr [data-k=sal]'); await esperar(pg, 500)   # spec 6l T4d
        await pg.click('#sheetBody [data-action=ing-edit]'); await esperar(pg, 450)   # v7.66 · spec 6o.2 b
        await pg.fill('#sSal', '1000000000000000000000')
        await pg.click('#sheetBody [data-action=ing-save]'); await esperar(pg, 700)
        # v7.116 · 6bu.6 (Wil, b2-3, 06:22:15Z): el salario va de ₡10,000 a ₡50,000,000; 22 cifras no se guardan y sale `sal_range` en el `toast` (6bu.2 c)
        R[f'sal_{W}'] = await pg.evaluate("()=>{const e=document.getElementById('toast');return [S.salary,e&&e.classList.contains('on')?e.textContent.trim():null]}")
        R[f'ok_{W}_22_cifras_sal_range_y_no_guarda'] = R[f'sal_{W}'] == [1450000, 'Revisá el salario: tiene que ser lo que te entra al mes, por ejemplo 450.000.']
        # v7.116 · 6bu.10: un salario viejo de 22 cifras (de antes o de un archivo) se sigue mostrando como hoy; las filas se miden con ese dato, puesto por código
        await pg.evaluate("closeSheet(true);S.salary=1000000000000000000000;save();render()"); await esperar(pg, 400)   # v7.116: la hoja se cierra sin «Atrás» (con lo escrito, «Atrás» podría preguntar «¿Salir sin guardar?»)
        if not await pg.evaluate("!!document.querySelector('#view .set-scr')"):
            await abrir_ajustes(pg)
        await abrir_grupos(pg)   # v8 fila 24
        m = await pg.evaluate("""()=>{const o=[...document.querySelectorAll('#view .set-scr .door')].filter(b=>b.checkVisibility()).map(b=>{const d=(b.querySelector('.dl')||b).getBoundingClientRect(),r=b.getBoundingClientRect();return [b.innerText.replace(/\s+/g,' ').slice(0,24),Math.round(d.width),Math.round(r.height),b.dataset.k||'']});
          return {filas:o,sw:[document.documentElement.scrollWidth,document.documentElement.clientWidth]}}""")   # spec 6l T4d; fila 45: solo las filas a la vista (las de las tres pantallas quedan escondidas en Ajustes)
        R[f'w{W}'] = m
        R[f'ok_{W}_rotulos_enteros'] = any(f[3] == 'sal' for f in m['filas']) and all(f[1] >= 60 for f in m['filas']) and m['sw'][0] <= m['sw'][1] + 1
        R[f'ok_control_{W}_se_mide_con_22_cifras'] = await pg.evaluate("S.salary===1e21")   # v7.116 · 6bu.10: las filas se midieron con el salario de 22 cifras
        R['errores_' + str(W)] = errs; await ctx.close()
    return R


CASOS_Q.update({'q43': q43, 'q44': q44, 'q45': q45, 'q46': q46})


# ---------- cierre de la revisión de v7.55: lo que hallaron las tres verificaciones de los arreglos (revq/trabajo-rep, trabajo-caza, trabajo-rev2) ----------
async def deshacer(pg):
    """Progreso › «Historial de pagos ›» › «Deshacer el último pago» › «Sí» (clics de verdad).
       v7.111 · spec 6cb: Deshacer ya no está en Progreso: va al final de la hoja «Historial de pagos», con el mismo botón y la misma confirmación."""
    assert await abrir_historial(pg) is not None, 'sin la fila «Historial de pagos» en Progreso'
    await pg.click('#sheet.open [data-action=undo-pay]'); await esperar(pg, 500)
    await pg.click('#confirmYes'); await esperar(pg, 900); await cerrar_hoja(pg)


async def q47(nueva):
    """(caza 1, guion de trabajo-caza/sondas.py s1) bienvenida 100 000 / 20 000; Tarjeta 60 000 desde Deudas → «Faltan de anotar» 40 000 (pago 8 000); «Ya pagué» 40 000 a
       ella (queda en cero y se va); Progreso › «Deshacer el último pago»: vuelve con 40 000 y su pago 8 000, total 100 000 (6e5: el saldo vuelve exacto); recargar no
       lo cambia. Antes se quedaba en 60 000, solo la Tarjeta.
       b: la que se fue ya no tenía nada anotado (Tarjeta 30 000 anotada y quitada: vuelve a ser «Todas mis deudas» 100 000); «Ya pagué» 100 000 a ella y Deshacer:
       vuelve con 100 000 y 20 000."""
    R = {}
    ctx, pg, errs = await nueva()
    await bienvenida(pg, '100000', '20000', '900000')
    await agregar_deuda(pg, 'Tarjeta', '60000', '6000')
    R['a_antes'] = await falta(pg)
    await pagar(pg, await pg.evaluate("(S.debts.find(d=>d.onb===true)||{}).id"), 40000)
    R['a_tras_pagar'] = [await falta(pg), await total_ui(pg)]
    await deshacer(pg)
    R['a_S'] = await deudas_S(pg); R['a_total'] = await total_ui(pg)
    R['ok_a_tras_pagar_se_fue'] = R['a_antes'] == [[FALTA, 40000, 8000]] and R['a_tras_pagar'] == [[], 60000]
    R['ok_a_deshacer_vuelve_40000_pago_8000'] = await falta(pg) == [[FALTA, 40000, 8000]] and R['a_total'] == 100000
    R['ok_a_historial_vacio'] = await historial_ui(pg) == []
    await pg.reload(); await esperar(pg, 700)
    R['ok_a_recarga_igual'] = await deudas_S(pg) == R['a_S']
    R['errores_a'] = errs; await ctx.close()
    ctx, pg, errs = await nueva()
    await bienvenida(pg, '100000', '20000', '900000')
    await agregar_deuda(pg, 'Tarjeta', '30000', '3000')
    await quitar(pg, await did_de(pg, 'Tarjeta'))
    R['b_antes'] = await deudas_S(pg)
    await pagar(pg, await pg.evaluate("(S.debts.find(d=>d.onb===true)||{}).id"), 100000)
    R['b_tras_pagar'] = await deudas_S(pg)
    await deshacer(pg)
    R['b_S'] = await deudas_S(pg); R['b_total'] = await total_ui(pg)
    R['ok_b_deshacer_vuelve_100000'] = R['b_antes'] == [['Todas mis deudas', 100000, 20000]] and R['b_tras_pagar'] == [] and R['b_S'] == [['Todas mis deudas', 100000, 20000]] and R['b_total'] == 100000
    R['errores_b'] = errs; await ctx.close()
    return R


CASOS_Q.update({'q47': q47})


async def q48(nueva):
    """(verificación, «cosas nuevas» 1; guion de trabajo-rep/e23/legacy.py) una deuda tuya guardada sin lo anotado (b0) por una versión anterior (Armá tu plan de
       475c08b, o un teléfono con a74c4c9 o v7.51) cuenta con lo que tenía al anotarla: su saldo de hoy más lo que ya le pagaste (spec 6l Q, arreglos: lo pagado nunca
       vuelve como deuda).
       a: bienvenida 100 000 / 20 000; Tarjeta 300 000 («Faltan de anotar» se va sola); un Préstamo de 50 000 sin b0 (así lo guardaba la versión anterior); «Ya pagué»
          20 000 al Préstamo; Tarjeta › Cambiar › 30 000: vuelve con 100 000 − 30 000 − 50 000 = 20 000 (pago 4 000) y el aviso, total 80 000 (antes 40 000 y 100 000).
       b: datos de antes de K: «Todas mis deudas» 100 000 (pago 50 000) y una Tarjeta sin b0 en 30 000 a la que ya le pagaste 20 000: al abrir, «Faltan de anotar»
          50 000 con pago 25 000 y total 80 000 (antes 70 000 y 100 000)."""
    R = {}
    ctx, pg, errs = await nueva()
    await bienvenida(pg, '100000', '20000', '900000')
    await agregar_deuda(pg, 'Tarjeta', '300000', '15000')
    await pg.evaluate("S.debts.push({id:'pz1',name:'Préstamo',type:'loan',balance:50000,apr:20,min:5000,due:10,ins:0,onb:false});save(true)")   # preparar: como lo guardaba la versión anterior
    await pg.reload(); await esperar(pg, 900)
    R['a_preparado'] = await pg.evaluate("[S.debts.map(d=>[d.name,d.balance,d.b0===undefined?'sin b0':d.b0]),!!S.onbGone]")
    await pagar(pg, 'pz1', 20000)
    R['a_aviso'] = await corregir_saldo(pg, await did_de(pg, 'Tarjeta'), '30000')
    R['a_S'] = await deudas_S(pg); R['a_total'] = await total_ui(pg)
    R['ok_a_preparado'] = R['a_preparado'] == [[['Tarjeta', 300000, 300000], ['Préstamo', 50000, 'sin b0']], True]
    R['ok_a_vuelve_20000_pago_4000'] = await falta(pg) == [[FALTA, 20000, 4000]] and R['a_aviso'] == 'Volvió «Faltan de anotar»: ₡20,000.' and R['a_total'] == 80000
    R['errores_a'] = errs; await ctx.close()
    ctx, pg, errs = await nueva()
    pago = {'id': 'pt1', 'debt': 't1', 'date': HOY, 'total': 20000, 'interest': 0, 'ins': 0}
    await inyectar(pg, estado_viejo([WELCOME(), PROPIA(id='t1', name='Tarjeta', balance=30000, apr=36, min=3000, due=12)], payments=[pago], budget=60000))
    R['b_S'] = await deudas_S(pg); R['b_total'] = await total_ui(pg)
    R['ok_b_faltan_50000_pago_25000'] = R['b_S'] == sorted([[FALTA, 50000, 25000], ['Tarjeta', 30000, 3000]]) and R['b_total'] == 80000
    R['errores_b'] = errs; await ctx.close()
    return R


CASOS_Q.update({'q48': q48})


async def q49(nueva):
    """(verificación, «cosas nuevas» 5) bienvenida 100 000 / 20 000; Tarjeta 60 000 («Faltan de anotar» 40 000) y Préstamo 50 000 (se va sola; lo que se guarda
       para que vuelva lleva el nombre «Faltan de anotar»); Ajustes › Idioma › English; Tarjeta › Cambiar › 10 000: vuelve con 40 000 (pago 8 000) y con el mismo
       nombre, recargues o no antes de cambiar el idioma (el nombre no cambia de idioma, 6l N). Antes, después de recargar volvía como «Still to write down»
       y sin recargar como «Faltan de anotar»: lo guardado de la que se fue se quedaba con el nombre de antes (6l P) y no pasaba al nuevo al abrir."""
    R = {}
    for etq, recargar in (('sin_recargar', False), ('con_recargar', True)):
        ctx, pg, errs = await nueva()
        await bienvenida(pg, '100000', '20000', '900000')
        await agregar_deuda(pg, 'Tarjeta', '60000', '6000')
        await agregar_deuda(pg, 'Préstamo', '50000', '5000', '20', '10', 'loan')
        R[etq + '_se_fue'] = await falta(pg) == []
        if recargar:
            await pg.reload(); await esperar(pg, 800)
        await abrir_ajustes(pg); await fila(pg, 'Idioma')
        await pg.click('#sheetBody [data-action=lang][data-l=en]'); await esperar(pg, 400); await cerrar_hoja(pg)
        R[etq + '_idioma'] = await pg.evaluate("S.lang")
        R[etq + '_aviso'] = await corregir_saldo(pg, await did_de(pg, 'Tarjeta'), '10000')
        R[etq] = await deudas_S(pg)
        R['errores_' + etq] = errs; await ctx.close()
    R['ok_vuelve_40000_pago_8000_en_ingles'] = all(R[e + '_se_fue'] and R[e + '_idioma'] == 'en' and [x[1:] for x in R[e] if x[0] in (FALTA, FALTA_EN)] == [[40000, 8000]] for e in ('sin_recargar', 'con_recargar'))
    R['ok_mismo_nombre_con_y_sin_recargar'] = R['sin_recargar'] == R['con_recargar'] and any(x[0] == FALTA for x in R['con_recargar'])
    return R


CASOS_Q.update({'q49': q49})


async def q50(nueva):
    """(caza 3, guion de trabajo-caza/sondas.py s10) en dólares: bienvenida 1 000 / 100; Ajustes › Más › $; Tarjeta 900 (pago 50) → «Faltan de anotar» 100 (pago 10);
       Armá tu plan con lo de más 5.41: se guardan 65.41. «Revisar mi plan» sin tocar nada: el paso 2 trae 5.41 y lo guardado sigue en 65.41 (spec 6l Q, arreglos:
       pasar sin tocar nada no cambia el plan). b: «Cambiar mi pago» en Deudas y «Guardar» sin tocar el campo tampoco le quita los céntimos (v7.43: se guarda
       solo lo que cambiaste). Antes los dos traían 5 y dejaban 65."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '1000', '100', '900000')
    await abrir_ajustes(pg); await fila(pg, 'Moneda')   # v7.64 · spec 6m.13 b: «Moneda ₡ ›» es una fila de Ajustes y abre su propia hoja con las cinco monedas (ya no está en «Más»)
    await pg.click('#sheetBody [data-action=currency][data-c="$"]'); await esperar(pg, 400); await cerrar_hoja(pg)
    await agregar_deuda(pg, 'Tarjeta', '900', '50', '24', '10')
    R['antes'] = [await pg.evaluate("S.cur"), await deudas_S(pg)]
    await wz_abrir(pg); await wz_listo(pg); await wz_p2(pg, '5.41'); await wz_p3(pg); await wz_p4(pg)
    R['p5_1'] = await leer5(pg); await fin(pg)
    R['budget_1'] = await pg.evaluate("S.budget")
    await wz_abrir(pg); await wz_listo(pg)
    R['campo_paso2'] = await pg.input_value('#wBudget')
    await wz_p2(pg, None); await wz_p3(pg, None); await wz_p4(pg); await fin(pg)
    R['budget_2'] = await pg.evaluate("S.budget")
    R['ok_preparado'] = R['antes'] == ['$', sorted([[FALTA, 100, 10], ['Tarjeta', 900, 50]])] and R['budget_1'] == 65.41
    R['ok_revisar_sin_tocar_igual'] = R['campo_paso2'] == '5.41' and R['budget_2'] == 65.41
    await ir(pg, 'debts'); await pg.click('#view [data-action=budget]'); await esperar(pg, 500)
    R['campo_hoja'] = await pg.input_value('#bAmt')
    await pg.click('#sheetBody [data-action=budget-save]'); await esperar(pg, 600); await cerrar_hoja(pg)
    R['budget_3'] = await pg.evaluate("S.budget")
    R['ok_b_hoja_sin_tocar_igual'] = R['campo_hoja'] == '5.41' and R['budget_3'] == 65.41
    R['errores'] = errs; await ctx.close(); return R


CASOS_Q.update({'q50': q50})


async def q51(nueva):
    """(revisor 5, mutante m10: el error de dedo con cualquier corrección) bienvenida 100 000 / 20 000; Tarjeta 80 000 y Préstamo 40 000 («Faltan de anotar»
       se va sola); Quitar el Préstamo (no vuelve, 6l N 1 b); Tarjeta › Cambiar › 81 000 (sube): tampoco vuelve, sin aviso, total 81 000 (spec 6l Q, arreglos: subir
       un saldo no puede hacer que vuelva a faltar plata). Si el error de dedo mirara cualquier corrección, volvía con 19 000. Es solo una prueba: el código ya lo hace."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '100000', '20000', '900000')
    await agregar_deuda(pg, 'Tarjeta', '80000', '8000')
    await agregar_deuda(pg, 'Préstamo', '40000', '4000', '20', '10', 'loan')
    R['tras_anotar'] = await deudas_S(pg)
    await quitar(pg, await did_de(pg, 'Préstamo'))
    R['tras_quitar'] = [await deudas_S(pg), await total_ui(pg)]
    R['aviso'] = await corregir_saldo(pg, await did_de(pg, 'Tarjeta'), '81000')
    R['S'] = await deudas_S(pg); R['total'] = await total_ui(pg)
    R['ok_preparado'] = R['tras_anotar'] == [['Préstamo', 40000, 4000], ['Tarjeta', 80000, 8000]] and R['tras_quitar'] == [[['Tarjeta', 80000, 8000]], 80000]
    R['ok_subir_no_la_trae'] = R['aviso'] == '' and R['S'] == [['Tarjeta', 81000, 8000]] and R['total'] == 81000
    R['errores'] = errs; await ctx.close(); return R


CASOS_Q.update({'q51': q51})


async def q52(nueva):
    """(revisores 5 y 7, mutante m11: sin la subida de lo que pagás al mes en los pasos 4 y 5) el plan de q23 hasta el paso 5 (₡90,000: pagos 50 000 + lo de más
       40 000); con Armá tu plan abierto llega del otro teléfono un pago de 100 000 para «Faltan de anotar» (lo cambiaron en su hoja; con el respaldo llega con
       applyShared, que es lo que se usa aquí para prepararlo) y los pagos pasan a 125 000, más que lo del borrador. «‹ Atrás» › la sugerida › paso 5: el plan se
       ve con los pagos nuevos más lo de más (₡165,000), con «Empezar mi plan»; nunca «Con ₡0 al mes ya empieza a bajar» ni «Usar ₡0»; se guarda lo que dice.
       Es solo una prueba: el código ya lo hace (renderWiz sube lo del mes a pagos + lo de más)."""
    ctx, pg, errs = await nueva(); R = {}
    await plan_k22(pg, ('1000000', '50000', '500000'), [TARJ_BAC, PREST], '40000')
    await wz_p3(pg); await wz_p4(pg)
    R['p5_antes'] = (await leer5(pg))['total']
    await pg.evaluate("(()=>{const o=shared(),f=o.debts.find(d=>d.onb===true);f.min=100000;f.minFix=true;applyShared(o);save(true);})()")   # preparar: lo que llega del otro teléfono
    await pg.click('.wiz [data-action=wiz-back]'); await esperar(pg, 450)
    R['paso_tras_atras'] = await paso(pg)
    R['eligio'] = await wz_p4(pg)
    R['p5'] = await leer5(pg)
    R['ok_preparado'] = R['p5_antes'] == 90000 and R['paso_tras_atras'] == 4
    R['ok_paso5_con_los_pagos_nuevos'] = R['p5']['paso'] == 5 and R['p5']['total'] == 165000 and R['p5']['mas'] == 40000 and [FALTA, 100000, True] in R['p5']['filas']
    R['ok_sin_cero'] = '₡0 al mes' not in R['p5']['texto'] and 'Usar ₡0' not in R['p5']['texto'] and await pg.locator('.wiz [data-action=wiz-finish]').count() == 1
    if R['ok_sin_cero']:
        await fin(pg); R['guardado'] = await guardado(pg); R.update(cuadra(R['p5'], R['guardado']))
    R['errores'] = errs; await ctx.close(); return R


CASOS_Q.update({'q52': q52})


async def principal():
    resumen = {}; fallos = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)

        async def nueva(W=390, reloj=None, init=None, H=844, **kw):
            ctx = await b.new_context(viewport={'width': W, 'height': H}, locale='es-CR', service_workers='block', **kw)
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
