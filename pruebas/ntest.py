# ntest.py · spec 6l N (Wilmer, 3 oct): casos nuevos de «Lo que falta anotar» (K-1 a, K-2 a), el aviso «ahora cuenta como una deuda tuya» (K-5), los topes de texto
# (nombre 30, deudas y gastos 40, también lo que llega de un archivo o de datos viejos), la sacudida de la cajita y el nombre con emoji o HTML (usa assert).
# Lo de «Lo de más» ahí mismo, el logo y la etiqueta D están en cambiartest.py (c34–c38) y etiquetadtest.py; la pantalla del nombre, en nametest.py y onbtest.py.
# Escritos SOLO desde el spec (sin leer el diff). Cada caso falla con e205009 (la versión anterior) y pasa con 70ac40f.
#
# Uso:   CHROME=/ruta/chrome python ntest.py [carpeta-de-la-app]      (o APP=carpeta; sin nada: ../app)
#        SOLO=n03 python ntest.py     un solo caso (varios: SOLO=n01,n02)
# Convención de resultados: claves «ok_*» deben ser verdaderas; «info_*» solo se imprimen; «errores» deben estar vacíos.
# Los ayudantes (bienvenida, agregar_deuda, total_ui, inyectar, restaurar…) son los de iniciotest.py: se leen de ese archivo (hasta «CASOS = {») para no copiarlos.
import os, sys, json, re, asyncio
V8_ENTRAR = "(async()=>{const q=s=>document.querySelector(s),s=q('#view>section.th');if(!s){q('[data-action=onb-finish]').click();return}const g=s.querySelector('[data-action=th-sig]'),f=c=>new Promise(r=>{const k=()=>c()?r():requestAnimationFrame(k);k()});g.click();g.click();await f(()=>__v8Th().prog>=1);s.querySelector('[data-action=onb-finish]').click();await f(()=>!__v8Th().saliendo&&!q('#view>section.onb-reveal'))})()"  # v8 · spec 6v8.1 fila 29: «Tus horas» en dos páginas; «Siguiente» dos veces (deja la cifra y pasa), «Entrar» y la salida hasta Hoy; sin la v8, el clic de antes
_AQUI = os.path.dirname(os.path.abspath(__file__))
exec(compile(open(os.path.join(_AQUI, 'iniciotest.py'), encoding='utf-8').read().split('\nCASOS = {')[0], os.path.join(_AQUI, 'iniciotest.py'), 'exec'))

SOLO_N = os.environ.get('SOLO')
LARGO = 'Faltan de anotar'   # 6l P (22): antes «Lo que falta anotar»
LARGO_EN = 'Still to write down'


def u16(x):   # largo como lo cuenta JavaScript (unidades UTF-16): un emoji vale 2
    return len(x.encode('utf-16-le')) // 2


def norm(txt):   # el aviso se compara sin importar si las comillas son rectas o curvas
    return re.sub(r'[“”"]', '"', re.sub(r'\s+', ' ', txt or '')).strip()


async def hoja_abierta_y_cerrar(pg):
    await cerrar_hoja(pg)


async def lista_resta(pg):
    """[nombre, saldo, pago] de las deudas que se ven en Deudas, leído de la pantalla (fila de «Tus deudas»)."""
    await ir(pg, 'debts')
    # v7.64 · spec 6m.4 c: la tarjeta del carrusel (nombre en .dcar-n, con su saldo) en vez de la fila; una compra a cuotas sola sigue en su fila
    return await pg.evaluate("""[...document.querySelectorAll('#view [data-action=dhist]')].filter(e=>e.querySelector('.name,.dcar-n')).map(e=>({n:(e.querySelector('.dcar-n')||e.querySelector('.name').childNodes[0]).textContent.trim(),
      t:e.innerText.replace(/\\s+/g,' ').trim()}))""")


async def pagos_del_plan(pg):
    """Las filas «Cuánto va a cada deuda este mes» de Deudas y la línea «Suman ₡N»."""
    await ir(pg, 'debts')
    # v8 (spec 6v8.1 fila 31): con «El camino a casa» el bloque «Cuánto va a cada deuda este mes» y su nota «Suman…» salen (escondidos con .rc-fuera);
    # lo que va a cada deuda se ve en la línea «Este mes ₡N» de cada parada: «suman» es la suma de esas cifras visibles. Sin camino, como antes
    return await pg.evaluate("""(()=>{const v=document.getElementById('view').innerText.replace(/\\s+/g,' ');
      const rc=document.querySelector('#view .rc-ruta');
      if(rc){const xs=[...rc.querySelectorAll('.rc-este-mes strong')].filter(e=>e.getClientRects().length).map(e=>e.textContent.replace(/\\D/g,''));
        return {suman:xs.length?xs.reduce((a,b)=>a+(+b),0):null,texto:'camino: '+[...rc.querySelectorAll('.rc-este-mes')].filter(e=>e.getClientRects().length).map(e=>e.textContent.replace(/\\s+/g,' ').trim()).join(' | ')}}
      const m=v.match(/Suman ₡([\\d,]+)/);return {suman:m?+m[1].replace(/,/g,''):null,texto:v.slice(v.indexOf('CUÁNTO VA A CADA DEUDA'),v.indexOf('CUÁNTO VA A CADA DEUDA')+260)}})()""")


