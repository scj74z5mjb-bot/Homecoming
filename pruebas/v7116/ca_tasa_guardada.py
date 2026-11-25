"""ca_tasa_guardada.py · v7.116, spec «6ca, v7.116» (14 nov): editar en Armá tu plan una deuda «No la sé» y tocar «Guardar cambios» sin tocar
la tasa no le cambia la tasa guardada (d.apr), aunque la moneda o el tope (RATE_CAP) sean otros; la pista de «No la sé» (#wUnkH) dice esa tasa.
Usa assert.

Regla 12: lo escribió un agente que NO escribió el spec ni el arreglo, desde el texto de 6ca.4 (y 6ca.1 a 6ca.3 para qué se mira). Todo se hace
por la interfaz: la deuda se crea en Armá tu plan tecleando (#wType, #wName, #wBal, #wUnk, #wMin, #wDue, «Guardar y agregar otra»), la moneda se
cambia en Ajustes › Moneda (cur-sheet, data-action=currency), se edita con la fila de la deuda (wiz-edit) y «Guardar cambios» (wiz-add), y se
sigue hasta el último paso (wiz-finish). No se escribe d.apr en ningún lado: el estado inicial no trae deudas. Lo único que no se puede hacer
tocando es el tope nuevo de enero (6ca.4 punto 3): se cambia RATE_CAP['₡'] en la página antes de editar.
Lo que se LEE de la app: S.debts (d.apr, d.aprUnknown), plan() (months, interest), la fila de Deudas («· 36.48% ·»), la línea «Terminás todo en
unos N meses» de Deudas, el bloque «Terminás» del paso 5 y el texto de #wUnkH. Lo esperado sale del spec: 36.48 y 30.11 (6ca.1, RATE_CAP de la
v7.116), «iguales a los de antes» (lo medido en la misma página antes de cambiar nada) y la frase wz_rate_unknown_h copiada a mano aquí.

Casos (SOLO=caso, o varios con coma):
 Fallan con la v7.115 y con la v7.116 sin el arreglo (6ca.4 punto 5):
  c2_dolar          6ca.4 punto 2: deuda «No la sé» creada en ₡ (36.48); Ajustes › Moneda › $; Armá tu plan › tocar la deuda (la pista dice
                    36.48) › «Guardar cambios» sin tocar nada › hasta el final: d.apr 36.48; meses, intereses, «Terminás» de Deudas y del paso 5
                    iguales a los de antes; la fila dice 36.48%.
  c3_tope_nuevo     6ca.4 punto 3: en ₡, RATE_CAP['₡'] = 35.5 antes de editar; lo mismo que c2 (d.apr 36.48, la pista dice 36.48, meses e intereses).
 Controles (ok_control_*, pasan con la v7.115 y con la v7.116 de hoy; 6ca.4 puntos 1 y 4):
  c1_crear          punto 1: crear la deuda «No la sé» en ₡ guarda 36.48 (la pista dice 36.48 al marcarla).
  c4_colones        punto 4: todo en ₡, editar y guardar sin tocar nada: 36.48, meses e intereses iguales.
  c4_nueva_dolar    punto 4: en $, una deuda nueva «No la sé» guarda 30.11 (la pista dice 30.11).
  c4_marcar_colones punto 4: una deuda con tasa propia (24, tecleada) a la que se le marca «No la sé» al editarla en ₡ guarda capRate() = 36.48.
  c4_marcar_dolar   lo mismo después de pasar a $: guarda 30.11 (la pista dice 30.11).
 c2 y c3 también traen ok_control_* (lo de 6ca.1: cambiar la moneda o el tope no toca d.apr hasta editar).
 Segunda ronda (huecos del revisor: el mutante wizUnkRate()=Math.max(o.apr,capRate()) pasaba los 7 de arriba):
  c5_tope_sube      hueco 1: lo de c3 con un tope que SUBE (RATE_CAP['₡'] = 40): sigue en 36.48, la pista dice 36.48, meses e intereses.
  c6_dolar_a_colones hueco 2: deuda «No la sé» creada en $ (30.11); Ajustes › Moneda › ₡; editar y guardar sin tocar nada: sigue en 30.11.
  c7_saldo_dolar    hueco 3: creada en ₡; en $ se edita CAMBIANDO el saldo (1,400,000) y se guarda: d.apr 36.48, la pista 36.48, el saldo cambió.
  c7_minimo_tope    hueco 3: lo mismo cambiando el mínimo (70,000) con RATE_CAP['₡'] = 35.5.
  c8_cero, c8_ausente, c8_null, c8_nan, c8_inf_dolar  hueco 4 («tasa válida», 6ca.3): una deuda «No la sé» con apr 0, sin apr, null,
                    NaN o Infinity (escrita en el estado o en S, porque tocando no se llega) al editarla y guardar sin tocar nada toma
                    capRate() (36.48; 30.11 en c8_inf_dolar) y la pista lo dice. Son controles: pasan hoy y matan «conserva cualquier apr».
  c9_ejemplo_spec   hueco 5: las cifras de 6ca.2. Estado: los datos de ejemplo de la v7.116 (sample(), copiado a mano) y la tarjeta anotada
                    tocando (pago 520,000 + 60,000 = 580,000). Control: 4,836,021.77 y «unos 40 meses»; nuevo: después de pasar a $ y
                    editar sin tocar nada, iguales. El spec no dice el estado: se infiere porque las cifras calzan al céntimo.
 Tercera ronda (dos mutantes del revisor pasaban los 17: R1 «conserva solo en tarjetas», R2 «válida = igual a 36.48 o 30.11»):
  c10_prestamo      lo de c2 con un PRÉSTAMO «No la sé» creado tocando en ₡ (36.48): en $, editar y guardar sin tocar nada: sigue en 36.48,
                    la pista dice 36.48, meses, intereses y «Terminás» iguales; sigue siendo préstamo. Mata R1.
  c11_tope_viejo    RATE_CAP['₡'] = 35.5 y se crea la deuda «No la sé» tocando (guarda 35.5, la pista dice 35.5); RATE_CAP['₡'] vuelve a
                    36.48; editar y guardar sin tocar nada: sigue en 35.5 y la pista dice 35.5 (una deuda creada con el tope de antes de
                    enero). Mata R2. Con 35.5 los meses no cambian; lo que se mueve es intereses, la tasa guardada, la fila y la pista.

Meses: ok_meses compara plan().months; ok_termina_deudas y ok_termina_paso5 comparan lo que dice la pantalla («Terminás todo en unos N
meses», «en N meses»), que es un mes menos que plan().months (21 → «unos 20»; en c9, 41 → «unos 40»).

Cómo se ve fallar (medido el 14 nov 2026, Chromium 1243, reloj fijo 14 nov 2026 10:00 en Costa Rica):
  · v7.115 (4aacf93d) y v7.116 (la app/ del commit del spec 6ca, 0c34e06c, que es la misma de aa1760a7), igual: c2_dolar falla en
    ok_pista_dice_guardada (dice 30.11), ok_apr_guardada (30.11), ok_meses (21 → 20), ok_intereses (533,271.09 → 405,500.55),
    ok_termina_deudas y ok_termina_paso5 (20 → 19 meses) y ok_fila_dice_tasa; c3_tope_nuevo
    en ok_pista_dice_guardada (dice 35.5), ok_apr_guardada (35.5), ok_intereses (→ 511,998.95) y ok_fila_dice_tasa (los meses no cambian con
    35.5). c1_crear y los c4_* pasan. Ningún ok_control_* falla.
  · maqueta del arreglo de 6ca.3 (wizRead conserva d.apr si la deuda ya era «No la sé»; la pista dice esa tasa): pasan los 7.
  · mutante «conserva d.apr pero la pista sigue con capRate()»: fallan c2_dolar y c3_tope_nuevo solo en ok_pista_dice_guardada.
  · mutante «conserva d.apr también al marcar No la sé en una deuda con tasa propia»: fallan c4_marcar_colones y c4_marcar_dolar en
    ok_control_pista_caprate (dice 24%), ok_control_marcar_guarda_caprate (guarda 24) y ok_control_marcar_fila.
  (segunda ronda: lo medido con los 17 casos va abajo, en «Segunda ronda, medido».)

Segunda ronda, medido (14 nov 2026, los 17 casos, mismo Chromium y reloj; maqueta y mutantes sobre una copia de aa1760a7):
  · v7.115 (4aacf93d) y v7.116 (aa1760a7), igual: fallan c2, c3, c5 (dice 40, guarda 40, 21 → 22 meses, 533,271.09 → 614,106.58), c6 (guarda
    36.48, 405,500.55 → 533,271.09), c7_saldo_dolar (guarda 30.11), c7_minimo_tope (guarda 35.5) y c9 (guarda 30.11; 4,836,021.77 →
    4,709,464.71 y «unos 40» → «unos 39 meses», las cifras de 6ca.2 al céntimo). Ningún ok_control_* falla; c1, c4_* y c8_* pasan.
  · maqueta de 6ca.3 (wizUnkRate(): la d.apr de la deuda que se edita si ya era «No la sé» y es número finito > 0; si no, capRate(); en wizRead
    y en la pista): pasan los 17.
  · M1 (la pista con capRate()): fallan c2, c3, c5, c6, c7 x2 y c9, solo en ok_pista_dice_guardada.
  · M2 (conserva también al marcar): fallan c4_marcar_colones y c4_marcar_dolar en 3 ok_control_*.
  · M3 (Math.max(o.apr, capRate())): fallan c5 y c6.        · M4 (Math.min): fallan c2, c3, c7 x2 y c9.
  · M5 (conserva solo si no se tocó ningún campo): fallan c7_saldo_dolar y c7_minimo_tope en ok_apr_guardada y ok_fila_dice_tasa.
  · M6 (conserva cualquier apr): c8_cero y c8_null fallan en 3 ok_control_invalida_*; c8_ausente, c8_nan y c8_inf_dolar en excepción
    («Armá tu plan no se cerró»: guarda la tasa rota y el plan no avanza).

Tercera ronda, medido (14 nov 2026, los 19 casos, mismo Chromium y reloj; maqueta y mutantes sobre una copia de aa1760a7; ningún error de
consola en las 11 corridas). Los 17 de antes dan lo mismo que en la segunda ronda, con cada app; lo nuevo:
  · v7.115 y v7.116: fallan también c10 (guarda 30.11; 533,271.09 → 405,500.55; 21 → 20 meses, «unos 20» → «unos 19») y c11 (guarda 36.48;
    511,998.95 → 533,271.09; la pista dice 36.48).
  · maqueta: pasan los 19.            · M1: c10 y c11 caen solo en ok_pista_dice_guardada.      · M2, M5 y M6: c10 y c11 pasan.
  · M3 (Math.max): cae también c11.   · M4 (Math.min): cae también c10.
  · R1 (o.type==='card'&&…): cae solo c10, en 7 ok (pista, tasa, meses, intereses, los dos «Terminás», fila).
  · R2 ([36.48,30.11].indexOf(o.apr)>=0 como «válida»): cae solo c11, en ok_pista_dice_guardada, ok_apr_guardada, ok_intereses y ok_fila_dice_tasa.

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/ca_tasa_guardada.py [carpeta-de-la-app]
Solo Chromium; no comprobado en iPhone.
"""
import os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from _c116 import abrir, estado, esperar, ir, escribir, ok, correr, norm  # noqa: E402

