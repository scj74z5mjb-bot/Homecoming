"""bu_pegar.py · v7.116, spec 6bu.2 y 6bu.3 (b1-1, b2-1): lo pegado que no se entiende no entra y avisa con `num_bad`. Usa assert.

Regla 12: lo escribió un agente que NO escribió el spec ni escribe el código, desde 6bu.2, 6bu.3 y la lista de 6bu.15 (puntos 1, 2, 18 y 27).
Pegar es Ctrl+V de verdad (insertFromPaste, con el portapapeles); donde se puede, también una composición (CDP Input.imeSetComposition +
Input.insertText: compositionstart … compositionend). Reloj fijo: 13 nov 2026, 10:00 de Costa Rica.

Casos (SOLO=caso):
 Fallan con la v7.115:
  p1_<campo>     6bu.15 punto 1 · un renglón por campo de la tabla 6bu.3, del `onbIn` del paso 2 al `bgAmt` (ES, 390 px): el campo tiene un valor
                 bueno («150,000»; «1,000» en las pólizas y los intereses), se pega «210 mil» al final → el campo dice exactamente lo de antes; sale
                 `num_bad` donde dice la columna «Aviso en» (onbErr, wErr, dErr, fErr o el toast); S.earned no cambia por lo pegado; y «Guardar»
                 guarda lo que se ve (150,000), sin marca. La v7.115 deja «150,000,210» (o parecido) y no avisa.
  p1_en_320      lo mismo en inglés a 320 px en onbIn (paso 2), dBal, sEss y fAmt, con el `num_bad` en inglés.
  p1_componer    6bu.2 b · una composición que termina con «210 mil» en sEss, dBal y wBal: el campo vuelve a lo de antes y sale `num_bad`.
  p2_<campo>     6bu.15 punto 2 · en sEss, dBal y pTotal, cada entrada que no se entiende («abc», «diecinueve», «650 mil», «1,5 millones», «150k»,
                 «150 K», «-5000», «−5000», «₡-5000», «1e9», «0x1F», «325000+325000», «１２３», «½», «=1+1», «1'000.000»; y de 6bu.2 a: «²»,
                 «2E6», «millón», «150.000 y 200.000») → no entra (el campo sigue igual) y sale `num_bad`.
 Controles (pasan con la v7.115 y con la v7.116):
  c18_montos     6bu.15 punto 18 · lo que se entiende, pegado sobre todo el campo (seleccionado) en sEss y en dBal y guardado: «Total a pagar:
                 12.500», «Saldo: ₡350.000», «Monto 25.000», «Saldo - 12.500», «5M», «650.000», «₡650.000», «¢650.000», «CRC 12.500,00», «12.500,00
                 colones», «₡350.000.», «60.000,50», «.5», y «\t12.500\n» → S queda idéntico (JSON) en la app y en la v7.115 congelada, y no sale `num_bad`.
                 Puesta al día (16 nov), spec 6bx.5 c (116-Q32, 116-Q39): S.achWait de la app se quita antes de comparar, solo si es una lista
                 de id de S.earned sin repetidos (sin_achwait); otra forma, o cualquier otra clave nueva, sigue haciendo fallar el control.
  c18_tasa_horas «36,48» y «36% anual» pegados en la tasa (wApr) y «40 horas» en las horas «Otro» de la bienvenida: lo que queda (la deuda nueva
                 de Armá tu plan, onbData.hw) es igual en la app y en la v7.115, sin aviso.
  c27_tecleado   6bu.15 punto 27 · «650 mil» tecleado letra por letra en eEss deja «650», sin aviso, y guarda 650 (como la v7.115).
 Mutantes que matan los controles (copias de la v7.115, ver el informe): rechazar «Total a pagar: 12.500» (c18_montos), rechazar «Saldo - 12.500»
 (c18_montos), amtNorm que lee «60.000,50» como 6,000,050 (c18_montos), borrar el campo al teclear una letra (c27_tecleado).

Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/bu_pegar.py   (APPDIR=copia; V115=carpeta)
Solo Chromium; no comprobado en iPhone (pegar en Safari, el dictado y la rueda del teclado).
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402
import _campos as K  # noqa: E402

PEGADO = '210 mil'
MALAS = ['abc', 'diecinueve', '650 mil', '1,5 millones', '150k', '150 K', '-5000', '−5000', '₡-5000', '1e9', '0x1F', '325000+325000', '１２３', '½',
         '=1+1', "1'000.000", '²', '2E6', 'millón', '150.000 y 200.000']
BUENAS = ['Total a pagar: 12.500', 'Saldo: ₡350.000', 'Monto 25.000', 'Saldo - 12.500', '5M', '650.000', '₡650.000', '¢650.000', 'CRC 12.500,00',
          '12.500,00 colones', '₡350.000.', '60.000,50', '.5', '\t12.500\n']


def tiene(avisos, texto):
    return any(texto in (a or '') for a in avisos)


async def fila_pegar(b, f, lang='es', W=390, modo='pegar', pegado=PEGADO):
    """Un renglón del punto 1: (R parcial, errores)."""
    R = {}
    ctx, pg, errs = await K.preparar(b, f, lang=lang, W=W)
    antes = await C.valor(pg, f['sel'])
    e0 = await pg.evaluate("()=>JSON.stringify((S.earned||[]).slice().sort())")
    t0 = await C.ahora(pg)
    v = await (C.pegar(pg, f['sel'], pegado) if modo == 'pegar' else C.componer(pg, f['sel'], pegado))
    await C.esperar(pg, 250)
    av = await K.aviso(pg, f, t0)
    e1 = await pg.evaluate("()=>JSON.stringify((S.earned||[]).slice().sort())")
    pre = f"{f['nombre']}_{lang}_{W}" + ('' if modo == 'pegar' else '_componer')
    C.ok(R, f'{pre}_el_campo_queda_como_antes', v == antes, {'antes': antes, 'despues': v})
    C.ok(R, f'{pre}_sale_num_bad_en_{f["aviso"]}', tiene(av, C.tx('num_bad', lang)), av)
    C.ok(R, f'control_{pre}_lo_pegado_no_cambia_S_earned', e0 == e1)
    await f['guardar'](pg)
    g = await pg.evaluate(f['leer'])
    C.ok(R, f'{pre}_guardar_guarda_lo_que_se_ve', g is not None and abs(g - K.numero(antes)) < .005, {'guardado': g, 'se_veia': antes})
    await ctx.close()
    return R, errs


def c_p1(f):
    async def fn(b):
        R, errs = await fila_pegar(b, f)
        R['errores'] = errs
        return R
    return fn


async def c_p1_en(b):
    R = {}
    for nm in ('onbIn_paso2', 'dBal', 'sEss', 'fAmt'):
        r, errs = await fila_pegar(b, K.POR_NOMBRE[nm], lang='en', W=320)
        R.update(r); R['errores_' + nm] = errs
    return R


async def c_p1_componer(b):
    R = {}
    for nm in ('sEss', 'dBal', 'wBal'):
        r, errs = await fila_pegar(b, K.POR_NOMBRE[nm], modo='componer')
        R.update(r); R['errores_' + nm] = errs
    return R


def c_p2(nm):
    async def fn(b):
        R = {}
        f = K.POR_NOMBRE[nm]
        ctx, pg, errs = await K.preparar(b, f)
        for x in MALAS:
            await f['ir'](pg)
            await pg.fill(f['sel'], K.antes_de(nm)); await C.esperar(pg, 100)
            antes = await C.valor(pg, f['sel'])
            t0 = await C.ahora(pg)
            v = await C.pegar(pg, f['sel'], x)
            await C.esperar(pg, 200)
            av = await K.aviso(pg, f, t0)
            k = x.encode('unicode_escape').decode().replace('\\', 'u')[:24]
            C.ok(R, f'{nm}_{k}_no_entra', v == antes, {'pegado': x, 'antes': antes, 'despues': v})
            C.ok(R, f'{nm}_{k}_num_bad', tiene(av, C.tx('num_bad')), {'pegado': x, 'avisos': av})
            await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}"); await C.esperar(pg, 250)
        R['errores'] = errs; await ctx.close()
        return R
    return fn


async def pegar_y_guardar(b, carpeta, nm, x):
    f = K.POR_NOMBRE[nm]
    ctx, pg, errs = await K.preparar(b, f, carpeta=carpeta)
    t0 = await C.ahora(pg)
    v = await C.pegar(pg, f['sel'], x, todo=True)
    av = await K.aviso(pg, f, t0)
    await f['guardar'](pg)
    s = await pg.evaluate("()=>{const o=JSON.parse(JSON.stringify(S));delete o.bkAt;delete o.nudge;return JSON.stringify(o)}")
    av += await C.toasts(pg, t0)
    await ctx.close()
    return v, s, av, errs


def sin_achwait(t):
    """v7.116 · spec 6bx.5 c (116-Q32, 116-Q39): S.achWait, los logros que esperan su aviso en este teléfono, es una clave nueva de S. Se quita antes de
    comparar con la v7.115, y solo si tiene la forma del spec: una lista de id que están en S.earned, sin repetidos. Si no, queda y la comparación falla."""
    o = json.loads(t)
    w = o.get('achWait')
    if 'achWait' in o and isinstance(w, list) and all(isinstance(x, str) and x in (o.get('earned') or []) for x in w) and len(set(w)) == len(w):
        del o['achWait']
    return json.dumps(o, ensure_ascii=False), w


def sin_pro_v8(t):
    """v8 · spec 6v8.45 («Sin PRO»): el PRO queda siempre prendido y se guarda como S.pro = {on: true, g: [], q: {on: false, a: 0}} con
    S.proTour = 1 en un teléfono nuevo. Se quitan antes de comparar con la v7.115 solo si tienen exactamente esa forma; si no, quedan y la
    comparación falla."""
    o = json.loads(t)
    if o.get('pro') == {'on': True, 'g': [], 'q': {'on': False, 'a': 0}} and o.get('proTour', 1) == 1:
        del o['pro']; o.pop('proTour', None)
    return json.dumps(o, ensure_ascii=False)


async def c18_montos(b):
    R = {}
    for nm in ('sEss', 'dBal'):
        for x in BUENAS:
            k = x.encode('unicode_escape').decode().replace('\\', 'u')[:24]
            va, sa, aa, ea = await pegar_y_guardar(b, C.APPDIR, nm, x)
            vv, sv, avv, ev = await pegar_y_guardar(b, C.v115(), nm, x)
            sa, wa = sin_achwait(sa); sv, wv = sin_achwait(sv)   # v7.116 · 6bx.5 c: achWait (la v7.115 no la tiene)
            sa = sin_pro_v8(sa)   # v8 · 6v8.45 «Sin PRO» (Wil 19 nov 23:26Z): la app guarda el PRO prendido; la v7.115 no lo tiene
            R[f'info_{nm}_{k}_achWait'] = {'app': wa, 'v115': wv}
            C.ok(R, f'control_{nm}_{k}_S_igual_a_la_v7115', sa == sv, {'campo_app': va, 'campo_v115': vv})
            C.ok(R, f'control_{nm}_{k}_sin_num_bad', not tiene(aa, C.tx('num_bad')), aa)
            R[f'errores_{nm}_{k}'] = ea + ev
    return R


async def tasa(b, carpeta, x):
    ctx, pg, errs = await C.abrir(b, K.base(), carpeta=carpeta)
    await K.wiz_paso1(pg)
    t0 = await C.ahora(pg)
    v = await C.pegar(pg, '#wApr', x, todo=True)
    await K.clic(pg, '.wiz [data-action=wiz-add]')
    d = await pg.evaluate("()=>JSON.stringify((wiz&&wiz.debts||[]).filter(x=>x.name==='Préstamo Nuevo').map(x=>{const o={...x};delete o.id;return o}))")
    av = [await C.linea(pg, 'wErr')] + await C.toasts(pg, t0)
    await ctx.close()
    return v, d, av, errs


async def horas_otro(b, carpeta, x):
    ctx, pg, errs = await C.abrir(b, None, carpeta=carpeta)
    await K.onb_hasta(pg, 4)
    await pg.fill('#onbIn', '900,000')
    if await pg.evaluate("()=>document.querySelector('#onbDay').tagName==='SELECT'"):
        await pg.select_option('#onbDay', '15')
    else:
        await pg.fill('#onbDay', '15')
    await K.clic(pg, '[data-action=onb-next]', 400)
    await K.clic(pg, '[data-action=onb-hw-other]', 400)
    t0 = await C.ahora(pg)
    v = await C.pegar(pg, '#onbIn', x)
    await K.clic(pg, '[data-action=onb-next]', 400)
    r = await pg.evaluate("()=>({paso:onbStep,hw:onbData.hw})")
    av = [await C.linea(pg, 'onbErr')] + await C.toasts(pg, t0)
    await ctx.close()
    return v, r, av, errs


async def c18_tasa_horas(b):
    R = {}
    for x in ('36,48', '36% anual'):
        va, da, aa, ea = await tasa(b, C.APPDIR, x)
        vv, dv, av, ev = await tasa(b, C.v115(), x)
        C.ok(R, f'control_wApr_{x.replace(" ", "_")}_igual_a_la_v7115', da == dv and da != '[]', {'app': da, 'v115': dv})
        C.ok(R, f'control_wApr_{x.replace(" ", "_")}_sin_aviso', not tiene(aa, C.tx('rate_bad')) and not tiene(aa, C.tx('num_bad')), aa)
        R['errores_' + x] = ea + ev
    va, ra, aa, ea = await horas_otro(b, C.APPDIR, '40 horas')
    vv, rv, av, ev = await horas_otro(b, C.v115(), '40 horas')
    C.ok(R, 'control_horas_otro_40_horas_igual_a_la_v7115', ra == rv and ra.get('hw') == 40, {'app': ra, 'v115': rv})
    C.ok(R, 'control_horas_otro_40_horas_sin_aviso', not tiene(aa, C.tx('num_bad')) and not any(aa), aa)
    R['errores_horas'] = ea + ev
    return R


async def c27_tecleado(b):
    R = {}
    f = K.POR_NOMBRE['eEss']
    for quien, carpeta in (('app', C.APPDIR), ('v115', C.v115())):
        ctx, pg, errs = await C.abrir(b, f['est'], carpeta=carpeta)
        await f['ir'](pg)
        t0 = await C.ahora(pg)
        await C.escribir(pg, '#eEss', '650 mil')
        v = await C.valor(pg, '#eEss')
        av = await C.toasts(pg, t0)
        await f['guardar'](pg)
        g = await pg.evaluate(f['leer'])
        C.ok(R, f'control_{quien}_650_mil_tecleado_deja_650', v == '650', v)
        C.ok(R, f'control_{quien}_sin_aviso', not tiene(av, C.tx('num_bad')), av)
        C.ok(R, f'control_{quien}_guarda_650', g == 650, g)
        R['errores_' + quien] = errs; await ctx.close()
    return R


CASOS = [(f'p1_{f["nombre"]}', c_p1(f)) for f in K.FILAS] + [('p1_en_320', c_p1_en), ('p1_componer', c_p1_componer)] + \
        [(f'p2_{nm}', c_p2(nm)) for nm in ('sEss', 'dBal', 'pTotal')] + [('c18_montos', c18_montos), ('c18_tasa_horas', c18_tasa_horas), ('c27_tecleado', c27_tecleado)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/bu_pegar.py (spec 6bu.2, 6bu.3; 6bu.15 puntos 1, 2, 18 y 27)')