# ------------------------------------------------------------------------------------------------------------------------------
async def n01(nueva):
    """(K-1 a, K-2 a) 100 000 con pago de 20 000: anotar una deuda de 50 000 deja «Lo que falta anotar» con 50 000 y pago de 10 000 (la mitad); el total sigue en 100 000;
       anotar otra de 50 000 la hace desaparecer."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '100000', '20000', '900000')
    e = await estado(pg)
    R['ok_inicio'] = [[d['name'], d['balance'], d['min']] for d in e['S']['debts']] == [['Todas mis deudas', 100000, 20000]] and e['S']['budget'] == 20000
    await agregar_deuda(pg, 'Tarjeta A', '50000', '10000', '30', '5', 'card')
    e = await estado(pg)
    R['tras_1ra'] = [[d['name'], d['balance'], d['min']] for d in e['S']['debts']]
    R['ok_resta_50000_pago_10000'] = sorted(R['tras_1ra']) == sorted([[LARGO, 50000, 10000], ['Tarjeta A', 50000, 10000]])
    R['total_ui'] = await total_ui(pg)
    R['ok_total_sigue_100000'] = R['total_ui'] == 100000
    R['cuenta_ui'] = await cuenta_ui(pg)
    R['ok_en_2_deudas'] = R['cuenta_ui'] == 'En 2 deudas.'
    lista = await lista_resta(pg)
    R['lista'] = [x['t'] for x in lista]
    fila = [x['t'] for x in lista if x['n'] == LARGO]
    R['ok_fila_en_deudas_con_50000'] = len(fila) == 1 and '₡50,000' in fila[0]
    pl = await pagos_del_plan(pg)
    R['plan'] = pl
    R['ok_plan_suma_20000'] = pl['suman'] == 20000 and (await plan_ui(pg)) == 20000      # 10 000 + 10 000 = el pago del mes de la bienvenida
    await ir(pg, 'today'); await esperar(pg, 2300)
    hc = await pg.evaluate("(document.getElementById('hoursCard')||{}).innerText||''")
    R['ok_hoy_19_horas'] = bool(re.search(r'\b19 h\b', hc)) and not re.search(r'\b38 h\b', hc)     # 100 000 ÷ (900 000 ÷ 173) = 19,2: no baja ni se duplica
    R['ok_hoy_sin_nan'] = not re.search(r'NaN|undefined|Infinity', await hoy_texto(pg))
    await pg.reload(); await esperar(pg, 800)
    R['ok_recarga_igual'] = await nombres_ui(pg) == sorted([LARGO, 'Tarjeta A']) and await total_ui(pg) == 100000
    await agregar_deuda(pg, 'Préstamo B', '50000', '10000', '20', '20', 'loan')
    e = await estado(pg)
    R['tras_2da'] = nombres(e['S'])
    R['ok_desaparece'] = R['tras_2da'] == ['Préstamo B', 'Tarjeta A'] and await nombres_ui(pg) == ['Préstamo B', 'Tarjeta A']
    R['ok_total_100000'] = await total_ui(pg) == 100000
    R['ok_pago_20000'] = e['S']['budget'] == 20000 and (await pagos_del_plan(pg))['suman'] == 20000
    await pg.reload(); await esperar(pg, 800)
    R['ok_recarga_sigue_sin_ella'] = await nombres_ui(pg) == ['Préstamo B', 'Tarjeta A']
    R['errores'] = errs; await ctx.close(); return R


async def n02(nueva):
    """(K-1 a, K-2 a) con un «Ya pagué» de 20 000 antes: la bienvenida queda con el saldo que le dejó el pago (el pago ya trae intereses); al anotar 50 000 faltan
       saldo − 50 000 y su pago baja en la misma proporción (20 000 × falta ÷ saldo); anotar otros 50 000 la hace desaparecer."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '100000', '20000', '900000')
    await ir(pg, 'today')
    await pg.click('#view [data-action=pay]'); await esperar(pg, 500)
    await pg.evaluate("document.querySelectorAll('#sheet details').forEach(x=>x.open=true)"); await pg.fill('#pInt', '0')   # v7.59 (U2): «Intereses incluidos» trae el interés del mes (₡1,667 al 20 %); aquí los ₡20,000 van enteros a capital, como cuando se escribió la prueba
    await pg.click('[data-action=pay-confirm]'); await esperar(pg, 1500)
    await cerrar_hoja(pg)
    e = await estado(pg)
    saldo = e['S']['debts'][0]['balance']
    pago = e['S']['payments'][0]
    R['saldo_tras_pago'] = saldo; R['pago'] = [pago['total'], pago['interest']]
    R['ok_precondicion'] = len(e['S']['payments']) == 1 and pago['total'] == 20000 and 80000 <= saldo < 100000
    await agregar_deuda(pg, 'Tarjeta A', '50000', '10000', '30', '5', 'card')
    e = await estado(pg)
    resta = [d for d in e['S']['debts'] if d['name'] == LARGO]
    falta = round(saldo - 50000, 2)
    esperado_pago = round(20000 * falta / saldo, 2)                        # la misma proporción que su saldo (fórmula escrita aquí, no tomada de la app)
    R['resta'] = [[d['balance'], d['min']] for d in resta]; R['esperado'] = [falta, esperado_pago]
    R['ok_resta_saldo_menos_50000'] = len(resta) == 1 and abs(resta[0]['balance'] - falta) < 0.011
    R['ok_pago_en_proporcion'] = len(resta) == 1 and abs(resta[0]['min'] - esperado_pago) < 0.011
    R['total_ui'] = await total_ui(pg)
    R['ok_total_no_baja'] = R['total_ui'] == round(saldo)                  # lo que se debía después del pago, repartido: no baja ni sube
    R['historial'] = await historial_ui(pg)
    R['ok_pago_sigue_en_historial'] = len(R['historial']) == 1 and R['historial'][0][1] == 20000 - round(pago['interest'])
    await agregar_deuda(pg, 'Préstamo B', '50000', '10000', '20', '20', 'loan')
    e = await estado(pg)
    R['tras_2da'] = nombres(e['S'])
    R['ok_desaparece_con_la_2da'] = R['tras_2da'] == ['Préstamo B', 'Tarjeta A']
    R['historial_final'] = await historial_ui(pg)
    R['ok_pago_no_se_pierde'] = len(e['S']['payments']) == 1 and len(R['historial_final']) == 1
    R['errores'] = errs; await ctx.close(); return R