RELOJ = '2026-11-14T10:00:00-06:00'
TOPE = {'₡': 36.48, '$': 30.11}          # 6ca.1 (6g; U2 regla 7)
TOPE_NUEVO = 35.5                         # 6ca.4 punto 3: cualquier tope distinto
# wz_rate_unknown_h en español, copiado a mano (6ca.3: «la misma frase con la cifra cierta»)
PISTA = 'Usamos {rate}%, el máximo que permite la ley en Costa Rica. Tu tasa real es igual o menor, así el plan no te queda corto. Después la podés cambiar.'
TARJETA = {'name': 'Mi tarjeta', 'bal': '1500000', 'min': '60000', 'due': '10'}   # el ejemplo de 6ca.2
MAS = '40000'                             # lo de más del paso 2 al armar el plan la primera vez


def pista(rate):
    return PISTA.replace('{rate}', str(rate))


def inicio():
    """Plan sin deudas: la tarjeta se anota tocando. No trae ninguna tasa."""
    return estado([], planDone=False, budget=0)


# ---------------------------------------------------------------- por la interfaz
async def abrir_plan(pg):
    """Deudas › «Revisar mi plan paso a paso» (o «Empezar») › «Empezar»: queda en el paso de las deudas."""
    await ir(pg, 'debts')
    await pg.click('#view [data-action=wiz-open] >> nth=0'); await esperar(pg, 450)
    await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 450)
    assert await pg.evaluate("()=>wiz&&wiz.step") == 1, 'no llegó al paso de las deudas'


async def pista_visible(pg):
    """Desde la v8 (spec 6v8.81, Wil «Dos hojas», 25 nov 02:36:51Z) la pista no sale en el paso 1: marcar «No la sé» con un toque abre la hoja
    «No la sé» con esa frase. Con la hoja abierta se lee la hoja; si no, con la casilla marcada, el texto que la app le pone a #wUnkH
    (escondido; sale de wizUnkRate(), como la hoja)."""
    return norm(await pg.evaluate("()=>{const h=document.querySelector('#sheet.open #sheetBody p');if(h)return h.innerText;const e=document.getElementById('wUnkH'),u=document.getElementById('wUnk');if(!e||!u||!u.checked)return '';return e.textContent}"))


async def cerrar_hoja(pg):
    """6v8.81: la hoja «No la sé» se cierra con «Entendido»."""
    if await pg.locator('#sheet.open [data-action=close]').count():
        await pg.click('#sheet.open [data-action=close]'); await esperar(pg, 800)


async def anotar(pg, unk=True, tasa=None, tipo='card'):
    """En el paso de las deudas: deuda nueva tecleada (tarjeta; con tipo='loan', préstamo, con la póliza vacía y el mismo nombre
    TARJETA['name'] para que la busquen fila_de_la_tarjeta y medir); «No la sé» (unk) o la tasa escrita. Devuelve la pista que se vio."""
    await pg.click(f'#wType [data-v="{tipo}"]'); await esperar(pg, 150)
    await escribir(pg, '#wName', TARJETA['name'])
    await escribir(pg, '#wBal', TARJETA['bal'])
    vista = ''
    if unk:
        await pg.click('#wUnk'); await esperar(pg, 600)
        vista = await pista_visible(pg)
        await cerrar_hoja(pg)
    else:
        await escribir(pg, '#wApr', tasa)
    await escribir(pg, '#wMin', TARJETA['min'])
    await escribir(pg, '#wDue', TARJETA['due'])
    await pg.click('.wiz [data-action=wiz-add]'); await esperar(pg, 450)
    return vista


async def fila_de_la_tarjeta(pg):
    i = await pg.evaluate("(n)=>[...document.querySelectorAll('.wiz [data-action=wiz-edit]')].findIndex(e=>e.innerText.indexOf(n)===0)", TARJETA['name'])
    assert i >= 0, 'no está la fila de la tarjeta en Armá tu plan'
    return pg.locator('.wiz [data-action=wiz-edit]').nth(i)


async def editar(pg, marcar=False, cambiar=None):
    """Toca la fila de la tarjeta; lee la pista; con marcar=True marca «No la sé»; con cambiar=(campo, texto) teclea ese campo;
    «Guardar cambios». Devuelve lo que se vio."""
    f = await fila_de_la_tarjeta(pg)
    await f.click(); await esperar(pg, 450)
    v = {'boton': norm(await pg.locator('.wiz [data-action=wiz-add]').first.inner_text()),
         'marcada': await pg.evaluate("()=>$('wUnk').checked")}
    if marcar:
        await pg.click('#wUnk'); await esperar(pg, 600)
        v['pista_hoja'] = await pista_visible(pg)
        await cerrar_hoja(pg)
    if cambiar:
        v['pista_antes_de_cambiar'] = await pista_visible(pg)
        await escribir(pg, cambiar[0], cambiar[1])
        v['campo_quedo'] = await pg.evaluate("(q)=>document.querySelector(q).value", cambiar[0])
    v['pista'] = await pista_visible(pg)
    await pg.click('.wiz [data-action=wiz-add]'); await esperar(pg, 450)
    return v


async def terminar(pg, primera=False):
    """Del paso de las deudas hasta el final, sin tocar nada (salvo lo de más la primera vez). Devuelve el bloque «Terminás» del paso 5."""
    await pg.click('.wiz [data-action=wiz-next]'); await esperar(pg, 450)
    termina = None
    for _ in range(8):
        st = await pg.evaluate("()=>wiz?wiz.step:null")
        if st is None:
            break
        if st == 2 and primera and await pg.locator('#wBudget').count():
            await escribir(pg, '#wBudget', MAS)
        if st == 4:
            await pg.click('.wiz [data-action=wiz-choose] >> nth=0')
        elif st == 5:
            txt = await pg.evaluate("()=>document.querySelector('.wiz').innerText")
            m = re.search(r'Terminás\s*\n\s*([^\n]+)\s*\n\s*([^\n]+)', txt)
            termina = norm(m.group(1) + ' · ' + m.group(2)) if m else None
            await pg.click('.wiz [data-action=wiz-finish]')
        else:
            await pg.click('.wiz [data-action=wiz-next]')
        await esperar(pg, 450)
    assert await pg.evaluate("()=>wiz==null"), 'Armá tu plan no se cerró'
    return termina