async def n03(nueva):
    """(K-1 a) «alcanza justo» o «pasa»: una sola deuda de 100 000 o de 150 000 la hace desaparecer de una vez; una de 99 999 deja ₡1 (se informa);
       en inglés se llama «Still to write down»; terminar Armá tu plan («Ya anoté todas») la quita como antes."""
    R = {}
    for clave, monto, esperado in (('justo', '100000', ['X']), ('pasa', '150000', ['X'])):
        ctx, pg, errs = await nueva()
        await bienvenida(pg, '100000', '20000', '900000')
        await agregar_deuda(pg, 'X', monto, '10000', '30', '5', 'card')
        R[f'{clave}_ui'] = await nombres_ui(pg)
        R[f'ok_{clave}_desaparece'] = R[f'{clave}_ui'] == esperado
        R[f'{clave}_total'] = await total_ui(pg)
        R[f'ok_{clave}_total'] = R[f'{clave}_total'] == int(monto)
        R[f'errores_{clave}'] = errs; await ctx.close()
    ctx, pg, errs = await nueva()
    await bienvenida(pg, '100000', '20000', '900000')
    await agregar_deuda(pg, 'X', '99999', '10000', '30', '5', 'card')
    e = await estado(pg)
    R['info_99999'] = [[d['name'], d['balance'], d['min']] for d in e['S']['debts']]
    R['ok_99999_total_100000'] = await total_ui(pg) == 100000
    R['errores_99999'] = errs; await ctx.close()
    # inglés
    ctx, pg, errs = await nueva()
    await pg.click('#langPill'); await esperar(pg, 400)
    await bienvenida(pg, '100000', '20000', '900000')
    await agregar_deuda(pg, 'Card A', '50000', '10000', '30', '5', 'card')
    R['en_ui'] = await nombres_ui(pg)
    R['ok_en_nombre'] = R['en_ui'] == sorted([LARGO_EN, 'Card A'])
    R['ok_en_sin_espanol'] = 'Faltan de anotar' not in await pg.evaluate("document.body.innerText")
    R['errores_en'] = errs; await ctx.close()
    # terminar Armá tu plan: 22 (spec 6l O y P, opción b) — si todavía falta plata, «Faltan de anotar» se queda (antes se quitaba)
    ctx, pg, errs = await nueva()
    await bienvenida(pg, '100000', '20000', '900000')
    await agregar_deuda(pg, 'Tarjeta A', '50000', '10000', '30', '5', 'card')
    R['ok_antes_de_armar_esta'] = LARGO in await nombres_ui(pg)
    await ir(pg, 'debts'); await pg.click('#view [data-action=wiz-open]'); await esperar(pg, 500)
    R['wiz_termino'] = await terminar_wiz(pg)
    e = await estado(pg)
    R['armar_nombres'] = nombres(e['S'])
    R['ok_armar_la_deja_con_lo_que_falta'] = R['wiz_termino'] and R['armar_nombres'] == sorted([LARGO, 'Tarjeta A']) and [x['balance'] for x in e['S']['debts'] if x['name'] == LARGO] == [50000] and e['S']['planDone'] is True
    R['errores_armar'] = errs; await ctx.close()
    R['errores'] = []
    return R


async def n04(nueva):
    """(K-5) el aviso «Listo: ahora «{nombre}» cuenta como una deuda tuya.»: sale al cambiarle el nombre o el saldo a «Todas mis deudas» en su hoja (ES y EN, también con HTML
       en el nombre, como texto); no sale al guardar sin cambios ni al cambiarle otra cosa; no sale con una deuda que no es la de la bienvenida."""
    R = {}
    async def toast(pg):
        return norm(await pg.evaluate("(()=>{const e=document.getElementById('toast');return e&&e.classList.contains('on')?e.textContent:''})()"))
    async def editar(pg, **kw):
        await ir(pg, 'debts')
        await pg.click('#view [data-action=dhist]'); await esperar(pg, 500)
        await pg.click('#sheet [data-action=edit]'); await esperar(pg, 500)
        for k, v in kw.items():
            await pg.fill({'nombre': '#dName', 'saldo': '#dBal', 'tasa': '#dApr'}[k], v)
        await pg.click('[data-action=debt-save]'); await esperar(pg, 500)
        t = await toast(pg)
        await cerrar_hoja(pg)
        return t
    casos = (('nombre', {'nombre': 'Mi hipoteca'}, 'Listo: ahora «Mi hipoteca» cuenta como una deuda tuya.', 'es'),
             ('saldo', {'saldo': '90000'}, 'Listo: ahora «Todas mis deudas» cuenta como una deuda tuya.', 'es'),
             ('html', {'nombre': '<b>Mi</b> casa'}, 'Listo: ahora «<b>Mi</b> casa» cuenta como una deuda tuya.', 'es'),
             ('en_nombre', {'nombre': 'My house'}, 'Done: "My house" now counts as one of your debts.', 'en'),
             ('en_saldo', {'saldo': '90000'}, 'Done: "All my debts" now counts as one of your debts.', 'en'))
    for clave, kw, texto, lang in casos:
        ctx, pg, errs = await nueva()
        if lang == 'en':
            await pg.click('#langPill'); await esperar(pg, 400)
        await bienvenida(pg, '100000', '20000', '900000')
        t = await editar(pg, **kw)
        R[f'{clave}_aviso'] = t
        R[f'ok_{clave}_aviso'] = t == norm(texto)
        R[f'ok_{clave}_sin_html'] = await pg.evaluate("!document.querySelector('#toast b')")
        R[f'errores_{clave}'] = errs; await ctx.close()
    # sin cambios y solo la tasa: no sale el aviso (el spec lo pide para el nombre o el saldo)
    ctx, pg, errs = await nueva()
    await bienvenida(pg, '100000', '20000', '900000')
    R['ok_sin_cambios_sin_aviso'] = await editar(pg) == ''
    R['info_solo_tasa_aviso'] = await editar(pg, tasa='24')
    R['ok_sigue_siendo_la_de_la_bienvenida'] = (await estado(pg))['S']['debts'][0].get('onb') is True
    R['errores_sin'] = errs; await ctx.close()
    # una deuda propia editada: nunca avisa
    ctx, pg, errs = await nueva()
    await bienvenida(pg, '100000', '20000', '900000')
    await agregar_deuda(pg, 'Tarjeta A', '50000', '10000', '30', '5', 'card')
    await hoja_deuda(pg, next(d['id'] for d in (await estado(pg))['S']['debts'] if d['name'] == 'Tarjeta A'))
    await pg.fill('#dBal', '45000'); await pg.click('[data-action=debt-save]'); await esperar(pg, 500)
    R['ok_propia_sin_aviso'] = await toast(pg) == ''
    await cerrar_hoja(pg)
    R['errores_propia'] = errs; await ctx.close()
    R['errores'] = []
    return R