async def moneda(pg, c):
    """Ajustes › Moneda › {c} › Atrás › Atrás."""
    await pg.click('[data-action=settings] >> nth=0'); await esperar(pg, 500)
    grupo = pg.locator('#view .aj-grupo[data-g=app] .aj-cab.reac-ir')
    if await grupo.count() and await grupo.is_visible():
        await grupo.click(); await esperar(pg, 300)
    else:
        cab = await pg.evaluate("()=>{const b=document.querySelector('#view [data-action=cur-sheet]'),c=b&&b.closest('.aj-cuerpo');return c&&c.hidden?'#'+c.id.replace('ajCuerpo-','ajCab-'):null}")
        if cab:
            await pg.click(cab); await esperar(pg, 150)
    await pg.locator('#view [data-action=cur-sheet]:visible, #sheet [data-action=cur-sheet]:visible').first.click(); await esperar(pg, 500)
    await pg.click(f'[data-action=currency][data-c="{c}"]'); await esperar(pg, 500)
    for _ in range(2):
        atras = pg.locator('#sheet.open [data-action=sheet-back]:visible')
        if not await atras.count():
            break
        await atras.first.click(); await esperar(pg, 400)
    if await pg.locator('[data-action=set-close]').count() and await pg.locator('[data-action=set-close]').first.is_visible():
        await pg.click('[data-action=set-close]'); await esperar(pg, 400)
    assert await pg.evaluate("()=>S.cur") == c, 'no cambió la moneda'


async def medir(pg):
    """Lo de la tarjeta y del plan: d.apr, meses e intereses, la fila de Deudas y «Terminás todo en unos N meses»."""
    s = await pg.evaluate("(n)=>{const d=S.debts.find(x=>x.name===n);const p=plan();return {apr:d?d.apr:null,unk:d?!!d.aprUnknown:null,type:d?d.type:null,"
                          "cur:S.cur,meses:p.months,intereses:Math.round(p.interest*100)/100}}", TARJETA['name'])
    await ir(pg, 'debts')
    v = await pg.evaluate("()=>document.getElementById('view').innerText")
    fila = next((l for l in v.split('\n') if 'toca pagar el ' + TARJETA['due'] in l), None)
    m = re.search(r'Terminás todo en unos? (\d+) mes(?:es)?', v)
    s['fila'] = norm(fila) if fila else None
    s['termina_deudas'] = m.group(0) if m else None
    return s


def tasa_en_fila(fila):
    m = re.search(r'· ([\d.]+)% ·', fila or '')
    return float(m.group(1)) if m else None


async def crear_colones(pg, R, cur='₡', primera=True, tipo='card', tasa=None):
    """6ca.4 punto 1 (por la interfaz, en ₡; con cur='$', la deuda se crea en $ y guarda 30.11). primera=False: el plan ya
    estaba armado y no se teclea lo de más (queda el que la app propone). tipo='loan': un préstamo. tasa: lo que tiene que guardar
    (por defecto TOPE[cur]; c11 la crea con otro RATE_CAP y pasa ese)."""
    if tasa is None:
        tasa = TOPE[cur]
    if cur != '₡':
        await moneda(pg, cur)
    await abrir_plan(pg)
    R['pista_al_crear'] = await anotar(pg, unk=True, tipo=tipo)
    R['termina_paso5_antes'] = await terminar(pg, primera=primera)
    R['antes'] = await medir(pg)
    a = R['antes']
    k = str(tasa).replace('.', '')
    ok(R, 'control_crear_tipo', a['type'] == tipo, a['type'])
    ok(R, 'control_crear_guarda_' + k, a['apr'] == tasa and a['unk'] is True, a)
    ok(R, 'control_crear_pista_' + k, R['pista_al_crear'] == pista(tasa), R['pista_al_crear'])
    ok(R, 'control_crear_fila_' + k, tasa_en_fila(a['fila']) == tasa, a['fila'])
    ok(R, 'control_plan_termina', isinstance(a['meses'], int) and a['meses'] > 0 and a['termina_deudas'] and R['termina_paso5_antes'], a)


def iguales(R, d, a, tasa, paso5, pre=''):
    ok(R, pre + 'apr_guardada', d['apr'] == tasa and d['unk'] is True, {'apr': d['apr'], 'unk': d['unk'], 'spec': tasa})
    ok(R, pre + 'meses', d['meses'] == a['meses'], {'despues': d['meses'], 'antes': a['meses']})
    ok(R, pre + 'intereses', d['intereses'] == a['intereses'], {'despues': d['intereses'], 'antes': a['intereses']})
    ok(R, pre + 'termina_deudas', d['termina_deudas'] == a['termina_deudas'], {'despues': d['termina_deudas'], 'antes': a['termina_deudas']})
    if paso5 is not None:
        ok(R, pre + 'termina_paso5', paso5 == R['termina_paso5_antes'], {'despues': paso5, 'antes': R['termina_paso5_antes']})
    ok(R, pre + 'fila_dice_tasa', tasa_en_fila(d['fila']) == tasa, d['fila'])


async def sin_errores(R, errs):
    R['errores'] = errs[:10]


# ---------------------------------------------------------------- casos
async def c1_crear(b):
    R = {}
    ctx, pg, errs = await abrir(b, inicio(), reloj=RELOJ)
    try:
        await crear_colones(pg, R)
        await sin_errores(R, errs)
    finally:
        await ctx.close()
    return R


async def c2_dolar(b):
    R = {}
    ctx, pg, errs = await abrir(b, inicio(), reloj=RELOJ)
    try:
        await crear_colones(pg, R)
        await moneda(pg, '$')
        R['tras_moneda'] = await medir(pg)
        t = R['tras_moneda']
        ok(R, 'control_moneda_no_toca_apr', t['apr'] == TOPE['₡'] and t['meses'] == R['antes']['meses']
           and t['intereses'] == R['antes']['intereses'], t)                                     # 6ca.1
        await abrir_plan(pg)
        R['edicion'] = await editar(pg)
        e = R['edicion']
        ok(R, 'control_edita_marcada', e['marcada'] is True and e['boton'] == 'Guardar cambios', e)
        ok(R, 'pista_dice_guardada', e['pista'] == pista(TOPE['₡']), {'dice': e['pista'], 'spec': pista(TOPE['₡'])})
        R['termina_paso5_despues'] = await terminar(pg)
        R['despues'] = await medir(pg)
        iguales(R, R['despues'], R['antes'], TOPE['₡'], R['termina_paso5_despues'])
        await sin_errores(R, errs)
    finally:
        await ctx.close()
    return R


async def c3_tope_nuevo(b):
    R = {}
    ctx, pg, errs = await abrir(b, inicio(), reloj=RELOJ)
    try:
        await crear_colones(pg, R)
        await pg.evaluate("(v)=>{RATE_CAP['₡']=v}", TOPE_NUEVO)                                   # el tope de enero (lo único que no es tocar)
        ok(R, 'control_tope_cambiado', await pg.evaluate("()=>capRate()") == TOPE_NUEVO)
        R['tras_tope'] = await medir(pg)
        ok(R, 'control_tope_no_toca_apr', R['tras_tope']['apr'] == TOPE['₡'], R['tras_tope'])
        await abrir_plan(pg)
        R['edicion'] = await editar(pg)
        e = R['edicion']
        ok(R, 'control_edita_marcada', e['marcada'] is True and e['boton'] == 'Guardar cambios', e)
        ok(R, 'pista_dice_guardada', e['pista'] == pista(TOPE['₡']), {'dice': e['pista'], 'spec': pista(TOPE['₡'])})
        R['termina_paso5_despues'] = await terminar(pg)
        R['despues'] = await medir(pg)
        iguales(R, R['despues'], R['antes'], TOPE['₡'], R['termina_paso5_despues'])
        await sin_errores(R, errs)
    finally:
        await ctx.close()
    return R


async def c4_colones(b):
    R = {}
    ctx, pg, errs = await abrir(b, inicio(), reloj=RELOJ)
    try:
        await crear_colones(pg, R)
        await abrir_plan(pg)
        R['edicion'] = await editar(pg)
        ok(R, 'control_pista_3648', R['edicion']['pista'] == pista(TOPE['₡']), R['edicion'])
        R['termina_paso5_despues'] = await terminar(pg)
        R['despues'] = await medir(pg)
        iguales(R, R['despues'], R['antes'], TOPE['₡'], R['termina_paso5_despues'], pre='control_')
        await sin_errores(R, errs)
    finally:
        await ctx.close()
    return R


async def c4_nueva_dolar(b):
    R = {}
    ctx, pg, errs = await abrir(b, inicio(), reloj=RELOJ)
    try:
        await moneda(pg, '$')
        await abrir_plan(pg)
        R['pista_al_crear'] = await anotar(pg, unk=True)
        await terminar(pg, primera=True)
        d = R['despues'] = await medir(pg)
        ok(R, 'control_nueva_guarda_3011', d['apr'] == TOPE['$'] and d['unk'] is True, d)
        ok(R, 'control_nueva_pista_3011', R['pista_al_crear'] == pista(TOPE['$']), R['pista_al_crear'])
        ok(R, 'control_nueva_fila_3011', tasa_en_fila(d['fila']) == TOPE['$'], d['fila'])
        await sin_errores(R, errs)
    finally:
        await ctx.close()
    return R


def c4_marcar(cur):
    async def f(b):
        R = {}
        ctx, pg, errs = await abrir(b, inicio(), reloj=RELOJ)
        try:
            await abrir_plan(pg)
            await anotar(pg, unk=False, tasa='24')
            await terminar(pg, primera=True)
            a = R['antes'] = await medir(pg)
            ok(R, 'control_tasa_propia_24', a['apr'] == 24 and a['unk'] is False, a)
            if cur != '₡':
                await moneda(pg, cur)
            await abrir_plan(pg)
            R['edicion'] = await editar(pg, marcar=True)
            e = R['edicion']
            ok(R, 'control_no_estaba_marcada', e['marcada'] is False, e)
            ok(R, 'control_pista_caprate', e['pista'] == pista(TOPE[cur]), {'dice': e['pista'], 'spec': pista(TOPE[cur])})
            await terminar(pg)
            d = R['despues'] = await medir(pg)
            ok(R, 'control_marcar_guarda_caprate', d['apr'] == TOPE[cur] and d['unk'] is True, {'apr': d['apr'], 'unk': d['unk'], 'spec': TOPE[cur]})
            ok(R, 'control_marcar_fila', tasa_en_fila(d['fila']) == TOPE[cur], d['fila'])
            await sin_errores(R, errs)
        finally:
            await ctx.close()
        return R
    return f


# ---------------------------------------------------------------- casos de la segunda ronda (huecos del revisor)
TOPE_SUBE = 40                            # hueco 1: un tope que SUBE (con Math.max no se notaba)
CAMBIO_SALDO = ('#wBal', '1400000')       # hueco 3: editar cambiando un campo
CAMBIO_MINIMO = ('#wMin', '70000')