async def n05(nueva):
    """(K-1 a) cuando le cambiás el nombre o el saldo, «Lo que falta anotar» (ya partida en dos) pasa a ser tuya: conserva lo que tenía (no se parte ni se va) al anotar otra deuda."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '100000', '20000', '900000')
    await agregar_deuda(pg, 'Tarjeta A', '50000', '10000', '30', '5', 'card')
    await ir(pg, 'debts')
    # v7.114 · spec 6bq.5b 1 (M1): «Tus deudas» es solo la lista: la hoja de la deuda se abre desde su fila de #dList (antes, desde su tarjeta del carrusel, '.dcar-card')
    assert await pg.locator('#view .dcar-card').count() == 0 and await pg.locator(f'#view #dList .row-btn:has(.name:has-text("{LARGO}"))').count() == 1
    await pg.click(f'#view #dList .row-btn:has(.name:has-text("{LARGO}"))'); await esperar(pg, 500)
    await pg.click('#sheet [data-action=edit]'); await esperar(pg, 500)
    await pg.fill('#dName', 'Lo del carro'); await pg.click('[data-action=debt-save]'); await esperar(pg, 600); await cerrar_hoja(pg)
    e = await estado(pg)
    R['tras_renombrar'] = [[d['name'], d['balance'], d['min'], d.get('onb')] for d in e['S']['debts']]
    R['ok_renombrada_conserva'] = sorted(x[:3] for x in R['tras_renombrar']) == sorted([['Lo del carro', 50000, 10000], ['Tarjeta A', 50000, 10000]])
    await agregar_deuda(pg, 'Préstamo B', '30000', '3000', '20', '20', 'loan')
    e = await estado(pg)
    R['tras_otra'] = [[d['name'], d['balance']] for d in e['S']['debts']]
    R['ok_no_se_parte_ni_se_va'] = sorted(R['tras_otra']) == sorted([['Lo del carro', 50000], ['Tarjeta A', 50000], ['Préstamo B', 30000]])
    R['ok_total_130000'] = await total_ui(pg) == 130000
    await pg.reload(); await esperar(pg, 800)
    R['ok_recarga_igual'] = await nombres_ui(pg) == ['Lo del carro', 'Préstamo B', 'Tarjeta A'] and await total_ui(pg) == 130000
    R['errores'] = errs; await ctx.close(); return R


async def n10(nueva):
    """(K-1 a, K-2 a) corregir el saldo de lo ya anotado en su hoja mueve «Lo que falta anotar» (100 000 − lo anotado) y su pago (20 000 × falta ÷ 100 000); al llegar a 100 000 desaparece.
       Quitar lo anotado: se informa qué pasa (el spec no lo dice)."""
    ctx, pg, errs = await nueva(); R = {}
    await bienvenida(pg, '100000', '20000', '900000')
    await agregar_deuda(pg, 'Tarjeta A', '50000', '10000', '30', '5', 'card')
    ida = await pg.evaluate("S.debts.find(d=>d.name==='Tarjeta A').id")
    async def poner(saldo):
        await hoja_deuda(pg, ida); await pg.fill('#dBal', saldo); await pg.click('[data-action=debt-save]'); await esperar(pg, 700); await cerrar_hoja(pg)
        e = await estado(pg)
        return [[d['name'], d['balance'], d['min']] for d in e['S']['debts'] if d['name'] != 'Tarjeta A'], await total_ui(pg)
    r, tot = await poner('60000')
    R['a_60000'] = [r, tot]
    R['ok_60000_falta_40000_pago_8000_total_100000'] = r == [[LARGO, 40000, 8000]] and tot == 100000
    r, tot = await poner('10000')
    R['a_10000'] = [r, tot]
    R['ok_10000_falta_90000_pago_18000_total_100000'] = r == [[LARGO, 90000, 18000]] and tot == 100000
    r, tot = await poner('100000')
    R['a_100000'] = [r, tot]
    R['ok_100000_desaparece'] = r == [] and tot == 100000
    # quitar lo anotado (otra corrida, desde 50 000)
    await pg.reload(); await esperar(pg, 600)
    await ctx.close()
    ctx, pg, errs2 = await nueva()
    await bienvenida(pg, '100000', '20000', '900000')
    await agregar_deuda(pg, 'Tarjeta A', '50000', '10000', '30', '5', 'card')
    ida = await pg.evaluate("S.debts.find(d=>d.name==='Tarjeta A').id")
    await hoja_deuda(pg, ida)
    await pg.click('[data-action=debt-remove]'); await esperar(pg, 500)
    if await pg.locator('#confirmYes').count() and await pg.locator('#confirmYes').is_visible():
        await pg.click('#confirmYes'); await esperar(pg, 700)
    await cerrar_hoja(pg)
    e = await estado(pg)
    R['info_quitar_lo_anotado'] = {'deudas': [[d['name'], d['balance'], d['min']] for d in e['S']['debts']], 'total': await total_ui(pg)}
    R['errores'] = errs + errs2; await ctx.close(); return R


# ------------------------------------------------------------------------------------------------------------------------------
# Topes de texto (nombre 30, deudas y gastos del año 40) y la sacudida de la cajita
OBS = """(id)=>{const f=document.getElementById(id);window.__sh={n:0,anim:[]};new MutationObserver(()=>{if(f.classList.contains('shake')){window.__sh.n++;window.__sh.anim.push(getComputedStyle(f).animationName)}}).observe(f,{attributes:true,attributeFilter:['class']});}"""


async def tecleado(pg, id, texto):
    await pg.click('#' + id); await pg.evaluate("(id)=>{document.getElementById(id).value=''}", id)
    await pg.keyboard.type(texto, delay=5)


async def n06(nueva):
    """(topes) escribiendo letra por letra: el nombre (bienvenida, Ajustes) corta en 30 y la cajita se sacude en la letra 31 (no antes); el nombre de una deuda (hoja, Armá tu plan)
       y de un gasto del año cortan en 40. Pegado (el campo recibe 60 letras de una vez): al guardar queda en 30 o en 40."""
    R = {}
    ctx, pg, errs = await nueva()
    # bienvenida: nombre
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 400)
    R['hay_pantalla_nombre'] = await pg.locator('#onbName').count()
    if R['hay_pantalla_nombre']:
        await pg.evaluate(OBS, 'onbName')
        await tecleado(pg, 'onbName', 'N' * 30)
        R['n30'] = await pg.evaluate("[document.getElementById('onbName').value.length, __sh.n]")
        R['ok_bienvenida_30_sin_sacudida'] = R['n30'] == [30, 0]
        await pg.keyboard.type('Z', delay=5); await esperar(pg, 100)
        R['n31'] = await pg.evaluate("[document.getElementById('onbName').value.length, __sh.n, __sh.anim[0]]")
        R['ok_bienvenida_31_corta_y_sacude'] = R['n31'][0] == 30 and R['n31'][1] >= 1 and R['n31'][2] == 'hcShake'
        # pegado: el campo recibe 60 de una vez y «Siguiente» guarda 30
        await pg.fill('#onbName', 'P' * 60); await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 400)
        R['ok_bienvenida_pegado_30'] = await pg.evaluate("onbData.name.length") == 30
        await pg.click('[data-action=onb-back]'); await esperar(pg, 400)
    else:
        R['ok_bienvenida_30_sin_sacudida'] = False; R['ok_bienvenida_31_corta_y_sacude'] = False; R['ok_bienvenida_pegado_30'] = False   # sin pantalla del nombre no hay dónde probar
        await pg.click('[data-action=onb-next]') if False else None
    await pg.evaluate("onbData.name='';onbStep=2;render()") if not R['hay_pantalla_nombre'] else None
    if R['hay_pantalla_nombre']:
        await pg.fill('#onbName', ''); await pg.click('[data-action=onb-skip]'); await esperar(pg, 400)
    for v in ('100000', '20000', '900000'):
        await pg.fill('#onbIn', v); await pg.select_option('#onbDay', '15') if await pg.locator('#onbDay').count() else None; await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)
    await pg.click('[data-action=onb-h-skip]'); await esperar(pg, 350)   # v7.66 · spec 6o.3 (U6): la pregunta de horas; «No sé» = 40 h (173 al mes, como antes)
    if await pg.evaluate("onbStep===5"): await pg.click('[data-action=onb-h-skip]'); await esperar(pg, 350)   # U6 5d: con el aviso «por hora», «No sé» otra vez pasa
    await pg.evaluate(V8_ENTRAR); await esperar(pg, 500)
    sk = pg.locator('#tourSkip')
    if await sk.count() and await sk.first.is_visible():
        await sk.first.click(); await esperar(pg, 400)
    await pg.evaluate("S.tips={debts:true,money:true,progress:true};save(true)")
    # Ajustes: nombre
    await pg.click('header [data-action=settings]'); await esperar(pg, 450)
    await pg.evaluate("(()=>{if(document.documentElement.dataset.reac!=='numeros-a-la-vista')throw new Error('Ajustes sin «Tus números a la vista» (fila 45, 6v8.40)')})()"); await pg.click('#view .door[data-k=name]'); await esperar(pg, 450)   # 16a (6l Q): «Cómo te llamo» abre su hoja chica
    await pg.evaluate(OBS, 'sName')
    await tecleado(pg, 'sName', 'S' * 30)
    R['ajustes_30'] = await pg.evaluate("[document.getElementById('sName').value.length, __sh.n]")
    await pg.keyboard.type('Z', delay=5); await esperar(pg, 100)
    R['ajustes_31'] = await pg.evaluate("[document.getElementById('sName').value.length, __sh.n]")
    R['ok_ajustes_30_y_sacude_en_la_31'] = R['ajustes_30'] == [30, 0] and R['ajustes_31'][0] == 30 and R['ajustes_31'][1] >= 1
    await pg.fill('#sName', 'Q' * 60); await pg.click('[data-action=set-save]'); await esperar(pg, 500)
    R['ok_ajustes_pegado_30'] = await pg.evaluate("S.name.length") == 30
    await cerrar_hoja(pg)
    # hoja de deuda
    await ir(pg, 'debts')
    await pg.click('#view [data-action=edit]'); await esperar(pg, 500)
    await pg.evaluate(OBS, 'dName')
    await tecleado(pg, 'dName', 'D' * 40)
    R['deuda_40'] = await pg.evaluate("[document.getElementById('dName').value.length, __sh.n]")
    await pg.keyboard.type('Z', delay=5); await esperar(pg, 100)
    R['deuda_41'] = await pg.evaluate("[document.getElementById('dName').value.length, __sh.n]")
    R['ok_deuda_40_y_sacude_en_la_41'] = R['deuda_40'] == [40, 0] and R['deuda_41'][0] == 40 and R['deuda_41'][1] >= 1
    await pg.fill('#dName', 'T' * 60); await pg.fill('#dBal', '40000'); await pg.fill('#dApr', '30'); await pg.fill('#dMin', '5000'); await pg.select_option('#dDue', '10')
    await pg.click('[data-action=debt-save]'); await esperar(pg, 650); await cerrar_hoja(pg)
    nombres_g = [d['name'] for d in (await estado(pg))['S']['debts']]
    R['deudas_guardadas'] = [len(n) for n in nombres_g]
    R['ok_deuda_pegada_40'] = 'T' * 40 in nombres_g and not any(len(n) > 40 for n in nombres_g)
    # Armá tu plan
    await ir(pg, 'debts'); await pg.click('#view [data-action=wiz-open]'); await esperar(pg, 500)
    await pg.click('#view [data-action=wiz-next]'); await esperar(pg, 400)
    await pg.evaluate(OBS, 'wName')
    await tecleado(pg, 'wName', 'W' * 40)
    R['wiz_40'] = await pg.evaluate("[document.getElementById('wName').value.length, __sh.n]")
    await pg.keyboard.type('Z', delay=5); await esperar(pg, 100)
    R['wiz_41'] = await pg.evaluate("[document.getElementById('wName').value.length, __sh.n]")
    R['ok_wiz_40_y_sacude_en_la_41'] = R['wiz_40'] == [40, 0] and R['wiz_41'][0] == 40 and R['wiz_41'][1] >= 1
    await pg.fill('#wName', 'V' * 60); await pg.fill('#wBal', '30000'); await pg.fill('#wApr', '25'); await pg.fill('#wMin', '3000'); await pg.select_option('#wDue', '8')
    await pg.click('#view [data-action=wiz-add]'); await esperar(pg, 450)
    wd = await pg.evaluate("wiz.debts.map(d=>d.name.length)")
    R['wiz_guardadas'] = wd
    R['ok_wiz_pegado_40'] = max(wd) <= 40 and 40 in wd
    await pg.evaluate("closeWiz&&closeWiz()") if False else None
    R['errores'] = errs; await ctx.close()
    # gasto del año
    ctx, pg, errs = await nueva()
    await bienvenida(pg, '100000', '20000', '900000')
    await ir(pg, 'savings')
    await pg.evaluate("shYearly('')"); await esperar(pg, 500)
    R['hay_gasto_del_ano'] = await pg.locator('#yName').count()
    await pg.evaluate(OBS, 'yName')
    await tecleado(pg, 'yName', 'Y' * 40)
    R['gasto_40'] = await pg.evaluate("[document.getElementById('yName').value.length, __sh.n]")
    await pg.keyboard.type('Z', delay=5); await esperar(pg, 100)
    R['gasto_41'] = await pg.evaluate("[document.getElementById('yName').value.length, __sh.n]")
    R['ok_gasto_40_y_sacude_en_la_41'] = R['gasto_40'] == [40, 0] and R['gasto_41'][0] == 40 and R['gasto_41'][1] >= 1
    await pg.fill('#yName', 'G' * 60); await pg.fill('#yAmt', '120000') if await pg.locator('#yAmt').count() else None
    R['info_campos_gasto'] = await pg.evaluate("[...document.querySelectorAll('#sheet input,#sheet select')].map(e=>e.id)")
    await pg.click('[data-action=yearly-save]'); await esperar(pg, 600)
    y = await pg.evaluate("S.yearly.map(x=>x.name.length)")
    R['gastos_guardados'] = y
    R['ok_gasto_pegado_40'] = len(y) == 1 and y[0] == 40
    R['errores_gasto'] = errs; await ctx.close()
    R['errores'] = []
    return R


async def n07(nueva):
    """(topes, sin movimiento) con «reducir movimiento» el nombre y las deudas cortan igual (30 y 40) pero la cajita no se sacude: la animación del campo es «none»."""
    R = {}
    ctx, pg, errs = await nueva(reduced_motion='reduce')
    R['reduce'] = await pg.evaluate("matchMedia('(prefers-reduced-motion: reduce)').matches")
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 400)
    R['hay_pantalla_nombre'] = await pg.locator('#onbName').count()
    if R['hay_pantalla_nombre']:
        await pg.evaluate(OBS, 'onbName')
        await tecleado(pg, 'onbName', 'N' * 30)
        await pg.keyboard.type('Z', delay=5); await esperar(pg, 400)
        R['nombre'] = await pg.evaluate("[document.getElementById('onbName').value.length, __sh.n, __sh.anim, document.getElementById('onbName').getAnimations().length, getComputedStyle(document.getElementById('onbName')).animationName]")
        R['ok_nombre_corta_30'] = R['nombre'][0] == 30
        R['ok_nombre_sin_sacudida'] = R['nombre'][3] == 0 and all(a == 'none' for a in R['nombre'][2]) and R['nombre'][4] == 'none'
        await pg.fill('#onbName', ''); await pg.click('[data-action=onb-skip]'); await esperar(pg, 400)
    else:
        R['ok_nombre_corta_30'] = False; R['ok_nombre_sin_sacudida'] = False
    for v in ('100000', '20000', '900000'):
        await pg.fill('#onbIn', v); await pg.select_option('#onbDay', '15') if await pg.locator('#onbDay').count() else None; await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)
    await pg.click('[data-action=onb-h-skip]'); await esperar(pg, 350)   # v7.66 · spec 6o.3 (U6): la pregunta de horas; «No sé» = 40 h (173 al mes, como antes)
    if await pg.evaluate("onbStep===5"): await pg.click('[data-action=onb-h-skip]'); await esperar(pg, 350)   # U6 5d: con el aviso «por hora», «No sé» otra vez pasa
    await pg.evaluate(V8_ENTRAR); await esperar(pg, 500)
    sk = pg.locator('#tourSkip')
    if await sk.count() and await sk.first.is_visible():
        await sk.first.click(); await esperar(pg, 400)
    await pg.evaluate("S.tips={debts:true,money:true,progress:true};save(true)")
    await ir(pg, 'debts')
    await pg.click('#view [data-action=edit]'); await esperar(pg, 500)
    await pg.evaluate(OBS, 'dName')
    await tecleado(pg, 'dName', 'D' * 40)
    await pg.keyboard.type('Z', delay=5); await esperar(pg, 400)
    R['deuda'] = await pg.evaluate("[document.getElementById('dName').value.length, __sh.n, __sh.anim, document.getElementById('dName').getAnimations().length, getComputedStyle(document.getElementById('dName')).animationName]")
    R['ok_deuda_corta_40'] = R['deuda'][0] == 40
    R['ok_deuda_sin_sacudida'] = R['deuda'][3] == 0 and all(a == 'none' for a in R['deuda'][2]) and R['deuda'][4] == 'none'
    R['errores'] = errs; await ctx.close()
    # control: sin «reducir movimiento» la misma cajita sí tiene animación (la prueba puede fallar)
    ctx, pg, errs = await nueva()
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 400)
    if await pg.locator('#onbName').count():
        await pg.evaluate(OBS, 'onbName'); await tecleado(pg, 'onbName', 'N' * 30); await pg.keyboard.type('Z', delay=5)
        R['control_con_movimiento'] = await pg.evaluate("__sh.anim")
        R['ok_control_se_sacude'] = 'hcShake' in R['control_con_movimiento']
    else:
        R['ok_control_se_sacude'] = False
    await ctx.close()
    return R


EMOJI_CORTE = 'a' * 39 + '😀' + 'zzz'      # el emoji queda justo en el corte de 40 (UTF-16: 39 + 2 unidades); cortar por la mitad deja una unidad suelta
EMOJI_NOMBRE = 'n' * 29 + '😀' + 'zz'      # lo mismo para el nombre, con el corte en 30


def suelto_js():
    return """(s)=>{for(let i=0;i<s.length;i++){const c=s.charCodeAt(i);if(c>=0xD800&&c<=0xDBFF){const d=s.charCodeAt(i+1);if(!(d>=0xDC00&&d<=0xDFFF))return true;i++;}else if(c>=0xDC00&&c<=0xDFFF)return true;}return false}"""


async def n08(nueva):
    """(topes, lo que llega) un archivo de respaldo y datos viejos de localStorage con nombres larguísimos: al abrir o restaurar, el nombre queda en 30 y los de deudas y gastos del año
       en 40; un emoji en el corte no queda partido (sin unidad suelta); lo que viene bien (con emoji y con HTML) se conserva igual."""
    R = {}
    largo = 'L' * 100
    raro = '<b>Ana</b> 🌴🙂'                     # 14 unidades: cabe en 30
    est = estado_viejo([PROPIA(id='m1', name=largo), PROPIA(id='m2', name=EMOJI_CORTE, balance=20000), PROPIA(id='m3', name='<i>Casa</i> 🏠 y más', balance=10000)], budget=60000)
    est['name'] = EMOJI_NOMBRE; est['nameAsked'] = True
    est['yearly'] = [{'id': 'y1', 'name': largo, 'amount': 120000, 'month': 12}, {'id': 'y2', 'name': EMOJI_CORTE.replace('a', 'b'), 'amount': 60000, 'month': 6}]
    est['payments'] = []
    est2 = json.loads(json.dumps(est)); est2['name'] = raro
    async def mira(pg):
        return await pg.evaluate("({name:S.name,debts:S.debts.map(d=>d.name),yearly:S.yearly.map(y=>y.name)})")
    # datos viejos (localStorage)
    ctx, pg, errs = await nueva()
    await inyectar(pg, est)
    m = await mira(pg); R['ls'] = {'name': u16(m['name']), 'debts': [u16(x) for x in m['debts']], 'yearly': [u16(x) for x in m['yearly']]}
    R['ok_ls_nombre_30'] = u16(m['name']) <= 30 and m['name'].startswith('n' * 29)      # 29 letras y el emoji entero se corta a 29 letras (o con el emoji si cupiera)
    R['ok_ls_deudas_40'] = all(u16(x) <= 40 for x in m['debts']) and 'L' * 40 in m['debts']
    R['ok_ls_gastos_40'] = all(u16(x) <= 40 for x in m['yearly']) and 'L' * 40 in m['yearly']
    suelto = suelto_js()
    R['ok_ls_sin_unidades_sueltas'] = not any([await pg.evaluate(suelto, x) for x in m['debts'] + m['yearly'] + [m['name']]])
    R['ok_ls_lo_corto_se_conserva'] = '<i>Casa</i> 🏠 y más' in m['debts']
    # v7.64 (spec 6m.2 a): las tarjetas de Deudas traen una barrita con un <i> dentro (el relleno); lo que no puede haber es un <i> con texto (el del nombre) y el nombre tiene que verse escrito tal cual
    R['ok_ls_en_pantalla_como_texto'] = await pg.evaluate("(()=>{tab='debts';render();return ![...document.querySelectorAll('#view i')].some(e=>e.textContent.trim()!=='')&&document.getElementById('view').textContent.includes('<i>Casa</i>')})()")
    R['errores_ls'] = errs; await ctx.close()
    # archivo (Ajustes > Más > Restaurar)
    ctx, pg, errs = await nueva()
    await bienvenida(pg, '100000', '20000', '900000')
    ruta = os.path.join(TMP, 'largos.json')
    est_f = json.loads(json.dumps(est)); est_f['name'] = 'L' * 30           # un nombre de más de 30 hace que la app rechace el archivo entero (se prueba aparte, abajo)
    with open(ruta, 'w', encoding='utf-8') as f:
        json.dump(est_f, f, ensure_ascii=False)
    await restaurar(pg, ruta)
    m = await mira(pg); R['archivo'] = {'name': u16(m['name']), 'debts': [u16(x) for x in m['debts']], 'yearly': [u16(x) for x in m['yearly']]}
    R['ok_archivo_nombre_30'] = m['name'] == 'L' * 30
    # el mismo archivo con el NOMBRE de 31 o más: el spec dice «los mismos topes»; la app rechaza el archivo entero (ver el informe): se registra qué hizo, y si lo aceptó, que haya cortado en 30
    est_n = json.loads(json.dumps(est)); est_n['name'] = 'M' * 31
    ruta_n = os.path.join(TMP, 'nombre31.json')
    with open(ruta_n, 'w', encoding='utf-8') as f:
        json.dump(est_n, f, ensure_ascii=False)
    await pg.click('header [data-action=settings]'); await esperar(pg, 450); await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=datos] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla datos (fila 45, 6v8.40)');b.click()})()"); await esperar(pg, 450)
    async with pg.expect_file_chooser() as fc:
        await pg.click('#sheet.open [data-action=restore]')
    ch = await fc.value; await ch.set_files(ruta_n); await esperar(pg, 700)
    aviso = await pg.evaluate("document.getElementById('toast').classList.contains('on')?document.getElementById('toast').textContent:''")
    pregunta = 0 if aviso else 1
    R['info_archivo_nombre_31'] = {'pregunta_de_restaurar': pregunta, 'aviso': aviso}
    if pregunta:
        await pg.click('#confirmYes'); await esperar(pg, 800)
        R['ok_archivo_nombre_31_cortado'] = (await mira(pg))['name'] == 'M' * 30
    await cerrar_hoja(pg)
    R['ok_archivo_deudas_40'] = all(u16(x) <= 40 for x in m['debts']) and 'L' * 40 in m['debts']
    R['ok_archivo_gastos_40'] = all(u16(x) <= 40 for x in m['yearly']) and 'L' * 40 in m['yearly']
    R['ok_archivo_sin_unidades_sueltas'] = not any([await pg.evaluate(suelto, x) for x in m['debts'] + m['yearly'] + [m['name']]])
    R['ok_archivo_lo_corto_se_conserva'] = '<i>Casa</i> 🏠 y más' in m['debts']
    R['errores_archivo'] = errs; await ctx.close()
    # archivo con un nombre bueno con emoji y HTML: se conserva tal cual y se ve como texto
    ctx, pg, errs = await nueva()
    await bienvenida(pg, '100000', '20000', '900000')
    ruta2 = os.path.join(TMP, 'raro.json')
    with open(ruta2, 'w', encoding='utf-8') as f:
        json.dump(est2, f, ensure_ascii=False)
    await restaurar(pg, ruta2)
    R['ok_archivo_nombre_raro_igual'] = (await mira(pg))['name'] == raro
    await cerrar_hoja(pg)
    await ir(pg, 'today')
    R['ok_hoy_saluda_como_texto'] = await pg.evaluate("document.querySelector('#view > h1, #view > .cr-franja > h1').textContent") == 'Hola, ' + raro and await pg.evaluate("!document.querySelector('#view > h1 b, #view > .cr-franja > h1 b')")
    R['errores_raro'] = errs; await ctx.close()
    R['errores'] = []
    return R


async def n09(nueva):
    """(emojis y HTML) el nombre escrito en la bienvenida y en Ajustes con emoji y con <b>: se guarda igual, se ve como texto en Hoy, en Ajustes y en la revelación, y recargar lo conserva."""
    R = {}
    raro = '<b>Ana</b> 🌴🙂'
    ctx, pg, errs = await nueva()
    await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 400)
    R['hay_pantalla_nombre'] = await pg.locator('#onbName').count()
    if R['hay_pantalla_nombre']:
        await pg.click('#onbName'); await pg.keyboard.insert_text(raro)      # como pegar o elegir un emoji del teclado
        await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 400)
        for v in ('100000', '20000', '900000'):
            await pg.fill('#onbIn', v); await pg.select_option('#onbDay', '15') if await pg.locator('#onbDay').count() else None; await pg.click('[data-action=onb-next]'); await pg.wait_for_function("typeof onbStep!=='number'||onbStep!==0||!document.querySelector('#view .fl-cielo')"); await esperar(pg, 350)
        await pg.click('[data-action=onb-h-skip]'); await esperar(pg, 350)   # v7.66 · spec 6o.3 (U6): la pregunta de horas; «No sé» = 40 h (173 al mes, como antes)
        R['revelacion'] = await pg.evaluate("document.querySelector('.onb-reveal').textContent.replace(/\\s+/g,' ')")
        R['ok_revelacion_con_el_nombre_como_texto'] = (raro + ', tu saldo es información') in R['revelacion']
        R['ok_revelacion_sin_html'] = await pg.evaluate("!document.querySelector('.onb-reveal b')")
        await pg.evaluate(V8_ENTRAR); await esperar(pg, 500)
        sk = pg.locator('#tourSkip')
        if await sk.count() and await sk.first.is_visible():
            await sk.first.click(); await esperar(pg, 400)
        R['ok_hoy'] = await pg.evaluate("document.querySelector('#view > h1, #view > .cr-franja > h1').textContent") == 'Hola, ' + raro and await pg.evaluate("!document.querySelector('#view > h1 b, #view > .cr-franja > h1 b')")
        await pg.reload(); await esperar(pg, 800)
        R['ok_recarga'] = await pg.evaluate("document.querySelector('#view > h1, #view > .cr-franja > h1').textContent") == 'Hola, ' + raro and await pg.evaluate("S.name") == raro
        await pg.click('header [data-action=settings]'); await esperar(pg, 450)
        await pg.evaluate("(()=>{if(document.documentElement.dataset.reac!=='numeros-a-la-vista')throw new Error('Ajustes sin «Tus números a la vista» (fila 45, 6v8.40)')})()"); await pg.click('#view .door[data-k=name]'); await esperar(pg, 450)   # 16a (6l Q)
        R['ok_ajustes_campo'] = await pg.evaluate("document.getElementById('sName').value") == raro
        await pg.fill('#sName', 'Wil 😎'); await pg.click('[data-action=set-save]'); await esperar(pg, 500)
        await pg.click('[data-action=set-close]'); await esperar(pg, 450)   # spec 6l T4d: Ajustes es una pantalla; «‹ Atrás» vuelve a Hoy
        R['ok_ajustes_emoji'] = await pg.evaluate("document.querySelector('#view > h1, #view > .cr-franja > h1').textContent") == 'Hola, Wil 😎'
    else:
        for k in ('ok_revelacion_con_el_nombre_como_texto', 'ok_revelacion_sin_html', 'ok_hoy', 'ok_recarga', 'ok_ajustes_campo', 'ok_ajustes_emoji'):
            R[k] = False
    R['errores'] = errs; await ctx.close(); return R


CASOS_N = {'n10': n10, 'n01': n01, 'n02': n02, 'n03': n03, 'n04': n04, 'n05': n05, 'n06': n06, 'n07': n07, 'n08': n08, 'n09': n09}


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
        for nombre, fn in CASOS_N.items():
            if SOLO_N and not any(nombre.startswith(s) for s in SOLO_N.split(',')):
                continue
            try:
                R = await fn(nueva)
            except Exception as ex:
                import traceback; R = {'excepcion': (type(ex).__name__ + ': ' + str(ex).splitlines()[0])[:300], 'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'ntest.py' in l][-2:]}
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


asyncio.run(principal())