async def c5_tope_sube(b):
    """Hueco 1 · 6ca.4 punto 3 con un tope que sube: en ₡, RATE_CAP['₡'] = 40 antes de editar; sigue en 36.48."""
    R = {}
    ctx, pg, errs = await abrir(b, inicio(), reloj=RELOJ)
    try:
        await crear_colones(pg, R)
        await pg.evaluate("(v)=>{RATE_CAP['₡']=v}", TOPE_SUBE)
        ok(R, 'control_tope_cambiado', await pg.evaluate("()=>capRate()") == TOPE_SUBE)
        R['tras_tope'] = await medir(pg)
        ok(R, 'control_tope_no_toca_apr', R['tras_tope']['apr'] == TOPE['₡'], R['tras_tope'])
        await abrir_plan(pg)
        e = R['edicion'] = await editar(pg)
        ok(R, 'control_edita_marcada', e['marcada'] is True and e['boton'] == 'Guardar cambios', e)
        ok(R, 'pista_dice_guardada', e['pista'] == pista(TOPE['₡']), {'dice': e['pista'], 'spec': pista(TOPE['₡'])})
        R['termina_paso5_despues'] = await terminar(pg)
        R['despues'] = await medir(pg)
        iguales(R, R['despues'], R['antes'], TOPE['₡'], R['termina_paso5_despues'])
        await sin_errores(R, errs)
    finally:
        await ctx.close()
    return R


async def c6_dolar_a_colones(b):
    """Hueco 2 · deuda «No la sé» creada en $ (30.11, 6ca.1); Ajustes › Moneda › ₡; editar y guardar sin tocar nada: sigue en 30.11."""
    R = {}
    ctx, pg, errs = await abrir(b, inicio(), reloj=RELOJ)
    try:
        await crear_colones(pg, R, cur='$')
        await moneda(pg, '₡')
        t = R['tras_moneda'] = await medir(pg)
        ok(R, 'control_moneda_no_toca_apr', t['apr'] == TOPE['$'] and t['meses'] == R['antes']['meses']
           and t['intereses'] == R['antes']['intereses'], t)
        await abrir_plan(pg)
        e = R['edicion'] = await editar(pg)
        ok(R, 'control_edita_marcada', e['marcada'] is True and e['boton'] == 'Guardar cambios', e)
        ok(R, 'pista_dice_guardada', e['pista'] == pista(TOPE['$']), {'dice': e['pista'], 'spec': pista(TOPE['$'])})
        R['termina_paso5_despues'] = await terminar(pg)
        R['despues'] = await medir(pg)
        iguales(R, R['despues'], R['antes'], TOPE['$'], R['termina_paso5_despues'])
        await sin_errores(R, errs)
    finally:
        await ctx.close()
    return R


def c7_cambia(campo, cur, tope=None):
    """Hueco 3 · 6ca.3 vale para cualquier edición: deuda «No la sé» creada en ₡ (36.48); con la moneda `cur` o el tope `tope`, se edita
    CAMBIANDO un campo (saldo o mínimo) y se guarda: d.apr sigue en 36.48 y el campo sí cambió."""
    sel, txt = campo
    clave = {'#wBal': 'balance', '#wMin': 'min'}[sel]

    async def f(b):
        R = {}
        ctx, pg, errs = await abrir(b, inicio(), reloj=RELOJ)
        try:
            await crear_colones(pg, R)
            if cur != '₡':
                await moneda(pg, cur)
            if tope is not None:
                await pg.evaluate("(v)=>{RATE_CAP['₡']=v}", tope)
            ok(R, 'control_caprate_otra', await pg.evaluate("()=>capRate()") != TOPE['₡'])
            await abrir_plan(pg)
            e = R['edicion'] = await editar(pg, cambiar=campo)
            ok(R, 'control_edita_marcada', e['marcada'] is True and e['boton'] == 'Guardar cambios', e)
            ok(R, 'pista_dice_guardada', e['pista'] == pista(TOPE['₡']) and e['pista_antes_de_cambiar'] == pista(TOPE['₡']),
               {'dice': e['pista'], 'antes_de_cambiar': e['pista_antes_de_cambiar'], 'spec': pista(TOPE['₡'])})
            await terminar(pg)
            d = R['despues'] = await medir(pg)
            R['despues'][clave] = await pg.evaluate("([n,k])=>{const d=S.debts.find(x=>x.name===n);return d?d[k]:null}", [TARJETA['name'], clave])
            ok(R, 'control_campo_cambio', R['despues'][clave] == float(txt), {'quedo': R['despues'][clave], 'tecleado': txt})
            ok(R, 'apr_guardada', d['apr'] == TOPE['₡'] and d['unk'] is True, {'apr': d['apr'], 'unk': d['unk'], 'spec': TOPE['₡']})
            ok(R, 'fila_dice_tasa', tasa_en_fila(d['fila']) == TOPE['₡'], d['fila'])
            await sin_errores(R, errs)
        finally:
            await ctx.close()
        return R
    return f


def c8_invalida(como, cur='₡'):
    """Hueco 4 · 6ca.3 «tasa válida»: una deuda «No la sé» con apr 0, sin apr, null, NaN o Infinity (puesta a mano, tocando no se llega)
    al editarla y guardar sin tocar nada toma capRate(), y la pista dice capRate(). Pasa hoy (control); mata «conserva cualquier apr»."""
    async def f(b):
        R = {}
        d0 = {'id': 'x1', 'onb': False, 'name': TARJETA['name'], 'type': 'card', 'balance': 1500000, 'aprUnknown': True, 'min': 60000,
              'due': 10, 'ins': 0}
        if como == 'cero':
            d0['apr'] = 0
        elif como == 'null':
            d0['apr'] = None
        elif como in ('nan', 'inf'):
            d0['apr'] = 0                      # se cambia en la página: JSON no guarda NaN ni Infinity
        ctx, pg, errs = await abrir(b, estado([d0], cur=cur), reloj=RELOJ)
        try:
            if como in ('nan', 'inf'):
                await pg.evaluate("(v)=>{S.debts[0].apr=v==='nan'?NaN:Infinity}", como)
            R['apr_puesta'] = await pg.evaluate("()=>{const a=S.debts[0].apr;return a===undefined?'ausente':String(a)}")
            ok(R, 'control_apr_puesta', R['apr_puesta'] == {'cero': '0', 'ausente': 'ausente', 'null': 'null', 'nan': 'NaN', 'inf': 'Infinity'}[como],
               R['apr_puesta'])
            await abrir_plan(pg)
            e = R['edicion'] = await editar(pg)
            ok(R, 'control_invalida_marcada', e['marcada'] is True and e['boton'] == 'Guardar cambios', e)
            ok(R, 'control_invalida_pista_caprate', e['pista'] == pista(TOPE[cur]), {'dice': e['pista'], 'spec': pista(TOPE[cur])})
            await terminar(pg)
            d = R['despues'] = await medir(pg)
            ok(R, 'control_invalida_toma_caprate', d['apr'] == TOPE[cur] and d['unk'] is True, {'apr': d['apr'], 'unk': d['unk'], 'spec': TOPE[cur]})
            ok(R, 'control_invalida_fila', tasa_en_fila(d['fila']) == TOPE[cur], d['fila'])
            await sin_errores(R, errs)
        finally:
            await ctx.close()
        return R
    return f


# El estado del ejemplo de 6ca.2: los datos de ejemplo de siempre (sample() de la v7.116, copiado a mano) más la tarjeta, que se anota
# tocando. Con eso, plan() da 4,836,021.77 de intereses con 36.48 y 4,709,464.71 con 30.11 (medido el 14 nov con la v7.116; el pago queda
# en 520,000 + 60,000 del mínimo nuevo). Los meses: plan().months da 41 con 36.48 y 40 con 30.11, y la pantalla («Terminás todo en unos
# N meses», que es lo que cita 6ca.2 y lo que mira este caso) dice «unos 40» y «unos 39». El spec no dice qué estado era: se infiere porque
# las cifras calzan.
EJEMPLO = dict(
    salary=1450000, hours=173, essentials=800000, payday=24, budget=520000, method='snowball', planDone=True,
    fund={'balance': 1800000, 'monthly': 60000, 'log': [{'id': 'f1', 'date': '2026-07-24', 'amount': 60000}, {'id': 'f2', 'date': '2026-08-24', 'amount': 60000},
                                                        {'id': 'f3', 'date': '2026-09-02', 'amount': -35000}, {'id': 'f4', 'date': '2026-09-24', 'amount': 60000}]},
    yearly=[{'id': 'y1', 'name': 'Marchamo', 'amount': 210000, 'month': 12}, {'id': 'y2', 'name': 'Riteve', 'amount': 14500, 'month': 3},
            {'id': 'y3', 'name': 'Regalos de diciembre', 'amount': 120000, 'month': 12}],
    aguinaldo=0)
EJEMPLO_DEUDAS = [
    {'id': 'd1', 'name': 'Tarjeta', 'type': 'card', 'balance': 620000, 'apr': 36, 'min': 55500, 'due': 5, 'ins': 0},
    {'id': 'd2', 'name': 'Préstamo del banco', 'type': 'loan', 'balance': 6400000, 'apr': 18, 'min': 165000, 'due': 15, 'ins': 0},
    {'id': 'd3', 'name': 'Carro', 'type': 'loan', 'balance': 9200000, 'apr': 11.5, 'min': 215000, 'due': 20, 'ins': 18000}]
EJEMPLO_PAGOS = [
    {'id': 'p1', 'debt': 'd2', 'date': '2026-08-15', 'total': 165000, 'interest': 98024, 'ins': 0},
    {'id': 'p2', 'debt': 'd3', 'date': '2026-08-20', 'total': 215000, 'interest': 89200, 'ins': 18000},
    {'id': 'p3', 'debt': 'd1', 'date': '2026-08-05', 'total': 140000, 'interest': 25569, 'ins': 0},
    {'id': 'p4', 'debt': 'd2', 'date': '2026-09-15', 'total': 165000, 'interest': 97020, 'ins': 0},
    {'id': 'p6', 'debt': 'd1', 'date': '2026-09-05', 'total': 140000, 'interest': 22136, 'ins': 0}]
SPEC_62 = {'antes': 4836021.77, 'con_3011': 4709464.71, 'meses_antes': 'unos 40', 'meses_3011': 'unos 39'}   # 6ca.2


async def c9_ejemplo_spec(b):
    """Hueco 5 · las cifras de 6ca.2: con los datos de ejemplo se anota tocando la tarjeta ₡1,500,000, «No la sé», mínimo ₡60,000 (36.48):
    los intereses del plan son 4,836,021.77 (control); se pasa a $, se edita y se guarda sin tocar nada: siguen en 4,836,021.77 (nuevo).
    Sin el arreglo da 4,709,464.71 (se anota en info, no es un ok)."""
    R = {}
    ctx, pg, errs = await abrir(b, estado(EJEMPLO_DEUDAS, EJEMPLO_PAGOS, **EJEMPLO), reloj=RELOJ)
    try:
        await crear_colones(pg, R, primera=False)
        a = R['antes']
        R['pago_al_mes'] = await pg.evaluate("()=>S.budget")
        ok(R, 'control_spec_intereses_antes', a['intereses'] == SPEC_62['antes'], {'app': a['intereses'], 'spec': SPEC_62['antes']})
        ok(R, 'control_spec_termina_antes', SPEC_62['meses_antes'] in (a['termina_deudas'] or ''), {'app': a['termina_deudas'], 'spec': SPEC_62['meses_antes']})
        await moneda(pg, '$')
        await abrir_plan(pg)
        e = R['edicion'] = await editar(pg)
        ok(R, 'pista_dice_guardada', e['pista'] == pista(TOPE['₡']), {'dice': e['pista'], 'spec': pista(TOPE['₡'])})
        R['termina_paso5_despues'] = await terminar(pg)
        d = R['despues'] = await medir(pg)
        iguales(R, d, a, TOPE['₡'], R['termina_paso5_despues'])
        R['info_spec_sin_arreglo'] = {'intereses_si_bajara': SPEC_62['con_3011'], 'termina_si_bajara': SPEC_62['meses_3011'],
                                      'quedo': d['intereses'], 'termina_quedo': d['termina_deudas'],
                                      'igual_al_spec_sin_arreglo': d['intereses'] == SPEC_62['con_3011'] and SPEC_62['meses_3011'] in (d['termina_deudas'] or '')}
        await sin_errores(R, errs)
    finally:
        await ctx.close()
    return R


# ---------------------------------------------------------------- casos de la tercera ronda (dos mutantes del revisor pasaban los 17)
async def c10_prestamo(b):
    """6ca.3 no distingue tipos: lo de c2 con un PRÉSTAMO «No la sé» creado tocando en ₡ (36.48); Ajustes › Moneda › $; editar y guardar
    sin tocar nada: sigue en 36.48, la pista dice 36.48, meses e intereses iguales. Mata «conserva la tasa solo en tarjetas» (R1)."""
    R = {}
    ctx, pg, errs = await abrir(b, inicio(), reloj=RELOJ)
    try:
        await crear_colones(pg, R, tipo='loan')
        await moneda(pg, '$')
        t = R['tras_moneda'] = await medir(pg)
        ok(R, 'control_moneda_no_toca_apr', t['apr'] == TOPE['₡'] and t['meses'] == R['antes']['meses']
           and t['intereses'] == R['antes']['intereses'], t)
        await abrir_plan(pg)
        e = R['edicion'] = await editar(pg)
        ok(R, 'control_edita_marcada', e['marcada'] is True and e['boton'] == 'Guardar cambios', e)
        ok(R, 'pista_dice_guardada', e['pista'] == pista(TOPE['₡']), {'dice': e['pista'], 'spec': pista(TOPE['₡'])})
        R['termina_paso5_despues'] = await terminar(pg)
        d = R['despues'] = await medir(pg)
        ok(R, 'control_sigue_prestamo', d['type'] == 'loan', d['type'])
        iguales(R, d, R['antes'], TOPE['₡'], R['termina_paso5_despues'])
        await sin_errores(R, errs)
    finally:
        await ctx.close()
    return R


async def c11_tope_viejo(b):
    """6ca.3 «una tasa válida guardada» es cualquier número finito > 0, no solo un tope de hoy: con RATE_CAP['₡'] = 35.5 se crea tocando la
    deuda «No la sé» (guarda 35.5, la pista dice 35.5); se vuelve RATE_CAP['₡'] = 36.48; editar y guardar sin tocar nada: sigue en 35.5 y la
    pista dice 35.5. Es el caso de enero al revés (una deuda creada con el tope de antes). Mata «válida = igual a 36.48 o 30.11» (R2)."""
    R = {}
    ctx, pg, errs = await abrir(b, inicio(), reloj=RELOJ)
    try:
        await pg.evaluate("(v)=>{RATE_CAP['₡']=v}", TOPE_NUEVO)                                   # el tope de antes (no es tocar)
        ok(R, 'control_tope_viejo_puesto', await pg.evaluate("()=>capRate()") == TOPE_NUEVO)
        await crear_colones(pg, R, tasa=TOPE_NUEVO)
        await pg.evaluate("(v)=>{RATE_CAP['₡']=v}", TOPE['₡'])
        ok(R, 'control_tope_de_hoy', await pg.evaluate("()=>capRate()") == TOPE['₡'])
        R['tras_tope'] = await medir(pg)
        ok(R, 'control_tope_no_toca_apr', R['tras_tope']['apr'] == TOPE_NUEVO, R['tras_tope'])
        await abrir_plan(pg)
        e = R['edicion'] = await editar(pg)
        ok(R, 'control_edita_marcada', e['marcada'] is True and e['boton'] == 'Guardar cambios', e)
        ok(R, 'pista_dice_guardada', e['pista'] == pista(TOPE_NUEVO), {'dice': e['pista'], 'spec': pista(TOPE_NUEVO)})
        R['termina_paso5_despues'] = await terminar(pg)
        R['despues'] = await medir(pg)
        iguales(R, R['despues'], R['antes'], TOPE_NUEVO, R['termina_paso5_despues'])
        await sin_errores(R, errs)
    finally:
        await ctx.close()
    return R


CASOS = [('c1_crear', c1_crear), ('c2_dolar', c2_dolar), ('c3_tope_nuevo', c3_tope_nuevo), ('c4_colones', c4_colones),
         ('c4_nueva_dolar', c4_nueva_dolar), ('c4_marcar_colones', c4_marcar('₡')), ('c4_marcar_dolar', c4_marcar('$')),
         ('c5_tope_sube', c5_tope_sube), ('c6_dolar_a_colones', c6_dolar_a_colones), ('c7_saldo_dolar', c7_cambia(CAMBIO_SALDO, '$')),
         ('c7_minimo_tope', c7_cambia(CAMBIO_MINIMO, '₡', tope=TOPE_NUEVO)), ('c8_cero', c8_invalida('cero')), ('c8_ausente', c8_invalida('ausente')),
         ('c8_null', c8_invalida('null')), ('c8_nan', c8_invalida('nan')), ('c8_inf_dolar', c8_invalida('inf', cur='$')),
         ('c9_ejemplo_spec', c9_ejemplo_spec), ('c10_prestamo', c10_prestamo), ('c11_tope_viejo', c11_tope_viejo)]

if __name__ == '__main__':
    correr(CASOS, 'ca_tasa_guardada')
