"""gratis.py · prueba independiente de la v7.87 (spec «## 6ad, v7.87» · anotar gastos y ver cuánto te queda pasan a gratis).

Qué mide (6ad.8), en 10 casos:
  g01-bgstate     bgState() trae on, ok, card, M, Sg, O, X, G como manda 6ad.2 en los 4 casos (PRO sí o no × grupos válidos sí o no) y con
                  salario 0 o lo básico 0; tipos (booleanos de verdad); leftNow() = free − G.
  g02-apagado     PRO apagado: los números del caso de 6ad.2 (₡279,100 / ₡250,000 / «No alcanza por ₡50,000» / Casa y Comida pasadas / se pasa del
                  todo) con el PRO prendido o apagado, con grupos o sin ellos; anotar a mano y pegar bajan lo que dice el modelo; «Lo que anotaste ›»
                  lista lo del período del más nuevo al más viejo, cada fila abre el gasto, se cambia el grupo y se quita (estado sin S.pro de partida).
  g03-azar        N estados al azar (semilla 787; V787_N, por defecto 220; la cobertura se exige desde 100): día de pago, hoy, colones y dólares, ES y EN,
                  PRO prendido o apagado, grupos válidos / que no suman / en cero / sin grupos / sin S.pro, sin salario o sin lo básico, deudas, gastos
                  de antes, de dentro y de después del período, quincena prendida o no. Se compara «Lo que te queda», «Por día», Hoy, «Tu mes», la
                  tarjeta, bgState(), «Lo que anotaste», «Pegar», «Anotar a mano», la fila del PRO y la quincena con el modelo.
  g04-invariante  6ad.2 «Invariante»: con los mismos gastos (V787_N2 pares, por defecto 140, ≥100, hoy distinto), «Lo que te queda», «Por día», Hoy,
                  «Tu mes» y la quincena son iguales con el PRO prendido (grupos válidos que suman lo básico) y apagado. Se compara ANTES de tocar
                  «Guardar» (6ad.8/N3); en g06 se toca «Guardar» y se ve lo que cambia (B8).
  g05-quincena    las dos cajitas suman siempre «Lo que te queda» (±₡0,50) con el PRO prendido o apagado: los casos de C1 con números escritos a mano (5)
                  (31 oct con pago el 31; 16 oct con pago el 30; 15 oct con pago el 24; una mitad pasada de la mitad de lo básico), cada uno con
                  PRO + grupos, PRO sin grupos y PRO apagado; 150 al azar (con deudas algunos: ahí solo la suma); la hoja de la quincena (fila de lo gastado
                  = G con el nombre de B7, sin «desde el 1», solo con G > 0).
  g06-sin-grupos  PRO prendido sin grupos: tarjeta con número, barra y «Repartí lo básico en grupos ›»; la puerta abre «Cuánto va a cada grupo» con «Hoy
                  tenés {ess} de lo básico.»; guardar montos que suman lo básico no mueve «Lo que te queda» (invariante); guardar otros cambia lo básico (B8).
  g07-puertas     la puerta de «Lo básico» sin el PRO abre la hoja corta (campo de lo básico, «Guardar», fila «Presupuesto por grupo» → hoja del PRO);
                  con el PRO prendido lleva a la tarjeta; en las 4 pestañas con lo básico en 0.
  g08-casos-6ad7  6ad.7: PRO apagado con la quincena prendida de antes (apagar con el botón no toca q.on; las cajitas siguen); prender el PRO sin
                  grupos; apagar con gastos anotados (siguen contando); estado SIN S.pro (y con S.pro raro): Tu plata y Hoy no se caen, sin errores de
                  consola; la hoja del salario pregunta «¿Cada cuánto te pagan?» a todos y guarda la quincena sin S.pro; los consejos de Tu plata.
  g09-textos      6ad.5 en ES y EN (I18N) con el texto exacto, paridad de claves y {marcadores}, y en pantalla; los textos viejos ya no salen.
  g10-galeria     440 × 956, de día y de noche: PRO prendido y apagado, con y sin grupos, «No alcanza», «Te pasaste», quincena, sin datos, y las hojas
                  (lo que anotaste, un gasto, el PRO, la quincena). Capturas en /tmp/claude-0/v787s/galeria/ (V787_GALERIA=carpeta para cambiarla; nunca en
                  el repo). Nada se sale de la pantalla (ni a los lados ni cortado) y cada estado se compara con el modelo.
  g11-frase-del-16 6ad.2 nota E (Wilmer, tarjeta 1 nov 11:16:56Z, «Arreglalo ok»; antes «La frase de la quincena desde el 16», 10:11:41Z): desde el 16, G se reparte
                  por la fecha de cada gasto (G1 de L al 15 la primera, G2 el resto la segunda); q1' = q1 − G1, q2' = q2 − G2; «Pasá…» con q1' y q2' (N9) todos los
                  días; «Esta quincena no alcanza…» no sale del 16 al fin de mes; la hoja trae en cada caja su fila de G (nombre de B7 con su parte) solo si es > 0 y
                  «Queda» con q1' o q2'; del 1 al 15 todo como siempre. 31 casos a mano (los ejemplos del spec, gasto solo antes / solo después / en las dos, los tres
                  nombres, día de pago a mitad de mes con gastos del mes pasado, pago el 15 y el 16 con la ventana vacía, el borde 15/16, q1' + q2' = lo que te queda) con
                  PRO apagado, sin grupos y con grupos, debajo de las cajitas y en la hoja; 120 estados al azar con h = 2 y G > 0 (la hoja en la mitad) y 60 con h = 1.
Controles (para que no pase sin medir): cada caso exige cobertura (que el azar haya tocado cada rama); el modelo `modelo87` y `quincena87` están
escritos desde 6ad.2 y 6u.2, NUNCA leídos de la pantalla; los números de los casos fijos están escritos a mano en la prueba (no salen del modelo);
`monthParts()` solo da las cinco partes del plan (6ad no las cambia) y se controla que `ess` e `inc` sean lo del estado y `paydays()` el período
del modelo. Cada caso cuenta sus comprobaciones (`_comprobaciones`). Tiene que FALLAR con la v7.86 y PASAR con la v7.87.

Supuestos (nombrados, regla 12):
  · Reloj fijo (28 oct 2026, 10:00 en Costa Rica, o el del caso); `reduced_motion='reduce'` (hacer_nueva de la v7.80), así que no se prueban animaciones.
  · Hoy, `pfQ1`/`pfQ2`, `moneyCard`, `bgCard` y `mnTot`/`bgMore` son los ids del contrato de 6u/6ad; la fila «Lo que anotaste» se reconoce por el texto
    de `bg_all_row` dentro de #bgCard y debajo de la barra grande; las hojas se reconocen por sus textos (6u.5/6ad.5), no por sus ids.
  · «Pegar» pone el gasto en «Otros» (la pantalla lo dice: 6ad.1 «Lo anotado en Otros»); el modelo lee `k` de lo guardado, no lo adivina.
  · Sin tarjeta (sin salario o sin lo básico) el spec no dice si hay cajitas de la quincena: no se exige nada de ellas.
  · Con deudas, las cajitas de la quincena no se calculan en la prueba (N6 con pesos de pagos): solo se exige que sumen «Lo que te queda».
  · Para «Cuánto va a cada grupo» se usan los campos `input[data-amt]` de la hoja en el orden de D1.
No comprobado en iPhone (ni en Safari): solo Chromium del contenedor, con la letra que haya (corré también con FONTCONFIG_FILE=$PWD/letra-angosta.conf desde pruebas/).

Uso (desde pruebas/ o desde cualquier lado):
  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v787/gratis.py [carpeta-de-la-app]     # por defecto ../../app; APP=carpeta también
  SOLO=g04 python v787/gratis.py /tmp/claude-0/w787-antes/app        # uno o varios (coma) · V787_N=40 V787_N2=30 para algo más corto (la cobertura se exige desde 100)
Cada caso imprime un JSON (ok_* booleanos, info_* datos, _resultado, _comprobaciones); al final, un resumen y `assert` (código de salida distinto de 0 si algo falla).
"""
import os as _o_pegar  # v7.100 (spec 6az.8): «Pegar lo del banco» escondido en la beta; esta prueba lo enciende con window.HC_PEGAR
for _k in ('V764_INIT', 'V780_INIT', 'V790_INIT'):
    _o_pegar.environ.setdefault(_k, _o_pegar.path.join(_o_pegar.path.dirname(_o_pegar.path.abspath(__file__)), *(['..'] if _o_pegar.path.basename(_o_pegar.path.dirname(_o_pegar.path.abspath(__file__))) != 'pruebas' else []), 'pegar_init.js'))
import asyncio, copy, json, os, random, sys, time, traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _g787 import *  # noqa: E402,F401,F403
import _g787 as G  # noqa: E402
from _v780 import vigilar, resultado, SOLO, LETRA  # noqa: E402

GALERIA = os.environ.get('V787_GALERIA', '/tmp/claude-0/v787s/galeria')
N_AZAR = int(os.environ.get('V787_N', '220'))
N_PARES = int(os.environ.get('V787_N2', '140'))
W, H = 440, 956


def gs_(s):
    return ((s.get('pro') or {}).get('g')) or []


def S_(pg):
    return pg.evaluate("()=>JSON.parse(JSON.stringify(S))")


async def cerrar(pg):
    await U.cerrar_todo(pg, 200)


def grupos_fijos(montos):
    return grp_de(montos)


G800 = {'casa': 300000, 'comida': 250000, 'pasajes': 100000, 'familia': 60000, 'gustos': 90000}   # Σ = 800,000


def est6ad(on=False, grp=None, gastos=(), pro=True, q=None, **k):
    """El estado de 6ad.2: salario ₡1,150,000, lo básico ₡800,000, ahorro ₡100,000 al mes, día de pago 24: free = ₡250,000; hoy 28 oct (período 24 oct a 24 nov)."""
    e = est_base(grp=grp_de(grp) if grp else None, gastos=list(gastos), on=on, q=q, **k)
    if not pro:
        e.pop('pro', None)
    return e


def firma(rd, r2, hoy_rd):
    """Lo que no puede cambiar al prender o apagar el PRO con los mismos gastos (6ad.2 «Invariante»)."""
    mc = rd['queda'] or {}
    return {'queda': mc.get('big'), 'rotulo': mc.get('eb'), 'pordia': (rd['pordia'] or {}).get('num'), 'hoy': (hoy_rd or {}).get('num'),
            'tot': (rd['mes'] or {}).get('tot'), 'bgMore': ((rd['mes'] or {}).get('bgMore') or {}).get('monto'),
            'q1': (rd['quin'] or {}).get('q1'), 'q2': (rd['quin'] or {}).get('q2'), 'frase': r2['frase'] if rd['quin'] else None,
            'G': rd['bgState'].get('G') if isinstance(rd['bgState'], dict) else None}


# ================================================================ g01
async def g01(nueva):
    R = {}
    ctx, pg, errs = await nueva(W, H, est6ad())
    D = await diccionario(pg)
    gs = [gasto(1, '2026-10-26', 100000, 'casa'), gasto(2, '2026-10-26', 50000, 'comida'), gasto(3, '2026-10-27', 30000, 'otros', 'tele'),
          gasto(4, '2026-10-20', 999000, 'comida', 'de antes')]            # el 20 es antes del día de pago (24): no cuenta (B4)
    hoy = hoy_de(RELOJ)
    for inc, ess in ((1150000, 800000), (0, 800000), (1150000, 0), (0, 0)):
        for on in (True, False):
            for grpv in (True, False):
                grp = None
                if grpv:
                    grp = G800 if ess == 800000 else {'casa': 0, 'comida': 0, 'pasajes': 0, 'familia': 0, 'gustos': 0}
                e = est6ad(on=on, grp=grp, gastos=gs, salary=inc, essentials=ess)
                etq = f'[inc {inc} ess {ess} PRO {"sí" if on else "no"} grupos {"sí" if grpv else "no"}] '
                await aplicar_estado(pg, e, RELOJ, tab='savings')
                mp = await partes(pg)
                m = modelo87(e, hoy, mp)
                bs = await pg.evaluate("()=>bgState()")
                lq = await pg.evaluate("()=>({left:leftNow(),free:freeCash()})")
                # K134 · Sin PRO (6v8.45): on es true aunque se haya guardado apagado, y ok sale solo de los grupos; las cifras no cambian
                for k, esp in (('on', True if SIN_PRO else on), ('ok', (SIN_PRO or on) and grpv and ess == 800000 and inc > 0), ('card', inc > 0 and ess > 0), ('M', 800000 if ess else 0),
                               ('Sg', 150000), ('O', 30000), ('X', (800000 if ess else 0) - 150000), ('G', 30000 if (inc > 0 and ess > 0) else 0)):
                    # los números del lado derecho están escritos a mano en la prueba (arriba); el modelo debe estar de acuerdo
                    ok(R, 'bgState_a_mano', bs.get(k) == esp and type(bs.get(k)) is type(esp), lambda k=k, esp=esp, bs=bs: f"{etq}{k}: {bs.get(k)!r} ≠ {esp!r}")
                    ok(R, 'modelo_de_acuerdo_con_lo_escrito', m[k] == esp, lambda k=k, esp=esp, m=m: f"{etq}el modelo dice {k} = {m[k]!r} y lo escrito {esp!r}")
                ok(R, 'bgState_claves', all(k in bs for k in ('on', 'ok', 'card', 'M', 'Sg', 'O', 'X', 'G')), f'{etq}faltan claves en {sorted(bs)}')
                ok(R, 'leftNow', lq['left'] == lq['free'] - bs['G'], lambda: f"{etq}leftNow() {lq['left']} ≠ freeCash() {lq['free']} − G {bs['G']}")
                ok(R, 'free_sin_G', lq['free'] == m['free'], lambda: f"{etq}freeCash() {lq['free']} ≠ {m['free']} (inc − ess − fund)")
    R['errores'] = errs
    await ctx.close()
    return R


# ================================================================ g02
async def g02(nueva):
    R = {}
    ctx, pg, errs = await nueva(W, H, est6ad())
    D = await diccionario(pg)
    T = lambda k, **v: tx6(D, 'es', k, **v)   # noqa: E731
    hoy = hoy_de(RELOJ)

    async def rev(e, etq, aplicar=True):
        dif, m, Q, rd, r2, hoy_rd, est = await revisar87(pg, e, RELOJ, D, etiqueta=etq, aplicar=aplicar)
        volcar(R, dif, 'g02')
        return dif, m, Q, rd, r2, hoy_rd

    # -- A. los números del caso de 6ad.2, escritos a mano
    base5 = {'casa': 200000, 'comida': 130000, 'pasajes': 40000, 'familia': 52000, 'gustos': 98900}      # Σ = 520,900
    gs5 = gastos_de(base5, '2026-10-26')
    for on, grpv in ((False, False), (True, False), (True, True), (False, True)):
        etq = f'[PRO {"sí" if on else "no"} grupos {"sí" if grpv else "no"}] '
        # A1 · ₡520,900 en los 5 grupos y nada en Otros
        e = est6ad(on=on, grp=G800 if grpv else None, gastos=gs5)
        dif, m, Q, rd, r2, hoy_rd = await rev(e, etq + 'A1 ')
        ok(R, 'A1_tarjeta', rd['card'] and card_de(rd)['big'] == '₡279,100', lambda: f"{etq}tarjeta {rd['card'] and card_de(rd)['big']!r} ≠ ₡279,100")
        ok(R, 'A1_te_quedan_de', rd['card'] and 'te quedan de ₡800,000' in card_de(rd)['texto'], lambda: f"{etq}{rd['card'] and card_de(rd)['texto']!r}")
        ok(R, 'A1_queda', rd['queda']['big'] == '₡250,000' and rd['queda']['eb'] == T('mn_left_eb'), lambda: f"{etq}Lo que te queda {rd['queda']}")
        ok(R, 'A1_G', rd['bgState']['G'] == 0, lambda: f"{etq}G {rd['bgState']['G']}")
        ok(R, 'A1_hoy', hoy_rd['num'] == '₡250,000', lambda: f"{etq}Hoy {hoy_rd}")
        if not grpv:
            ok(R, 'A1_lo_anotado', any('Lo que anotaste' in b['t'] and '₡520,900' in b['t'] for b in r2['btns']), lambda: f"{etq}{[b['t'] for b in r2['btns']][:12]}")
        # A2 · una tele de ₡300,000 en «Otros»
        e2 = est6ad(on=on, grp=G800 if grpv else None, gastos=gs5 + [gasto(9, '2026-10-27', 300000, 'otros', 'tele')])
        dif, m, Q, rd, r2, hoy_rd = await rev(e2, etq + 'A2 ')
        ok(R, 'A2_tarjeta_igual', rd['card'] and card_de(rd)['big'] == '₡279,100', lambda: f"{etq}tarjeta {rd['card'] and card_de(rd)['big']!r}")
        ok(R, 'A2_no_alcanza', rd['queda']['big'] == '₡50,000' and rd['queda']['eb'] == T('mn_short'), lambda: f"{etq}{rd['queda']}")
        ok(R, 'A2_G', rd['bgState']['G'] == 300000, lambda: f"{etq}G {rd['bgState']['G']}")
        ok(R, 'A2_sin_por_dia', rd['pordia'] is None, lambda: f"{etq}Por día {rd['pordia']}")
        ok(R, 'A2_hoy', hoy_rd['num'] == 'No alcanza por ₡50,000', lambda: f"{etq}Hoy {hoy_rd}")
        mes = rd['mes']
        ok(R, 'A2_tumes', mes['tot']['monto'] == '₡50,000' and mes['tot']['nombre'] == T('mn_short') and mes['bgMore']
           and mes['bgMore']['monto'] == '−₡300,000' and T('bg_other') in mes['bgMore']['texto'], lambda: f"{etq}{mes['tot']} {mes['bgMore']}")
        # A3 · Casa en ₡600,000 y Comida en ₡100,000: Sg ₡700,000, G = 0, con grupos o sin ellos
        e3 = est6ad(on=on, grp=({'casa': 500000, 'comida': 300000, 'pasajes': 0, 'familia': 0, 'gustos': 0} if grpv else None),
                    gastos=[gasto(1, '2026-10-26', 600000, 'casa'), gasto(2, '2026-10-26', 100000, 'comida')])
        dif, m, Q, rd, r2, hoy_rd = await rev(e3, etq + 'A3 ')
        ok(R, 'A3_G_cero', rd['bgState']['G'] == 0 and rd['bgState']['Sg'] == 700000, lambda: f"{etq}{rd['bgState']}")
        ok(R, 'A3_queda_igual', rd['queda']['big'] == '₡250,000', lambda: f"{etq}{rd['queda']}")
        # A4 · se pasa del todo (sin grupos o con grupos cuya suma es lo básico): Sg ₡900,000 de ₡800,000
        e4 = est6ad(on=on, grp=G800 if grpv else None, gastos=[gasto(1, '2026-10-26', 900000, 'comida')])
        dif, m, Q, rd, r2, hoy_rd = await rev(e4, etq + 'A4 ')
        ok(R, 'A4_G_100000', rd['bgState']['G'] == 100000, lambda: f"{etq}G {rd['bgState']['G']}")
        ok(R, 'A4_queda_150000', rd['queda']['big'] == '₡150,000', lambda: f"{etq}{rd['queda']}")
        ok(R, 'A4_tarjeta_menos', rd['card'] and card_de(rd)['big'] == '−₡100,000' and 'te pasaste de ₡800,000' in card_de(rd)['texto'], lambda: f"{etq}{rd['card'] and card_de(rd)['texto']!r}")
        ok(R, 'A4_fila_pasaste', rd['mes']['bgMore'] and T('bg_over_row') in rd['mes']['bgMore']['texto'] and rd['mes']['bgMore']['monto'] == '−₡100,000', lambda: f"{etq}{rd['mes']['bgMore']}")

    # -- B. la persona anota: estado sin S.pro (nunca abrió el PRO), PRO apagado
    e = est6ad(pro=False)
    await aplicar_estado(pg, e, RELOJ, tab='savings')
    dif, m, Q, rd, r2, hoy_rd = await rev(e, 'B0 ', aplicar=False)
    ok(R, 'B0_tarjeta_sola', rd['card'] and card_de(rd)['big'] == '₡800,000' and not any('Lo que anotaste' in b['t'] for b in r2['btns']), lambda: f"{rd['card']}")
    ok(R, 'B0_botones', any('Anotar a mano' in b['t'] for b in r2['btns']) and any('Pegar lo del banco' in b['t'] for b in r2['btns']), lambda: [b['t'] for b in r2['btns']])

    async def anotar(grupo, monto):
        a = await anotar_un_gasto(pg)
        b = await U.tocar(pg, grupo, dentro='#sheet')
        c = await U.escribir(pg, 0, str(monto))
        d = await U.tocar(pg, 'Anotar', dentro='#sheet')
        await esperar(pg, 400)
        await cerrar(pg)
        return a and b and c and d

    ok(R, 'B1_anotar_comida', await anotar('Comida', 150000))
    s = await S_(pg)
    ok(R, 'B1_guardado', isinstance(s.get('pro'), dict) and len(gs_(s)) == 1 and gs_(s)[0]['a'] == 150000 and gs_(s)[0]['k'] == 'comida'
       and (s['pro'].get('on') is True if SIN_PRO else s['pro'].get('on') is not True), lambda: s.get('pro'))   # K134 · Sin PRO: la capa 69 lo dejó prendido; antes, anotar no lo prendía
    dif, m, Q, rd, r2, hoy_rd = await rev(None, 'B1 ', aplicar=False)
    ok(R, 'B1_tarjeta_baja', card_de(rd)['big'] == '₡650,000' and rd['queda']['big'] == '₡250,000', lambda: f"{card_de(rd)['big']} {rd['queda']}")
    ok(R, 'B1_lo_anotaste', any('Lo que anotaste' in b['t'] and '₡150,000' in b['t'] for b in r2['btns']), lambda: [b['t'] for b in r2['btns']])

    ok(R, 'B2_anotar_otros', await anotar('Otros', 300000))
    dif, m, Q, rd, r2, hoy_rd = await rev(None, 'B2 ', aplicar=False)
    # 250,000 − 300,000 = −50,000 → «No alcanza por ₡50,000»
    ok(R, 'B2_no_alcanza', rd['queda']['big'] == '₡50,000' and rd['queda']['eb'] == T('mn_short') and hoy_rd['num'] == 'No alcanza por ₡50,000' and rd['pordia'] is None,
       lambda: f"{rd['queda']} {hoy_rd} {rd['pordia']}")
    ok(R, 'B2_tarjeta_no_se_mueve_con_otros', card_de(rd)['big'] == '₡650,000', lambda: card_de(rd)['big'])

    # -- pegar lo del banco: un comercio nuevo cae en «Otros» (6ad.1 «lo anotado en Otros») y «Otros» no mueve el número grande de la tarjeta (X = M − Sg)
    big_antes = card_de(rd)['big']
    await tocar_pegar(pg)
    await U.escribir(pg, 0, 'BAC: compra por ₡15,250 en AUTOMERCADO')
    await U.tocar(pg, 'Anotar', dentro='#sheet')
    await esperar(pg, 400)
    await cerrar(pg)
    s = await S_(pg)
    pegados = [x for x in gs_(s) if x.get('src') == 'pegado']
    ok(R, 'B3_pegar_guarda', len(pegados) == 1 and pegados[0]['a'] == 15250, lambda: pegados)
    ok(R, 'B3_pegar_va_a_otros', len(pegados) == 1 and pegados[0]['k'] == OTROS, lambda: f"un comercio nuevo pegado cayó en {[x['k'] for x in pegados]} y debe ir a «otros»")
    dif, m, Q, rd, r2, hoy_rd = await rev(None, 'B3 ', aplicar=False)
    ok(R, 'B3_pegar_baja_lo_que_dice_el_modelo', rd['bgState']['G'] == m['G'] and rd['bgState']['Sg'] + rd['bgState']['O'] == 150000 + 300000 + 15250, lambda: f"{rd['bgState']} {m['G']}")
    ok(R, 'B3_pegar_no_mueve_el_numero_grande', big_antes == '₡650,000' and card_de(rd)['big'] == big_antes, lambda: f"la tarjeta decía {big_antes!r} y después de pegar dice {card_de(rd)['big']!r}")
    ok(R, 'B3_lo_anotaste_suma', any('Lo que anotaste' in b['t'] and '₡465,250' in b['t'] for b in r2['btns']), lambda: [b['t'] for b in r2['btns']])

    # -- «Lo que anotaste ›»: la lista, cada fila abre el gasto, se cambia el grupo, se quita
    gs = [gasto(1, '2026-10-24', 11000, 'comida', 'tienda-a'), gasto(2, '2026-10-25', 22000, 'casa', 'tienda-b'), gasto(3, '2026-10-27', 33000, 'otros', 'tienda-c'),
          gasto(4, '2026-10-26', 44000, 'gustos', 'tienda-d'), gasto(5, '2026-10-23', 99999, 'comida', 'tienda-antes'), gasto(6, '2026-10-29', 88888, 'casa', 'tienda-futuro')]
    e = est6ad(gastos=gs)
    dif, m, Q, rd, r2, hoy_rd = await rev(e, 'C0 ')
    ok(R, 'C0_fila', any('Lo que anotaste' in b['t'] and '₡110,000' in b['t'] for b in r2['btns']), lambda: [b['t'] for b in r2['btns']])
    ok(R, 'C1_abre_lista', await tocar_lo_anotado(pg))
    h = await U.hoja(pg)
    esp = sorted(m['cuenta'], key=lambda x: x['d'], reverse=True)
    ok(R, 'C1_titulo', 'Lo que anotaste' in h.get('titulo', '') and '₡110,000' in h.get('texto', ''), lambda: h.get('texto'))
    ok(R, 'C1_filas', [tokens(f['texto'])[-1] for f in h.get('filas', [])] == [din(x['a']) for x in esp], lambda: ([f['texto'] for f in h.get('filas', [])], [din(x['a']) for x in esp]))
    ok(R, 'C1_no_trae_fuera_del_periodo', not any('99,999' in f['texto'] or '88,888' in f['texto'] for f in h.get('filas', [])))
    # la fila de 'd' (₡44,000, gustos) abre la hoja del gasto
    ok(R, 'C2_abre_gasto', await U.tocar(pg, 'tienda-d', exacto=False))
    h = await U.hoja(pg)
    ok(R, 'C2_gasto_hoja', '₡44,000' in h.get('texto', '') and 'Quitar' in h.get('texto', '') and all(g in h.get('texto', '') for g in ('Casa', 'Comida', 'Otros')), lambda: h.get('texto'))
    # cambiar el grupo a «Casa»
    await U.tocar(pg, 'Casa', dentro='#sheet')
    s = await S_(pg)
    ok(R, 'C2_cambia_grupo', any(x['k'] == 'casa' for x in gs_(s) if x['m'] == 'tienda-d'), lambda: [x for x in gs_(s) if x['m'] == 'tienda-d'])
    # quitar
    ok(R, 'C3_quitar', await U.tocar(pg, 'Quitar', exacto=False, dentro='#sheet'))
    await U.confirmar(pg, 600)
    s = await S_(pg)
    ok(R, 'C3_quitado', not any(x['m'] == 'tienda-d' for x in gs_(s)) and len(gs_(s)) == 5, lambda: [x['m'] for x in gs_(s)])
    await cerrar(pg)
    dif, m, Q, rd, r2, hoy_rd = await rev(None, 'C4 ', aplicar=False)
    ok(R, 'C4_fila_baja', any('Lo que anotaste' in b['t'] and '₡66,000' in b['t'] for b in r2['btns']), lambda: [b['t'] for b in r2['btns']])
    # quitar todo lo del período: la fila «Lo que anotaste» desaparece
    await pg.evaluate("()=>{S.pro.g=S.pro.g.filter(x=>x.d<'2026-10-24'||x.d>'2026-10-28');save(true);render(true)}")
    await esperar(pg, 200)
    dif, m, Q, rd, r2, hoy_rd = await rev(None, 'C5 ', aplicar=False)
    ok(R, 'C5_sin_fila', not any('Lo que anotaste' in b['t'] for b in r2['btns']))

    # -- regla 6 (esc): nombres con HTML en «Lo que anotaste ›» (lista «all») y en la hoja del gasto: se ven como texto y no se ejecutan
    e = est6ad(on=False, gastos=gastos_hostiles())
    dif, m, Q, rd, r2, hoy_rd = await rev(e, 'X0 ')
    ok(R, 'X1_abre_lista', await tocar_lo_anotado(pg))
    v = await leer_xss(pg)
    ok(R, 'X1_lista_como_texto_y_sin_ejecutar', xss_ok(v), lambda: f'lista «all»: {v}')
    for nom, frag, ver_img, ver_b in (('img', 'onerror', True, False), ('b', '<b>x</b>', False, True)):
        ok(R, f'X2_abre_gasto_{nom}', await U.tocar(pg, frag, exacto=False, dentro='#sheet'))
        v = await leer_xss(pg)
        ok(R, f'X2_hoja_del_gasto_{nom}_como_texto_y_sin_ejecutar', xss_ok(v, ver_img, ver_b), lambda: f'hoja del gasto {nom}: {v}')
        await U.tocar(pg, 'Listo', exacto=False, dentro='#sheet')        # vuelve a la lista de donde se abrió
        await esperar(pg, 300)
        if not (await U.hoja(pg)).get('abierta') or 'Lo que anotaste' not in (await U.hoja(pg)).get('titulo', ''):
            await cerrar(pg); await tocar_lo_anotado(pg)
    await cerrar(pg)

    R['errores'] = errs
    await ctx.close()
    return R


# ================================================================ g03
async def g03(nueva):
    R = {}
    ctx, pg, errs = await nueva(W, H, est6ad())
    D = await diccionario(pg)
    rng = random.Random(787)
    cob = {}
    for i in range(N_AZAR):
        e, reloj, hoy = estado_azar87(rng, i)
        etq = f'[#{i} {hoy} pago {e["payday"]} {e["cur"]} {e["lang"]} PRO {"-" if "pro" not in e else ("sí" if e["pro"].get("on") else "no")}] '
        dif, m, Q, rd, r2, hoy_rd, _ = await revisar87(pg, e, reloj, D, etiqueta=etq)
        volcar(R, dif, 'g03')
        c = cob
        # K134 · Sin PRO: el modelo dice on siempre; la cobertura de «apagado» cuenta los estados GUARDADOS apagados (o sin S.pro), que la app ahora prende
        on_g = (isinstance(e.get('pro'), dict) and e['pro'].get('on') is True) if SIN_PRO else m['on']
        for k in (('card' if m['card'] else 'sin_tarjeta'), ('on' if on_g else 'off'), ('ok' if m['ok'] else 'sin_grupos_validos'), ('sin_S.pro' if 'pro' not in e else 'con_S.pro'),
                  ('G>0' if m['G'] > 0 else 'G=0'), ('O>0' if m['O'] > 0 else 'O=0'), ('X<0' if m['X'] < 0 else 'X>=0'), ('queda<0' if m['queda'] < 0 else 'queda>=0'),
                  ('quincena' if Q else 'sin_quincena'), ('dolar' if m['cur'] == '$' else 'colon'), e['lang'], ('con_deudas' if e['debts'] else 'sin_deudas')):
            c[k] = c.get(k, 0) + 1
        if m['card'] and not m['ok'] and on_g:
            c['PRO_sin_grupos'] = c.get('PRO_sin_grupos', 0) + 1
        if m['card'] and not on_g:
            c['PRO_apagado_con_tarjeta'] = c.get('PRO_apagado_con_tarjeta', 0) + 1
        if m['card'] and not on_g and m['G'] > 0:
            c['PRO_apagado_con_G'] = c.get('PRO_apagado_con_G', 0) + 1
        if Q and Q['exacta'] and Q['move'] is not None:
            c['frase_pasa'] = c.get('frase_pasa', 0) + 1
        if Q and Q['exacta'] and Q['short'] is not None:
            c['frase_no_alcanza'] = c.get('frase_no_alcanza', 0) + 1
        if Q and not on_g:
            c['quincena_con_PRO_apagado'] = c.get('quincena_con_PRO_apagado', 0) + 1
    R['info_cobertura'] = cob
    minimo = 3 if N_AZAR >= 100 else 0
    for k in ('card', 'sin_tarjeta', 'on', 'off', 'ok', 'sin_grupos_validos', 'sin_S.pro', 'G>0', 'O>0', 'X<0', 'queda<0', 'quincena', 'dolar', 'en', 'es', 'con_deudas',
              'PRO_sin_grupos', 'PRO_apagado_con_tarjeta', 'PRO_apagado_con_G', 'frase_pasa', 'frase_no_alcanza', 'quincena_con_PRO_apagado'):
        # 6ad.2 (frase desde el 16): «Esta quincena no alcanza…» solo sale del 1 al 15, así que con el azar son pocos; g11 trae los suyos
        pide = min(minimo, 1) if k == 'frase_no_alcanza' else minimo
        ok(R, 'cobertura_' + k.replace('>', 'mayor').replace('<', 'menor').replace('=', 'igual'), cob.get(k, 0) >= pide, f'solo {cob.get(k, 0)} estados con «{k}» (se piden {pide})')
    R['errores'] = errs
    await ctx.close()
    return R


# ================================================================ g04
async def g04(nueva):
    R = {}
    ctx, pg, errs = await nueva(W, H, est6ad())
    D = await diccionario(pg)
    rng = random.Random(7871)
    dias, n_q, n_G, n_ph = set(), 0, 0, 0
    for i in range(N_PARES):
        e, reloj, hoy = estado_azar87(rng, i, forzar={'tarjeta': True, 'grp': 'valida', 'on': True, 'pro': True, 'q': rng.random() < 0.6, 'gastos_n': rng.choice([3, 8, 15, 25])})
        if rng.random() < 0.5:
            # un grupo pasado a propósito (el invariante dice que un grupo pasado no cuenta aparte)
            gr = e['pro']['grp']
            top = max(gr, key=lambda x: x['a'])
            if top['a'] > 0:
                e['pro']['g'].append({'id': 'xx', 'd': iso(hoy), 'a': top['a'] + 7, 'k': top['id'], 'm': 'pasado', 'src': 'mano'})
        eoff = copy.deepcopy(e)
        if SIN_PRO:
            # K221 (Revisión, K198 detalle 2): sin «apagado», el invariante de 6ad.8 se mide contra grupos que no son válidos (6ad.2: «PRO prendido sin
            # grupos válidos»): en los pares, uno con grupos que suman lo básico + 1 y otro sin grupos, como sonda/app_igual.py de Revisión
            var = 'suma' if i % 2 == 0 else 'sin'
            if var == 'suma':
                eoff['pro']['grp'][0]['a'] += 1
            else:
                eoff['pro'].pop('grp', None)
        else:
            var = 'no'; eoff['pro']['on'] = False
        etq = f'[#{i} {hoy} pago {e["payday"]}] '
        d1, m1, Q1, rd1, r21, h1, _ = await revisar87(pg, e, reloj, D, etiqueta=etq + 'PRO sí ')
        d2, m2, Q2, rd2, r22, h2, _ = await revisar87(pg, eoff, reloj, D, etiqueta=etq + f'PRO {var} ')
        volcar(R, d1, 'g04_prendido'); volcar(R, d2, 'g04_apagado')
        f1, f2 = firma(rd1, r21, h1), firma(rd2, r22, h2)
        ok(R, 'iguales_prendido_y_apagado', f1 == f2, lambda: f'{etq}prendido {f1} ≠ apagado {f2}')
        ok(R, 'el_modelo_tambien_los_iguala', all(m1[k] == m2[k] for k in ('G', 'queda', 'pordia')), lambda: f"{etq}{m1['G']} {m2['G']}")
        if SIN_PRO:
            # K134 · Sin PRO (6v8.45): «apagado» no existe. K221 (Revisión, K198 detalle 2): antes se comparaba con el mismo estado guardado apagado,
            # que la capa 69 deja igual en pantalla, y con el mutante R1b ninguna cifra de g04 fallaba. Ahora el par es grupos válidos (ok) contra
            # grupos que no suman o sin grupos (no ok, 6ad.2), y la firma igual (arriba) es la del invariante de 6ad.8.
            ok(R, 'grupos_validos_es_ok', m1['ok'] and rd1['bgState']['ok'] is True, lambda: f'{etq}{m1["ok"]} {rd1["bgState"]["ok"]}')
            ok(R, f'grupos_{var}_no_es_ok', (not m2['ok']) and rd2['bgState']['ok'] is not True, lambda: f'{etq}{m2["ok"]} {rd2["bgState"]["ok"]}')
            ok(R, 'prendido_con_cajitas', bool(rd1['card'] and card_de(rd1)['cajas']), f'{etq}falta la tarjeta con cajitas con el PRO prendido')
        else:
            ok(R, 'prendido_es_ok_y_apagado_no', m1['ok'] and not m2['ok'] and rd1['bgState']['ok'] is True and rd2['bgState']['ok'] is False, lambda: f'{etq}{rd1["bgState"]["ok"]} {rd2["bgState"]["ok"]}')
            ok(R, 'prendido_con_cajitas', bool(rd1['card'] and card_de(rd1)['cajas']), f'{etq}falta la tarjeta con cajitas con el PRO prendido')
            ok(R, 'apagado_con_tarjeta_sin_cajitas', rd2['card'] is not None and not rd2['card']['cajas'], f'{etq}con el PRO apagado debe haber tarjeta sin cajitas')
        dias.add(hoy)
        n_q += 1 if Q1 else 0
        n_G += 1 if m1['G'] > 0 else 0
        n_ph += 1 if (Q1 and Q1['exacta'] and (Q1['move'] is not None or Q1['short'] is not None)) else 0
    R['info_pares'] = N_PARES; R['info_dias_distintos'] = len(dias); R['info_con_quincena'] = n_q; R['info_con_G'] = n_G; R['info_con_frase'] = n_ph
    if N_PARES >= 100:
        ok(R, 'cobertura_pares', N_PARES >= 100)
        ok(R, 'cobertura_varios_dias', len(dias) >= 25, f'solo {len(dias)} días distintos')
        ok(R, 'cobertura_con_quincena', n_q >= 20, f'solo {n_q} con quincena')
        ok(R, 'cobertura_con_G', n_G >= 20, f'solo {n_G} con G > 0')
    R['errores'] = errs
    await ctx.close()
    return R


# ================================================================ g05
def plan_q(inc=1000000, a=700000, ess=400000, fund=200000, payday=30, gastos=(), grp=None, on=True, lang='es'):
    e = est_base(grp=grp_de(grp) if grp else None, gastos=list(gastos), on=on, q={'on': True, 'a': a}, salary=inc, essentials=ess, payday=payday,
                 fund={'balance': 0, 'monthly': fund}, lang=lang)
    return e


G400 = {'casa': 160000, 'comida': 100000, 'pasajes': 60000, 'familia': 40000, 'gustos': 40000}   # Σ = 400,000
# Plan de los casos: ₡1,000,000 al mes, ₡700,000 del 1 al 15, lo básico ₡400,000 (mitades de ₡200,000), ahorro ₡200,000 en la segunda:
#   q1 = 700,000 − 200,000 = 500,000; q2 = 300,000 − (200,000 + 200,000) = −100,000; q1 + q2 = free = 400,000.
C1_CASOS = [
    # nombre, reloj, día de pago, gastos, G (a mano), Primera (a mano), Segunda (a mano), suma = «Lo que te queda» (a mano)
    # (G = lo de «Otros» del período + lo que se pasa de lo básico; lo gastado en los grupos sin pasarse NO resta, 6ad.2)
    ('31 oct con pago el 31', '2026-10-31T10:00:00-06:00', 31, [gasto(1, '2026-10-20', 50000, 'otros', 'antes del pago'), gasto(2, '2026-10-31', 30000, 'otros', 'hoy')],
     30000, 500000, -130000, 370000),
    # nota E (Wilmer, 1 nov 11:16:56Z): lo del 5 es de antes del 16, G1 = 80,000 y G2 = 0: Primera 500,000 − 80,000 y Segunda −100,000 (con la regla anterior, −180,000)
    ('16 oct con pago el 30', '2026-10-16T10:00:00-06:00', 30, [gasto(1, '2026-10-05', 80000, 'otros', 'entre el pago y el 16')],
     80000, 420000, -100000, 320000),
    ('15 oct con pago el 24', '2026-10-15T10:00:00-06:00', 24, [gasto(1, '2026-09-26', 60000, 'otros', 'entre el pago y el 1')],
     60000, 440000, -100000, 340000),
    ('15 oct, una mitad pasada de la mitad de lo básico (sin pasarse de lo básico)', '2026-10-15T10:00:00-06:00', 24, [gasto(1, '2026-10-05', 250000, 'comida')],
     0, 500000, -100000, 400000),
    ('15 oct, pasándose de lo básico entre el pago y el 1', '2026-10-15T10:00:00-06:00', 24, [gasto(1, '2026-09-26', 450000, 'comida')],
     50000, 450000, -100000, 350000),
]


async def g05(nueva):
    R = {}
    ctx, pg, errs = await nueva(W, H, est6ad())
    D = await diccionario(pg)
    T = lambda k, **v: tx6(D, 'es', k, **v)   # noqa: E731
    # -- los 4 casos de C1
    for nombre, reloj, payday, gastos, Gesp, p1, p2, suma in C1_CASOS:
        for modo, on, grp in (('PRO con grupos', True, G400), ('PRO sin grupos', True, None), ('PRO apagado', False, None)):
            etq = f'[{nombre} · {modo}] '
            e = plan_q(payday=payday, gastos=gastos, grp=grp, on=on)
            dif, m, Q, rd, r2, hoy_rd, _ = await revisar87(pg, e, reloj, D, etiqueta=etq)
            volcar(R, dif, 'g05')
            q = rd['quin']
            ok(R, 'C1_hay_cajitas', q is not None, f'{etq}no hay cajitas de la quincena')
            if q:
                v1, v2 = a_num(q['q1']), a_num(q['q2'])
                ok(R, 'C1_primera_a_mano', v1 == p1, lambda: f'{etq}Primera {q["q1"]} ≠ {sg(p1)}')
                ok(R, 'C1_segunda_a_mano', v2 == p2, lambda: f'{etq}Segunda {q["q2"]} ≠ {sg(p2)}')
                ok(R, 'C1_suman_lo_que_te_queda', v1 is not None and v2 is not None and abs(v1 + v2 - suma) <= .5, lambda: f'{etq}suman {v1}+{v2} y deben dar {suma}')
            ok(R, 'C1_G_a_mano', rd['bgState']['G'] == Gesp, lambda: f'{etq}G {rd["bgState"]["G"]} ≠ {Gesp}')
            qd = rd['queda']
            vq = a_num(qd['big']) * (1 if qd['eb'] == T('mn_left_eb') else -1)
            ok(R, 'C1_queda_a_mano', vq == suma, lambda: f'{etq}Lo que te queda {qd} ≠ {suma}')
    # -- la hoja de la quincena: la fila de lo gastado muestra G con el nombre de B7, sin «desde el…», solo con G > 0
    for nombre, reloj, payday, gastos, Gesp, p1, p2, suma in C1_CASOS:
        for modo, on, grp in (('PRO con grupos', True, G400), ('PRO apagado', False, None)):
            etq = f'[hoja · {nombre} · {modo}] '
            e = plan_q(payday=payday, gastos=gastos, grp=grp, on=on)
            await aplicar_estado(pg, e, reloj, tab='savings')
            hoy = hoy_de(reloj)
            mp = await partes(pg)
            m = modelo87(e, hoy, mp)
            Q = quincena87(e, hoy, mp, m)
            h_ = 1 if hoy.day <= 15 else 2
            sel_q = '#pfQNow'   # v7.95 · spec 6an: la cajita de hoy (la quincena de h_) abre la hoja
            if not await pg.query_selector(sel_q):
                ok(R, 'hoja_hay_cajita_de_hoy', False, f'{etq}no hay {sel_q}')
                continue
            await pg.click(sel_q); await esperar(pg, 500)
            h = await U.hoja(pg)
            tt = h.get('texto', '')
            ok(R, 'hoja_abre', h.get('abierta') and T('pp_q_eb').casefold() in tt.casefold(), lambda: f'{etq}{tt!r}')
            ok(R, 'hoja_sin_desde', T('pf_q_since_1') not in tt and T('pf_q_since_16') not in tt, lambda: f'{etq}{tt!r}')
            # nota E: las dos cajas de la hoja, cada una con su fila de G (solo si es > 0) y «Queda» con q1' o q2'
            revisar_hoja_cajas(R, await hoja_cajas(pg), m, Q, D, etq)
            await cerrar(pg)
    # -- al azar (con quincena y tarjeta siempre)
    rng = random.Random(7875)
    n = int(os.environ.get('V787_N3', '150'))
    cob = {'on_ok': 0, 'on_sin_grupos': 0, 'off': 0, 'G>0': 0, 'con_deudas': 0, 'h1': 0, 'h2': 0, 'frase_pasa': 0, 'frase_no_alcanza': 0}
    for i in range(n):
        modo = rng.choice(['ok', 'sin', 'off'])
        e, reloj, hoy = estado_azar87(rng, i, forzar={'tarjeta': True, 'q': True, 'pro': True, 'on': modo != 'off', 'grp': 'valida' if modo == 'ok' else 'ninguno',
                                                       'gastos_n': rng.choice([3, 8, 15, 25])})
        etq = f'[#{i} {hoy} pago {e["payday"]} {modo}] '
        dif, m, Q, rd, r2, hoy_rd, _ = await revisar87(pg, e, reloj, D, etiqueta=etq)
        volcar(R, dif, 'g05_azar')
        if Q is None:
            ok(R, 'azar_hay_cajitas', False, f'{etq}el generador pidió quincena y no hay cajitas en el modelo (a ≥ inc)')
            continue
        cob['on_ok' if modo == 'ok' else ('on_sin_grupos' if modo == 'sin' else 'off')] += 1
        cob['G>0'] += m['G'] > 0
        cob['con_deudas'] += not Q['exacta']
        cob['h1' if Q['h'] == 1 else 'h2'] += 1
        cob['frase_pasa'] += Q['exacta'] and Q['move'] is not None
        cob['frase_no_alcanza'] += Q['exacta'] and Q['short'] is not None
        q = rd['quin']
        if q:
            v1, v2 = a_num(q['q1']), a_num(q['q2'])
            qd = rd['queda']
            Tl = lambda k: tx(D, e['lang'], k)   # noqa: E731
            vq = a_num(qd['big']) * (1 if qd['eb'] == Tl('mn_left_eb') else -1) if qd else None
            ok(R, 'azar_suma_igual_a_lo_que_te_queda_en_pantalla', v1 is not None and v2 is not None and vq is not None and abs(v1 + v2 - vq) <= .5, lambda: f'{etq}{v1}+{v2} ≠ {vq}')
    R['info_cobertura'] = {k: int(v) for k, v in cob.items()}
    if n >= 100:
        for k, v in cob.items():
            if k in ('frase_pasa', 'frase_no_alcanza', 'con_deudas'):
                ok(R, 'cobertura_' + k, v >= 3, f'solo {v} con {k}')
            else:
                ok(R, 'cobertura_' + k.replace('>', 'mayor'), v >= 10, f'solo {v} con {k}')
    R['errores'] = errs
    await ctx.close()
    return R


# ================================================================ g06
# K134 (24 nov) · fila 35 (spec 6v8.1) con «Sin PRO» (6v8.45): «Repartí lo básico en grupos ›» vive en la hoja «Lo básico hasta tu día de pago» (k 'tpbg'),
# que se abre con la fila «Lo básico» de «Tu mes». U.abrir_lo_basico pide filas de grupos (.tp-rows), que sin grupos válidos no hay; por eso aquí se exige
# la hoja 'tpbg' y después la puerta. True solo si las dos se tocaron.
async def repartir_por_toques(pg, T):
    await U.abrir_lo_basico(pg)
    if await pg.evaluate("()=>!(sheetOpen()&&SHCUR&&SHCUR.k==='tpbg')"):
        return False
    return await U.tocar(pg, T('bg_start'), exacto=False, dentro='#sheet')


async def g06(nueva):
    R = {}
    gs = [gasto(1, '2026-10-26', 120000, 'casa'), gasto(2, '2026-10-26', 30000, 'comida'), gasto(3, '2026-10-27', 45000, 'otros', 'cosa')]
    e = est6ad(on=True, grp=None, gastos=gs)
    ctx, pg, errs = await nueva(W, H, e)
    D = await diccionario(pg)
    T = lambda k, **v: tx6(D, 'es', k, **v)   # noqa: E731
    dif, m, Q, rd, r2, hoy_rd, _ = await revisar87(pg, e, RELOJ, D, etiqueta='[PRO sin grupos] ')
    volcar(R, dif, 'g06')
    c = rd['card']
    ok(R, 'tarjeta_con_numero', c is not None and c['big'] == '₡650,000' and 'te quedan de ₡800,000' in c['texto'], lambda: c and c['texto'])
    ok(R, 'tarjeta_con_barra', bool(c and c['barras_grande']) and abs(c['barras_grande'][0]['ratio'] - 150000 / 800000) < .013, lambda: c and c['barras_grande'])
    ok(R, 'tarjeta_con_puerta', any(T('bg_start').casefold() in b['t'].casefold() for b in r2['btns']), lambda: [b['t'] for b in r2['btns']])
    ok(R, 'tarjeta_con_lo_anotado', any('Lo que anotaste' in b['t'] and '₡195,000' in b['t'] for b in r2['btns']), lambda: [b['t'] for b in r2['btns']])
    ok(R, 'no_sale_vacia', c is not None and tokens(c['texto']) != [], lambda: c and c['texto'])
    ok(R, 'queda_baja_por_otros', rd['queda']['big'] == '₡205,000', lambda: rd['queda'])
    # K134 (24 nov): con la fila 35 (v8) #bgCard no se ve y la puerta ya no estaba en '#view': la prueba caía en «Locator.fill». Se toca donde la ve la
    # persona (repartir_por_toques: Tu plata › «Lo básico» › la hoja 'tpbg' › «Repartí lo básico en grupos ›»).
    # la puerta abre «Cuánto va a cada grupo»; desde 6v8.68 (P204) la frase de arriba es «Te falta repartir {x} de {ess}.» y no «Hoy tenés {ess} de lo básico.»
    ok(R, 'puerta_abre', await repartir_por_toques(pg, T))
    h = await U.hoja(pg)
    ok(R, 'hoja_cuanto_va', T('bg_split_t') in h.get('texto', '') and 'Te falta repartir' in h.get('texto', '') and 'de ₡800,000.' in h.get('texto', ''), lambda: h.get('texto'))
    await cerrar(pg)

    # -- «Guardar»: ANTES de tocarlo, el PRO prendido con grupos válidos y sin ellos dan lo mismo (comparado en g04); aquí se toca
    e2 = est6ad(on=True, grp={'casa': 300000, 'comida': 200000, 'pasajes': 100000, 'familia': 50000, 'gustos': 50000}, gastos=gs)   # Σ = 700,000 ≠ 800,000
    dif, m, Q, rd, r2, hoy_rd, _ = await revisar87(pg, e2, RELOJ, D, etiqueta='[PRO con montos que no suman lo básico] ')
    volcar(R, dif, 'g06')
    antes = firma(rd, r2, hoy_rd)
    ok(R, 'antes_de_guardar_sin_cajitas', rd['card'] is not None and not card_de(rd)['cajas'] and rd['bgState']['ok'] is False and rd['bgState']['M'] == 800000, lambda: rd['bgState'])
    ok(R, 'guardar_abre', await repartir_por_toques(pg, T))
    campos = pg.locator('#sheet input[data-amt]')
    n_campos = await campos.count()
    ok(R, 'cinco_campos', n_campos == 5, f'{n_campos} campos de monto')
    # montos que SÍ suman lo básico: guardar no mueve nada (el invariante)
    for i, v in enumerate((300000, 250000, 100000, 60000, 90000)):
        await campos.nth(i).fill(str(v))
    await esperar(pg, 200)
    ok(R, 'guardar_toca', await U.tocar(pg, 'Guardar', dentro='#sheet', exacto=False))
    await esperar(pg, 500)
    await cerrar(pg)
    dif, m, Q, rd, r2, hoy_rd, est = await revisar87(pg, None, RELOJ, D, etiqueta='[después de Guardar, suma = lo básico] ', aplicar=False)
    volcar(R, dif, 'g06')
    despues = firma(rd, r2, hoy_rd)
    ok(R, 'guardar_misma_suma_no_mueve_queda', {k: v for k, v in antes.items() if k not in ('G',)} == {k: v for k, v in despues.items() if k not in ('G',)}, lambda: f'{antes} → {despues}')
    ok(R, 'guardar_ahora_hay_cajitas', rd['bgState']['ok'] is True and rd['card'] is not None and len(card_de(rd)['cajas']) == 5, lambda: rd['bgState'])
    ok(R, 'guardar_lo_basico_igual', est['essentials'] == 800000, est['essentials'])
    # montos que NO suman lo básico: Guardar cambia lo básico (B8), el modelo recalcula
    await aplicar_estado(pg, e2, RELOJ, tab='savings')
    await repartir_por_toques(pg, T)
    campos = pg.locator('#sheet input[data-amt]')
    for i, v in enumerate((300000, 200000, 100000, 50000, 50000)):
        await campos.nth(i).fill(str(v))
    await esperar(pg, 200)
    await U.tocar(pg, 'Guardar', dentro='#sheet', exacto=False)
    await esperar(pg, 500)
    await cerrar(pg)
    dif, m, Q, rd, r2, hoy_rd, est = await revisar87(pg, None, RELOJ, D, etiqueta='[después de Guardar, suma 700,000] ', aplicar=False)
    volcar(R, dif, 'g06')
    ok(R, 'guardar_cambia_lo_basico_B8', est['essentials'] == 700000, est['essentials'])
    ok(R, 'guardar_queda_sube_100000', rd['queda']['big'] != antes['queda'], lambda: f'{antes["queda"]} → {rd["queda"]}')
    R['errores'] = errs
    await ctx.close()
    return R


# ================================================================ g07
async def g07(nueva):
    R = {}
    ctx, pg, errs = await nueva(W, H, est6ad())
    D = await diccionario(pg)
    T = lambda k, **v: tx6(D, 'es', k, **v)   # noqa: E731

    async def hoja_tpbg(etq, clave, con_repartir=False):
        """K134 · fila 35 (6v8.1) con el PRO prendido: «Lo básico» abre «Lo básico hasta tu día de pago» (k 'tpbg') con lo de la tarjeta; sin grupos, con «Repartí»."""
        v = await pg.evaluate("()=>({k:sheetOpen()&&SHCUR?SHCUR.k:null,t:document.getElementById('sheetBody').innerText})")
        ok(R, clave, v['k'] == 'tpbg' and (not con_repartir or T('bg_start') in v['t']), lambda: f"{etq}{v}")

    async def hoja_ess(etq):
        h = await U.hoja(pg)
        tt = h.get('texto', '')
        ok(R, 'ess_hoja_corta', h.get('abierta') and h.get('titulo') == T('st_ess_t') and any(c['id'] == 'eEss' for c in h['campos']), lambda: f'{etq}{h.get("titulo")!r} {tt!r}')
        ok(R, 'ess_guardar', 'Guardar' in [b['texto'] for b in h.get('botones', [])], lambda: f'{etq}{[b["texto"] for b in h.get("botones", [])]}')
        if SIN_PRO:   # K134 · 6v8.45 punto 4: en la hoja corta la puerta «Presupuesto por grupo ›» solo va si lleva a lo básico (bg-go); la que iba a la hoja del PRO sale
            ok(R, 'ess_puerta_pf_row', not (await pg.evaluate("()=>!!document.querySelector('#sheetBody [data-action=pf-pro]')")) and (T('pf_row') not in tt or await pg.evaluate("()=>!!document.querySelector('#sheetBody [data-action=bg-go]')")), lambda: f'{etq}{tt!r}')
        else:
            ok(R, 'ess_puerta_pf_row', T('pf_row') in tt, lambda: f'{etq}{tt!r}')
        R.setdefault('info_trae_Cambiar', {})[etq] = 'Cambiar' in tt
        return h

    # PRO apagado, con lo básico: la fila «Lo básico» de Tu mes
    e = est6ad(on=False, gastos=[gasto(1, '2026-10-26', 20000, 'comida')])
    await aplicar_estado(pg, e, RELOJ, tab='savings')
    n_ess = await pg.evaluate("()=>[...document.querySelectorAll('#view [data-action=ess]')].length")
    ok(R, 'puerta_en_tu_mes', n_ess >= 1, f'{n_ess} puertas ess en Tu plata')
    await pg.click('#view [data-action=ess]'); await esperar(pg, 600)
    if SIN_PRO:
        # K134 · Sin PRO: guardado apagado se ve prendido, así que «Lo básico» abre la hoja de la fila 35 (antes, la hoja corta con la puerta a la hoja del PRO).
        # La hoja corta se sigue midiendo abajo (lo básico en 0); la puerta a la hoja del PRO y la hoja del PRO se miden como ausentes.
        await hoja_tpbg('[guardado apagado, Tu mes] ', 'puerta_abre_hoja_pro')     # antes: tocar «Presupuesto por grupo» abría la hoja del PRO
        await cerrar(pg)
        await pg.evaluate("()=>shEss()"); await esperar(pg, 500)
        await hoja_ess('[guardado apagado, hoja corta] ')
        ok(R, 'hoja_pro', not await pg.evaluate("()=>!!document.querySelector('#view [data-action=pf-pro],#sheetBody [data-action=pf-pro],[data-action=pf-toggle]')"))
        await cerrar(pg)
    else:
        await hoja_ess('[PRO no, Tu mes] ')
        # la puerta de abajo abre la hoja del PRO (sin el PRO)
        ok(R, 'puerta_abre_hoja_pro', await U.tocar(pg, T('pf_row'), exacto=False, dentro='#sheet'))
        h = await U.hoja(pg)
        ok(R, 'hoja_pro', T('pp_off_t') in h.get('titulo', '') or T('pp_off_t') in h.get('texto', ''), lambda: h.get('texto'))
        await cerrar(pg)
    # PRO prendido: la puerta de Tu mes lleva a la tarjeta, no abre la hoja corta
    e = est6ad(on=True, grp=G800, gastos=[gasto(1, '2026-10-26', 20000, 'comida')])
    await aplicar_estado(pg, e, RELOJ, tab='savings')
    await pg.click('#view [data-action=ess]'); await esperar(pg, 700)
    h = await U.hoja(pg)
    if SIN_PRO:   # K134 · fila 35: «la tarjeta» es la hoja «Lo básico» (antes bajaba a #bgCard, que ya no se ve)
        await hoja_tpbg('[PRO, grupos] ', 'pro_lleva_a_la_tarjeta')
    else:
        ok(R, 'pro_lleva_a_la_tarjeta', not h.get('abierta') and await pg.evaluate("()=>{const c=document.getElementById('bgCard');if(!c)return false;const r=c.getBoundingClientRect();return r.bottom>0&&r.top<innerHeight}"), lambda: h.get('texto'))
    # PRO prendido SIN grupos: igual, a la tarjeta
    e = est6ad(on=True, grp=None)
    await aplicar_estado(pg, e, RELOJ, tab='savings')
    await pg.click('#view [data-action=ess]'); await esperar(pg, 700)
    h = await U.hoja(pg)
    if SIN_PRO:
        await hoja_tpbg('[PRO, sin grupos] ', 'pro_sin_grupos_lleva_a_la_tarjeta', con_repartir=True)
        await cerrar(pg)
    else:
        ok(R, 'pro_sin_grupos_lleva_a_la_tarjeta', not h.get('abierta'), lambda: h.get('texto'))
    # la hoja corta con el PRO prendido: su puerta lleva a la tarjeta
    await pg.evaluate("()=>shEss()"); await esperar(pg, 500)
    ok(R, 'hoja_corta_pro_puerta', await U.tocar(pg, T('pf_row'), exacto=False, dentro='#sheet'))
    await esperar(pg, 600)
    h = await U.hoja(pg)
    if SIN_PRO:   # K134 · fila 35: bg-go abre la hoja «Lo básico» (capa 52), no baja a la tarjeta
        await hoja_tpbg('[hoja corta, PRO] ', 'hoja_corta_pro_puerta_va_a_tarjeta')
    else:
        ok(R, 'hoja_corta_pro_puerta_va_a_tarjeta', not h.get('abierta') or T('bg_split_t') in h.get('texto', ''), lambda: h.get('texto'))
    await cerrar(pg)
    # lo básico en 0 y sin el PRO: en las 4 pestañas, la puerta abre la hoja corta
    for tb in ('today', 'savings', 'progress', 'debts'):
        e = est6ad(on=False, essentials=0)
        await aplicar_estado(pg, e, RELOJ, tab=tb)
        puertas = await pg.evaluate("()=>[...document.querySelectorAll('#view [data-action=ess]')].filter(b=>b.getBoundingClientRect().width>0).length")
        R.setdefault('info_puertas_ess_por_pestana', {})[tb] = puertas
        if puertas:
            await pg.evaluate("()=>{const b=[...document.querySelectorAll('#view [data-action=ess]')].find(b=>b.getBoundingClientRect().width>0);b.scrollIntoView({block:'center'});b.click()}")
            await esperar(pg, 600)
            await hoja_ess(f'[ess 0, {tb}] ')
            await cerrar(pg)
    ok(R, 'hay_puerta_en_al_menos_hoy_y_tu_plata', R['info_puertas_ess_por_pestana'].get('today', 0) >= 1 and R['info_puertas_ess_por_pestana'].get('savings', 0) >= 1, R['info_puertas_ess_por_pestana'])
    # la puerta de Hoy con lo básico: la tarjeta «Hasta tu día de pago» (no es la puerta de lo básico) sigue abriendo lo suyo
    R['errores'] = errs
    await ctx.close()
    return R


# ================================================================ g08
async def g08(nueva):
    R = {}
    D = None
    # -- a. PRO apagado con la quincena prendida de antes (6ad.7, Revisión N2)
    gs = [gasto(1, '2026-10-26', 70000, 'comida'), gasto(2, '2026-10-27', 40000, 'otros', 'x')]
    e = est6ad(on=True, grp=G800, gastos=gs, q={'on': True, 'a': 600000})
    ctx, pg, errs = await nueva(W, H, e)
    D = await diccionario(pg)
    T = lambda k, **v: tx6(D, 'es', k, **v)   # noqa: E731
    d1, m1, Q1, rd1, r21, h1, _ = await revisar87(pg, e, RELOJ, D, etiqueta='[PRO prendido, quincena] ')
    volcar(R, d1, 'g08_a')
    ok(R, 'a_antes_cajitas', rd1['quin'] is not None, 'no hay cajitas antes de apagar')
    if SIN_PRO:
        # K134 · Sin PRO (6v8.45; la coordinadora, 24 nov 14:18Z: «Activar» / «Apagar» se miden como ausentes): no hay fila del PRO ni «Apagar»; el PRO sigue prendido
        ok(R, 'a_apagar', not await pg.evaluate("()=>!!document.querySelector('#view [data-action=pf-pro],[data-action=pf-toggle]')") and not await U.tocar(pg, T('pp_off_t'), exacto=False, dentro='#view'))
        s = await S_(pg)
        sp = s.get('pro') or {}
        ok(R, 'a_apagado', sp.get('on') is True, sp.get('on'))      # antes: is False después de «Apagar»
        # K221 (Revisión, K198 detalle 3): con SIN_PRO no hay «Apagar» ni «Activar», así que g08 a y g08 b leen el mismo estado prendido otra vez.
        # a_apagado, a_mismo_numero_que_prendido, b_prendido y b_mismo_numero siempre pasan y no miden la capa 69; eso lo miden g01 (guardado
        # apagado da on true) y g03 (37 estados guardados apagados con quincena, contra el modelo). Se dejan como control de que nada se cae.
    else:
        await U.tocar(pg, T('pp_off_t'), exacto=False, dentro='#view'); await esperar(pg, 500)
        ok(R, 'a_apagar', await U.tocar(pg, T('pf_off'), exacto=False, dentro='#sheet'))
        await esperar(pg, 600)
        await cerrar(pg)
        s = await S_(pg)
        sp = s.get('pro') or {}
        ok(R, 'a_apagado', sp.get('on') is False, sp.get('on'))
    ok(R, 'a_q_on_sigue', (sp.get('q') or {}).get('on') is True and len(sp.get('grp') or []) == 5 and len(sp.get('g') or []) == 2, lambda: sp)   # apagar no borra grupos, gastos ni la quincena (6ad.6/7)
    d2, m2, Q2, rd2, r22, h2, _ = await revisar87(pg, None, RELOJ, D, etiqueta='[PRO apagado con la quincena de antes] ', aplicar=False)
    volcar(R, d2, 'g08_a')
    ok(R, 'a_cajitas_siguen', rd2['quin'] is not None and Q2 is not None, f'cajitas: {rd2["quin"]}')
    ok(R, 'a_mismo_numero_que_prendido', firma(rd1, r21, h1) == firma(rd2, r22, h2), lambda: f'{firma(rd1, r21, h1)} ≠ {firma(rd2, r22, h2)}')
    # -- b. prender el PRO desde apagado, sin grupos: abre «Cuánto va a cada grupo»; cerrarla deja la tarjeta con la puerta
    if SIN_PRO:   # K134 · no hay «Presupuesto por grupo ›» que lleve a «Activar»
        ok(R, 'b_prender', not await pg.evaluate("()=>!!document.querySelector('#view [data-action=pf-pro],[data-action=pf-toggle]')"))
    else:
        ok(R, 'b_prender', await U.tocar(pg, T('pf_row'), exacto=False, dentro='#view'))
        await esperar(pg, 400)
        await U.tocar(pg, T('pf_on'), exacto=False, dentro='#sheet'); await esperar(pg, 900)
    h = await U.hoja(pg)
    s = await S_(pg)
    ok(R, 'b_prendido', (s.get('pro') or {}).get('on') is True)
    R['info_b_hoja_al_prender'] = (h.get('titulo') or '')[:60]
    await cerrar(pg)
    d3, m3, Q3, rd3, r23, h3, _ = await revisar87(pg, None, RELOJ, D, etiqueta='[PRO prendido de nuevo] ', aplicar=False)
    volcar(R, d3, 'g08_b')
    ok(R, 'b_mismo_numero', firma(rd3, r23, h3)['queda'] == firma(rd1, r21, h1)['queda'] and firma(rd3, r23, h3)['q1'] == firma(rd1, r21, h1)['q1'], lambda: f'{firma(rd3, r23, h3)}')
    R['errores'] = errs
    await ctx.close()

    # -- c. sin S.pro y con S.pro raro: Tu plata y Hoy no se caen
    crudos = [('sin la llave pro', None), ('pro = null', 'null'), ('pro = {}', {}), ('pro = []', []), ('pro = {on:true}', {'on': True}), ('pro = {on:true, g:[]}', {'on': True, 'g': []}),
              ('pro = {on:false, q:{on:true,a:600000}}', {'on': False, 'q': {'on': True, 'a': 600000}}), ('pro = {on:true, q:null}', {'on': True, 'q': None})]
    ctx, pg, errs = await nueva(W, H, est6ad(pro=False))
    for nombre, pro in crudos:
        e = est6ad(pro=False)
        if pro == 'null':
            e['pro'] = None
        elif pro is not None:
            e['pro'] = pro
        for tb in ('savings', 'today', 'progress', 'debts'):
            await aplicar_estado(pg, e, RELOJ, tab=tb, espera=120)
            vista = await pg.evaluate("()=>document.getElementById('view').innerText.length")
            ok(R, 'c_pinta_' + tb, vista > 40, lambda: f'{nombre} {tb}: vista de {vista} caracteres')
        # Tu plata y Hoy contra el modelo (con q.on y a < inc, "pro" raro puede o no tener cajitas: se compara como pide el modelo)
        e2 = copy.deepcopy(e)
        hoy = hoy_de(RELOJ)
        dif, m, Q, rd, r2, hoy_rd, _ = await revisar87(pg, e2, RELOJ, D, etiqueta=f'[{nombre}] ')
        volcar(R, dif, 'g08_c')
        ok(R, 'c_tarjeta_sola', rd['card'] is not None and card_de(rd)['big'] == '₡800,000', lambda: f'{nombre}: {rd["card"] and rd["card"]["big"]}')
        ok(R, 'c_queda_igual_a_free', rd['queda']['big'] == '₡250,000', lambda: f'{nombre}: {rd["queda"]}')
    # hoja de la fila del PRO sin S.pro
    e = est6ad(pro=False)
    await aplicar_estado(pg, e, RELOJ, tab='savings')
    if SIN_PRO:   # K134 · sin S.pro la capa 69 lo crea prendido; no hay fila del PRO ni su hoja
        ok(R, 'c_hoja_pro_sin_pro', not await pg.evaluate("()=>!!document.querySelector('#view [data-action=pf-pro],[data-action=pf-toggle]')"))
        s = await S_(pg)
        ok(R, 'c_hoja_pro_abre', isinstance(s.get('pro'), dict) and s['pro'].get('on') is True, lambda: s.get('pro'))
    else:
        ok(R, 'c_hoja_pro_sin_pro', await U.tocar(pg, T('pf_row'), exacto=False, dentro='#view'))
        h = await U.hoja(pg)
        ok(R, 'c_hoja_pro_abre', T('pp_off_t') in h.get('texto', ''), lambda: h.get('texto'))
        await cerrar(pg)
    # -- d. la hoja del salario sin S.pro: pregunta «¿Cada cuánto te pagan?» a todos y guarda la quincena (pfQDirty, pfQSave sin S.pro)
    for lbl, e in (('sin S.pro, PRO apagado', est6ad(pro=False)), ('S.pro apagado', est6ad(on=False)), ('S.pro prendido', est6ad(on=True, grp=G800))):
        await aplicar_estado(pg, e, RELOJ, tab='savings')
        ok(R, f'd_{lbl}_fila_salario', await U.tocar(pg, 'Te llega al mes', exacto=False, dentro='#view'))
        h = await U.hoja(pg)
        if 'Cambiar' in [b['texto'] for b in h.get('botones', [])]:
            await U.tocar(pg, 'Cambiar', dentro='#sheet')
            h = await U.hoja(pg)
        tt = h.get('texto', '')
        ok(R, f'd_{lbl}_pregunta', T('pp_q_ask') in tt, lambda: f'{lbl}: {tt!r}')
        ok(R, f'd_{lbl}_sin_la_frase_vieja', T('ing_quin') not in tt, lambda: f'{lbl}: {tt!r}')
        # volver sin cambiar nada (pfQDirty) no se cae
        await U.tocar(pg, 'Atrás', exacto=False, dentro='#sheet'); await esperar(pg, 500)
        await cerrar(pg)
        # elegir «Por quincena», poner la primera quincena y guardar (pfQSave)
        await aplicar_estado(pg, e, RELOJ, tab='savings')
        await U.tocar(pg, 'Te llega al mes', exacto=False, dentro='#view')
        h = await U.hoja(pg)
        if 'Cambiar' in [b['texto'] for b in h.get('botones', [])]:
            await U.tocar(pg, 'Cambiar', dentro='#sheet')
        await U.tocar(pg, T('pp_q_q'), dentro='#sheet'); await esperar(pg, 300)
        h = await U.hoja(pg)
        ok(R, f'd_{lbl}_campo_primera', T('pp_q_first') in h.get('texto', ''), lambda: h.get('texto'))
        campo_q = [c for c in h['campos'] if c['id'] == 'sQ1']
        if campo_q:
            await pg.fill('#sQ1', '600000'); await esperar(pg, 150)
        await U.tocar(pg, 'Guardar', exacto=False, dentro='#sheet'); await esperar(pg, 700)
        await cerrar(pg)
        s = await S_(pg)
        ok(R, f'd_{lbl}_guarda_q', isinstance(s.get('pro'), dict) and s['pro'].get('q', {}).get('on') is True and s['pro']['q'].get('a') == 600000, lambda: s.get('pro'))
        dif, m, Q, rd, r2, hoy_rd, _ = await revisar87(pg, None, RELOJ, D, etiqueta=f'[{lbl}, quincena guardada] ', aplicar=False)
        volcar(R, dif, 'g08_d')
        ok(R, f'd_{lbl}_cajitas', rd['quin'] is not None, lambda: f'{lbl}: no hay cajitas de la quincena después de guardarla')
        on_antes = True if SIN_PRO else (bool((e.get('pro') or {}).get('on') is True) if isinstance(e.get('pro'), dict) else False)   # K134 · Sin PRO: prendido siempre
        ok(R, f'd_{lbl}_el_PRO_sigue_como_estaba', ((s.get('pro') or {}).get('on') is True) == on_antes, lambda: f'{lbl}: on {(s.get("pro") or {}).get("on")}')
    # -- e. los consejos de Tu plata (6ad.3): dependen de que haya tarjeta, no del PRO
    # K221 (Revisión, K198 detalle 1): sin salario, con lo básico, leftNow() < 0 y la capa 99g pone ct_mn1f_b («Es lo que sale de más: lo que te llega
    # no alcanza.»), no ct_mn1_b (spec 6v8.89 punto 3; votos de Wil 25 nov «Texto propio» y 28 nov 9:08 p. m. CR «Más llano»). Roja desde 3af569a1.
    casos = [('PRO apagado con tarjeta', est6ad(on=False), 'pp_ct_mn1_b', 'ct_mn2p_b'), ('PRO prendido con tarjeta', est6ad(on=True, grp=G800), 'pp_ct_mn1_b', 'ct_mn2p_b'),
             ('sin S.pro con tarjeta', est6ad(pro=False), 'pp_ct_mn1_b', 'ct_mn2p_b'),
             ('sin salario, con lo básico, PRO apagado', est6ad(on=False, salary=0), 'ct_mn1f_b' if SIN_PRO else 'ct_mn1_b', 'ct_mn2_b'),
             ('sin lo básico', est6ad(on=False, essentials=0), 'ct_mn1n_b', 'ct_mn2_b')]
    for lbl, e, k1, k2 in casos:
        await aplicar_estado(pg, e, RELOJ, tab='savings')
        b = await pg.query_selector('#view [data-action=tour]')
        if not b:   # K134 · v8: «¿Cómo funciona esta pantalla?» es el «?» de la barra de arriba, fuera de #view (como t70-t01)
            b = await pg.query_selector('[data-action=tour][data-tt=savings]:not([hidden])')
        if not b:
            ok(R, 'e_hay_recorrido', False, f'{lbl}: no hay «¿Cómo funciona esta pantalla?»'); continue
        await b.scroll_into_view_if_needed(); await b.click(); await esperar(pg, 900)
        t1 = norm(await pg.evaluate("()=>(document.getElementById('tourB')||{}).textContent||''"))
        ok(R, 'e_consejo_1', t1 == tx(D, 'es', k1), lambda: f'{lbl}: {t1!r} ≠ {k1}')
        sig = await U.tocar(pg, 'Siguiente', exacto=False, dentro='body', espera=800)
        t2 = norm(await pg.evaluate("()=>(document.getElementById('tourB')||{}).textContent||''"))
        # K134 · v8 (spec 6v8.29, capa 58): el paso «Tu mes» del recorrido dice rec_mn2p_b / rec_mn2_b en lugar de
        # ct_mn2p_b / ct_mn2_b; la regla de 6ad.3 sigue igual: con tarjeta la «p», sin tarjeta la otra.
        k2v = {'ct_mn2p_b': 'rec_mn2p_b', 'ct_mn2_b': 'rec_mn2_b'}.get(k2, k2)
        if tx(D, 'es', k2v) in (None, '', k2v):
            k2v = k2
        ok(R, 'e_consejo_2', sig and t2 == tx(D, 'es', k2v), lambda: f'{lbl}: {t2!r} ≠ {k2v}')
        await pg.evaluate("()=>{try{endTour&&endTour()}catch(_){}}")
        await aplicar_estado(pg, e, RELOJ, tab='savings')
    R['errores'] = errs
    await ctx.close()
    return R


# ================================================================ g09
VIEJOS = ['Anotá lo que gastás', 'Log what you spend', 'Precio en colones', 'Price in colones', 'Anotá lo que gastás y mirá', 'Log what you spend and see']


async def g09(nueva):
    R = {}
    ctx, pg, errs = await nueva(W, H, est6ad())
    D = await diccionario(pg)
    # K134 · Sin PRO: el precio del PRO (pp_off_price) salió del diccionario con 6v8.63; se mide que no esté en ningún idioma
    FUERA_6V8 = {'pp_off_price'} if SIN_PRO else set()
    for k, (es, en) in TEXTOS_6AD5.items():
        if k in FUERA_6V8:
            ok(R, 'es_' + k, k not in D['es'], lambda: f'{k} ES sigue: {D["es"].get(k)!r}')
            ok(R, 'en_' + k, k not in D['en'], lambda: f'{k} EN sigue: {D["en"].get(k)!r}')
            continue
        ok(R, 'es_' + k, D['es'].get(k) == es, lambda: f'{k} ES: {D["es"].get(k)!r} ≠ {es!r}')
        ok(R, 'en_' + k, D['en'].get(k) == en, lambda: f'{k} EN: {D["en"].get(k)!r} ≠ {en!r}')
    ok(R, 'paridad_claves', set(D['es']) == set(D['en']), lambda: (sorted(set(D['es']) ^ set(D['en']))[:10]))
    import re as _re
    marc = lambda s: sorted(_re.findall(r'\{[a-zA-Z0-9_]+\}', s or ''))   # noqa: E731
    ok(R, 'paridad_marcadores', all(marc(D['es'][k]) == marc(D['en'][k]) for k in D['es'] if k in D['en']), lambda: [k for k in D['es'] if k in D['en'] and marc(D['es'][k]) != marc(D['en'][k])][:6])
    ok(R, 'no_hay_vacios_en_6ad5', all(D['es'].get(k) and D['en'].get(k) for k in TEXTOS_6AD5 if k not in FUERA_6V8))
    gs = [gasto(1, '2026-10-26', 20000, 'comida'), gasto(2, '2026-10-27', 10000, 'otros')]
    for lang, i in (('es', 0), ('en', 1)):
        T = lambda k, **v: tx6(D, lang, k, **v)   # noqa: E731
        # PRO apagado: la fila del PRO, la fila «Lo que anotaste», la hoja del PRO
        e = est6ad(on=False, gastos=gs, lang=lang)
        await aplicar_estado(pg, e, RELOJ, tab='savings')
        if SIN_PRO:
            # K134 · Sin PRO (6v8.45 puntos 3 y 4): la fila del PRO y su hoja no tienen entrada; «Lo que anotaste» está en #bgCard, que la fila 35 saca de la
            # pantalla: se lee como en el recorrido del PRO (K110)
            await como_en_el_recorrido(pg)
            vista = norm(await pg.evaluate("()=>document.getElementById('view').innerText"))
            ok(R, f'{lang}_fila_pro', not await pg.evaluate("()=>!!document.querySelector('#view [data-action=pf-pro]')") and T('pp_off_t') not in vista, lambda: f'{lang}: {vista[-300:]!r}')
            ok(R, f'{lang}_lo_que_anotaste', T('bg_all_row') in vista, lambda: f'{lang}: falta «{T("bg_all_row")}»')
            ok(R, f'{lang}_sin_textos_viejos_en_tu_plata', not any(v in vista for v in VIEJOS), lambda: [v for v in VIEJOS if v in vista])
            ok(R, f'{lang}_hoja_pro', not await pg.evaluate("()=>!!document.querySelector('[data-action=pf-pro],[data-action=pf-toggle]')"))
            await pg.evaluate("()=>render(true)")
        else:
            vista = norm(await pg.evaluate("()=>document.getElementById('view').innerText"))
            ok(R, f'{lang}_fila_pro', T('pf_row') in vista, lambda: f'{lang}: {vista[-300:]!r}')
            ok(R, f'{lang}_lo_que_anotaste', T('bg_all_row') in vista, lambda: f'{lang}: falta «{T("bg_all_row")}»')
            ok(R, f'{lang}_sin_textos_viejos_en_tu_plata', not any(v in vista for v in VIEJOS), lambda: [v for v in VIEJOS if v in vista])
            await U.tocar(pg, T('pf_row'), exacto=False, dentro='#view')
            h = await U.hoja(pg); tt = norm(h.get('texto', ''))
            ok(R, f'{lang}_hoja_pro', T('pp_off_1') in tt and T('pp_off_price') in tt and T('pp_off_t') in tt, lambda: f'{lang}: {tt!r}')
            ok(R, f'{lang}_hoja_pro_sin_viejos', not any(v in tt for v in VIEJOS), lambda: [v for v in VIEJOS if v in tt])
            await cerrar(pg)
        # la hoja corta de lo básico: su puerta dice el texto nuevo de pf_row
        await pg.evaluate("()=>shEss()"); await esperar(pg, 500)
        h = await U.hoja(pg); tt = norm(h.get('texto', ''))
        ok(R, f'{lang}_ess_puerta', T('pf_row') in tt and not any(v in tt for v in VIEJOS), lambda: f'{lang}: {tt!r}')
        await cerrar(pg)
        # PRO prendido: «Presupuesto PRO · Activo»
        e = est6ad(on=True, grp=G800, gastos=gs, lang=lang)
        await aplicar_estado(pg, e, RELOJ, tab='savings')
        vista = norm(await pg.evaluate("()=>document.getElementById('view').innerText"))
        if SIN_PRO:   # K134 · la fila «Presupuesto PRO · Activo ›» salió (6v8.45 punto 3)
            ok(R, f'{lang}_pro_activo', T('pp_off_t') not in vista and not await pg.evaluate("()=>!!document.querySelector('#view [data-action=pf-pro]')"), lambda: f'{lang}: {vista[-200:]!r}')
        else:
            ok(R, f'{lang}_pro_activo', T('pp_off_t') in vista and T('pf_active') in vista, lambda: f'{lang}: {vista[-200:]!r}')
        # ninguna pantalla trae «undefined», «NaN» ni {marcador}
        for tb in ('savings', 'today', 'progress', 'debts'):
            for on in (False, True):
                await aplicar_estado(pg, est6ad(on=on, grp=G800 if on else None, gastos=gs, lang=lang), RELOJ, tab=tb)
                v = await pg.evaluate("()=>document.getElementById('view').innerText")
                ok(R, f'{lang}_sin_basura', not _re.search(r'undefined|NaN|\{[a-z_]+\}', v), lambda: f'{lang} {tb} PRO {on}: {v[:200]!r}')
    R['errores'] = errs
    await ctx.close()
    return R


# ================================================================ g10
FUERA_JS = r"""(arg)=>{const W=typeof arg==='number'?arg:arg.W,raices=typeof arg==='number'?['#view','#sheet']:arg.raices;const bad=[];const vis=e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return r.width>0&&r.height>0&&q.visibility!=='hidden'&&q.display!=='none'&&+q.opacity>0};
 const N=s=>String(s||'').replace(/\s+/g,' ').trim();
 for(const raiz of raices.map(x=>document.querySelector(x))){ if(!raiz)continue;
  if(raiz.id==='sheet'&&!raiz.classList.contains('open'))continue;
  for(const e of raiz.querySelectorAll('*')){ if(!vis(e))continue; if(e.closest('[aria-hidden="true"]')&&!e.closest('#view')&&!e.closest('#sheet'))continue;
   const r=e.getBoundingClientRect(); if(e.tagName==='svg'||e.closest('svg')||e.tagName==='IMG'||e.closest('.card-art'))continue;
   if(r.left<-0.5||r.right>W+0.5)bad.push('lado:'+e.tagName+'.'+(e.className&&e.className.baseVal===undefined?e.className:'')+':'+N(e.textContent).slice(0,30)+':'+Math.round(r.left)+'-'+Math.round(r.right));
   const q=getComputedStyle(e); if(N(e.textContent)!==''&&e.scrollWidth>e.clientWidth+1&&(q.overflow!=='visible'||q.overflowX!=='visible'||q.textOverflow==='ellipsis'))bad.push('corta:'+e.tagName+':'+N(e.textContent).slice(0,30)); } }
 const sw=Math.max(document.documentElement.scrollWidth,document.body.scrollWidth); if(sw>W+1)bad.push('pagina-ancha:'+sw);
 return bad}"""


async def captura(pg, ruta, completa=True):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    if completa:
        alto = await pg.evaluate("()=>Math.max(document.documentElement.scrollHeight,document.body.scrollHeight,(document.getElementById('view')||{scrollHeight:0}).scrollHeight+200)")
        if alto > H:
            await pg.set_viewport_size({'width': W, 'height': min(int(alto) + 10, 5000)})
            await esperar(pg, 250)
            await pg.screenshot(path=ruta)
            await pg.set_viewport_size({'width': W, 'height': H})
            await esperar(pg, 150)
            return
    await pg.screenshot(path=ruta)


async def g10(nueva):
    R = {}
    os.makedirs(GALERIA, exist_ok=True)
    gs_maq = gastos_de({'casa': 200000, 'comida': 130000, 'pasajes': 40000, 'familia': 52000, 'gustos': 98900}, '2026-10-26')
    estados = {
        'pro-con-grupos': est6ad(on=True, grp=G800, gastos=gs_maq + [gasto(9, '2026-10-27', 20000, 'otros', 'tele')]),
        'pro-sin-grupos': est6ad(on=True, grp=None, gastos=gs_maq[:3] + [gasto(9, '2026-10-27', 20000, 'otros', 'tele')]),
        'gratis-sin-grupos': est6ad(on=False, grp=None, gastos=gs_maq[:3] + [gasto(9, '2026-10-27', 20000, 'otros', 'tele')]),
        'gratis-con-grupos-guardados': est6ad(on=False, grp=G800, gastos=gs_maq),
        'gratis-vacio': est6ad(on=False, pro=False),
        'gratis-no-alcanza': est6ad(on=False, gastos=gs_maq[:2] + [gasto(9, '2026-10-27', 300000, 'otros', 'tele')]),
        'gratis-te-pasaste': est6ad(on=False, gastos=[gasto(1, '2026-10-26', 900000, 'comida')]),
        'pro-no-alcanza': est6ad(on=True, grp=G800, gastos=gs_maq[:2] + [gasto(9, '2026-10-27', 300000, 'otros', 'tele')]),
        'gratis-quincena': est6ad(on=False, gastos=gs_maq[:3] + [gasto(9, '2026-10-27', 20000, 'otros', 'tele')] + gastos_hostiles(), q={'on': True, 'a': 600000}),   # con nombres con HTML (regla 6)
        'sin-datos': est6ad(on=False, pro=False, salary=0, essentials=0),
        'sin-lo-basico': est6ad(on=False, essentials=0),
        'en-gratis-no-alcanza': est6ad(on=False, gastos=gs_maq[:2] + [gasto(9, '2026-10-27', 300000, 'otros', 'tele')], lang='en'),
    }
    n_img = 0
    for tema, tn in (('light', 'dia'), ('dark', 'noche')):
        ctx, pg, errs = await nueva(W, H, est6ad(), tema=tema)
        D = await diccionario(pg)
        for nombre, e in estados.items():
            e = copy.deepcopy(e); e['theme'] = tema
            lang = e.get('lang', 'es')
            etq = f'[{nombre} {tn}] '
            dif, m, Q, rd, r2, hoy_rd, _ = await revisar87(pg, e, RELOJ, D, etiqueta=etq)
            volcar(R, dif, 'g10')
            await pg.evaluate("()=>window.scrollTo(0,0)")
            bad = await pg.evaluate(FUERA_JS, W)
            ok(R, 'nada_se_sale_tu_plata', not bad, lambda: f'{etq}{bad[:4]}')
            await captura(pg, f'{GALERIA}/{nombre}-{tn}-tu-plata.png'); n_img += 1
            # el estado de dibujo de la vista: ¿es el tema pedido?
            ok(R, 'tema_' + tn, await pg.evaluate("()=>document.documentElement.classList.contains('light')") == (tema == 'light'), etq)
            # Hoy
            await pg.evaluate("()=>{tab='today';render(true)}"); await esperar(pg, 250)
            bad = await pg.evaluate(FUERA_JS, {'W': W, 'raices': ['#untilCard']})      # Hoy: solo lo que 6ad cambia (la tarjeta de «Hasta tu día de pago»); la ilustración de la primera tarjeta ya se recorta a propósito
            ok(R, 'nada_se_sale_hoy', not bad, lambda: f'{etq}{bad[:4]}')
            await captura(pg, f'{GALERIA}/{nombre}-{tn}-hoy.png'); n_img += 1
            await pg.evaluate("()=>{tab='savings';render(true)}"); await esperar(pg, 200)
        # las hojas, con un estado con tarjeta, gastos y quincena
        e = copy.deepcopy(estados['gratis-quincena']); e['theme'] = tema
        await aplicar_estado(pg, e, RELOJ, tab='savings')
        T = lambda k, **v: tx6(D, 'es', k, **v)   # noqa: E731
        hojas = [('lo-que-anotaste', lambda: tocar_lo_anotado(pg)),
                 ('pro', lambda: U.tocar(pg, T('pf_row'), exacto=False, dentro='#view')),
                 ('quincena', lambda: pg.click('#pfQNow', timeout=3000)),   # v7.95 · spec 6an
                 ('lo-basico', lambda: pg.evaluate("()=>{shEss();return true}")),
                 ('anotar-a-mano', lambda: anotar_un_gasto(pg)),
                 ('pegar', lambda: tocar_pegar(pg))]
        for nom, f in hojas:
            await aplicar_estado(pg, e, RELOJ, tab='savings')
            if nom == 'pro' and SIN_PRO:
                # K134 · Sin PRO (6v8.45 punto 4): la hoja del PRO queda sin entrada; se mide que no haya fila que la abra ni «Activar»
                ok(R, 'hoja_abre_' + nom, not await pg.evaluate("()=>!!document.querySelector('#view [data-action=pf-pro],[data-action=pf-toggle]')"), f'[{nom} {tn}] sigue la fila del PRO')
                continue
            try:
                await f()
            except Exception as ex:
                ok(R, 'hoja_se_puede_abrir_' + nom, False, f'[{nom} {tn}] {type(ex).__name__}')
            await esperar(pg, 650)
            h = await U.hoja(pg)
            ok(R, 'hoja_abre_' + nom, h.get('abierta'), f'[{nom} {tn}] no abrió')
            if h.get('abierta'):
                bad = await pg.evaluate(FUERA_JS, W)
                ok(R, 'nada_se_sale_hoja', not bad, lambda: f'[hoja {nom} {tn}] {bad[:4]}')
                await captura(pg, f'{GALERIA}/hoja-{nom}-{tn}.png', completa=False); n_img += 1
            if nom == 'lo-que-anotaste' and h.get('abierta'):
                v = await leer_xss(pg)
                ok(R, 'xss_lista_como_texto_y_sin_ejecutar_' + tn, xss_ok(v), lambda: f'lista «all» ({tn}): {v}')
                await U.tocar(pg, 'onerror', exacto=False, dentro='#sheet', espera=600)
                v = await leer_xss(pg)
                ok(R, 'xss_hoja_del_gasto_como_texto_y_sin_ejecutar_' + tn, xss_ok(v, True, False), lambda: f'hoja del gasto ({tn}): {v}')
                h2 = await U.hoja(pg)
                bad = await pg.evaluate(FUERA_JS, W)
                ok(R, 'nada_se_sale_hoja', not bad, lambda: f'[hoja un gasto {tn}] {bad[:4]}')
                await captura(pg, f'{GALERIA}/hoja-un-gasto-{tn}.png', completa=False); n_img += 1
            await cerrar(pg)
        R['errores_' + tn] = errs
        await ctx.close()
    R['info_capturas'] = n_img
    ok(R, 'capturas_guardadas', len(os.listdir(GALERIA)) >= n_img - 2, f'{len(os.listdir(GALERIA))} archivos en {GALERIA}')
    return R


# ================================================================ g11
# 6ad.2 nota E (Wilmer, tarjeta 1 nov 11:16:56Z, «Arreglalo ok»; sobre «La frase de la quincena desde el 16» de las 10:11:41Z): desde el 16, G se reparte por la fecha de cada gasto.
#   G1 = máx(0, Sg1 − M) + O1 con los gastos de L a mín(hoy, día 15 de este mes) (si L es después del 15, G1 = 0); G2 = G − G1.
#   q1' = q1 − G1 y q2' = q2 − G2; «Pasá» sale de q1' y q2' con la regla de N9, todos los días; «Esta quincena no alcanza…» no sale del 16 al fin de mes.
#   La hoja de la quincena trae en cada caja su fila de G (nombre de B7 con su parte) solo si es > 0, y «Queda» con q1' o q2'. Del 1 al 15 todo como siempre.
PLAN_A = dict(inc=1500000, a=1000000, ess=800000, fund=450000)    # la foto: q1 = 1,000,000 − 400,000 = 600,000; q2 = 500,000 − (400,000 + 450,000) = −350,000; free = 250,000
PLAN_B = dict(inc=1000000, a=100000, ess=400000, fund=0)          # q1 = 100,000 − 200,000 = −100,000; q2 = 900,000 − 200,000 = 700,000; free = 600,000
PLAN_C = dict(inc=1000000, a=220000, ess=400000, fund=0)          # q1 = 220,000 − 200,000 = 20,000; q2 = 780,000 − 200,000 = 580,000; free = 600,000
PLAN_D = dict(inc=1000000, a=450000, ess=400000, fund=200000)     # la nota E: q1 = 450,000 − 200,000 = 250,000; q2 = 550,000 − (200,000 + 200,000) = 150,000; free = 400,000
PLAN_E = dict(inc=1300000, a=650000, ess=800000, fund=0)          # el de la revisión de la nota E: q1 = 650,000 − 400,000 = 250,000; q2 = 650,000 − 400,000 = 250,000; free = 500,000
T28, T20, T16, T15, T10 = (f'2026-10-{d}T10:00:00-06:00' for d in (28, 20, 16, 15, 10))
O_, OV, MAS = 'bg_other', 'bg_over_row', 'bg_more_row'    # los tres nombres de la fila de G (B7): «Otros», «Lo que te pasaste», «Otros y lo que te pasaste»
# (nombre, reloj, plan [con el día de pago], gastos [(día, monto) de «Otros» o (día, monto, grupo)],
#  (Primera, Segunda, frase, «Lo que te queda»), ((G1, nombre), (G2, nombre)))  -- todo escrito a mano desde el spec
#  frase: None, ('move', x) o ('short', x); nombre: None si esa G es 0
def _p(plan, payday=30):
    return dict(plan, payday=payday)


G11_FIJOS = [
    # ---- los dos ejemplos del spec (nota E)
    ('nota E: 16 oct, pago el 30, ₡372,000 de Otros el 5: Primera −₡122,000, Segunda ₡150,000 y «Pasá ₡122,000»', T16, _p(PLAN_D), [('2026-10-05', 372000)],
     (-122000, 150000, ('move', 122000), 28000), ((372000, O_), (0, None))),
    ('la foto con ₡100,000 el 10 y nada después: Primera ₡500,000, Segunda −₡350,000, «Pasá ₡350,000»', T28, _p(PLAN_A), [('2026-10-10', 100000)],
     (500000, -350000, ('move', 350000), 150000), ((100000, O_), (0, None))),
    ('la foto con ₡100,000 el 10 y ₡200,000 el 20: Segunda −₡550,000 y sin frase (₡500,000 no alcanza), arriba «No alcanza por ₡50,000»', T28, _p(PLAN_A),
     [('2026-10-10', 100000), ('2026-10-20', 200000)], (500000, -550000, None, -50000), ((100000, O_), (200000, O_))),
    # ---- gasto solo después del 16 (todo es de G2: como la regla de 2883cd89)
    ('solo después del 16: la tele de ₡300,000 el 27 (la foto): Segunda −₡650,000 y sin frase', T28, _p(PLAN_A), [('2026-10-27', 300000)],
     (600000, -650000, None, -50000), ((0, None), (300000, O_))),
    ('solo después del 16: tele ₡100,000: «Pasá ₡450,000» y las dos quedan en ₡150,000 y ₡0 si se hace', T28, _p(PLAN_A), [('2026-10-27', 100000)],
     (600000, -450000, ('move', 450000), 150000), ((0, None), (100000, O_))),
    ('solo después del 16: tele ₡250,000, q1\' alcanza justo (q1\' = −q2\'): «Pasá ₡600,000» y las dos quedan en ₡0', T28, _p(PLAN_A), [('2026-10-27', 250000)],
     (600000, -600000, ('move', 600000), 0), ((0, None), (250000, O_))),
    ('sin G: «Pasá ₡350,000» (el plan)', T28, _p(PLAN_A), [], (600000, -350000, ('move', 350000), 250000), ((0, None), (0, None))),
    # ---- gasto solo antes del 16 (todo es de G1: la primera lo paga)
    ('solo antes del 16, el 16 mismo: tele ₡300,000 el 3: Primera ₡300,000, Segunda −₡350,000 y sin frase (con 2883cd89 Segunda −₡650,000)', T16, _p(PLAN_A),
     [('2026-10-03', 300000)], (300000, -350000, None, -50000), ((300000, O_), (0, None))),
    ('q1 < 0: sin G, «Pasá ₡100,000»', T28, _p(PLAN_B), [], (-100000, 700000, ('move', 100000), 600000), ((0, None), (0, None))),
    ('q1 < 0 y ₡150,000 el 5: Primera −₡250,000, «Pasá ₡250,000» (con 2883cd89 ₡100,000)', T28, _p(PLAN_B), [('2026-10-05', 150000)],
     (-250000, 700000, ('move', 250000), 450000), ((150000, O_), (0, None))),
    ('q2 del plan ≥ 0, q2\' < 0 por lo de después del 16 y q1 < 0 no lo cubre: sin frase (ni «Pasá» ni «no alcanza»)', T28, _p(PLAN_B), [('2026-10-27', 850000)],
     (-100000, -150000, None, -250000), ((0, None), (850000, O_))),
    ('antes salía «Esta quincena no alcanza por ₡120,000» y ahora no sale nada', T28, _p(PLAN_C), [('2026-10-27', 700000)],
     (20000, -120000, None, -100000), ((0, None), (700000, O_))),
    # ---- gastos en las dos quincenas, con los tres nombres de la fila de G
    ('los dos nombres: Otros ₡30,000 + pasarse ₡150,000 el 5 a 7 (G1, «Otros y lo que te pasaste») y Otros ₡20,000 el 18 (G2, «Otros»)', T20, _p(PLAN_D),
     [('2026-10-05', 30000), ('2026-10-06', 300000, 'casa'), ('2026-10-07', 250000, 'comida'), ('2026-10-18', 20000)],
     (70000, 130000, None, 200000), ((180000, MAS), (20000, O_))),
    ('pasarse de lo básico solo con lo de después del 16: Casa ₡300,000 el 6 y Comida ₡250,000 el 17 → G2 = ₡150,000 «Lo que te pasaste»', T20, _p(PLAN_D),
     [('2026-10-06', 300000, 'casa'), ('2026-10-17', 250000, 'comida')], (250000, 0, None, 250000), ((0, None), (150000, OV))),
    ('pasarse de lo básico antes del 16: Casa ₡300,000 el 6 y Comida ₡250,000 el 12 → G1 = ₡150,000 «Lo que te pasaste»', T20, _p(PLAN_D),
     [('2026-10-06', 300000, 'casa'), ('2026-10-12', 250000, 'comida')], (100000, 150000, None, 250000), ((150000, OV), (0, None))),
    # ---- día de pago a mitad de mes (G1 con gastos del mes pasado) y la ventana vacía
    ('pago el 24, hoy el 16: L = 24 sep; ₡80,000 el 26 sep son de G1: Primera ₡520,000, Segunda −₡350,000, «Pasá ₡350,000»', T16, _p(PLAN_A, 24), [('2026-09-26', 80000)],
     (520000, -350000, ('move', 350000), 170000), ((80000, O_), (0, None))),
    ('pago el 10, hoy el 28: L = 10 oct; lo del 9 no cuenta, ₡90,000 el 11 (G1) y ₡40,000 el 18 (G2): Primera ₡510,000, Segunda −₡390,000, «Pasá ₡390,000»', T28, _p(PLAN_A, 10),
     [('2026-10-09', 50000), ('2026-10-11', 90000), ('2026-10-18', 40000)], (510000, -390000, ('move', 390000), 120000), ((90000, O_), (40000, O_))),
    ('pago el 15, hoy el 16: L = 15 oct (no es después del 15); ₡60,000 el 15 (G1) y ₡30,000 el 16 (G2): Primera ₡540,000, Segunda −₡380,000, «Pasá ₡380,000»', T16, _p(PLAN_A, 15),
     [('2026-10-15', 60000), ('2026-10-16', 30000)], (540000, -380000, ('move', 380000), 160000), ((60000, O_), (30000, O_))),
    ('pago el 16, hoy el 16: L = 16 oct, después del 15 (ventana vacía, G1 = 0); lo del 15 es de antes del pago y no cuenta; ₡60,000 el 16 son de G2', T16, _p(PLAN_A, 16),
     [('2026-10-15', 40000), ('2026-10-16', 60000)], (600000, -410000, ('move', 410000), 190000), ((0, None), (60000, O_))),
    ('pago el 20, hoy el 28: L = 20 oct, ventana vacía; ₡100,000 el 22 son de G2: Segunda −₡450,000, «Pasá ₡450,000»', T28, _p(PLAN_A, 20), [('2026-10-22', 100000)],
     (600000, -450000, ('move', 450000), 150000), ((0, None), (100000, O_))),
    # ---- los casos de la revisión de la nota E (informe §2 y §4; lo básico ₡800,000, q1 = q2 = ₡250,000)
    # (b) pago el 24, hoy 20 oct: L = 24 sep; ₡350,000 de Otros el 26 sep son de G1 («Del 1 al 15»): Primera −₡100,000, Segunda ₡250,000 y «Pasá ₡100,000»
    ('revisión (b): pago el 24, hoy el 20, ₡350,000 el 26 sep: Primera −₡100,000, Segunda ₡250,000, «Pasá ₡100,000» y la fila «Otros −₡350,000» en «Del 1 al 15»', T20, _p(PLAN_E, 24),
     [('2026-09-26', 350000)], (-100000, 250000, ('move', 100000), 150000), ((350000, O_), (0, None))),
    # §2.2 pago el 15, hoy 20: L = 15 oct; lo del 10 queda fuera; ₡200,000 el 15 (G1) y ₡300,000 el 17 (G2): Primera ₡50,000, Segunda −₡50,000, «Pasá ₡50,000»
    ('revisión §2.2: pago el 15, hoy el 20: ₡100,000 el 10 (fuera), ₡200,000 el 15 (G1), ₡300,000 el 17 (G2): Primera ₡50,000, Segunda −₡50,000, «Pasá ₡50,000»', T20, _p(PLAN_E, 15),
     [('2026-10-10', 100000), ('2026-10-15', 200000), ('2026-10-17', 300000)], (50000, -50000, ('move', 50000), 0), ((200000, O_), (300000, O_))),
    # (c) los nombres con su parte: ₡50,000 de Otros y ₡700,000 de Comida el 10 (Sg1 = 700,000 ≤ 800,000: G1 = 50,000 «Otros»), ₡200,000 de Comida el 20 (Sg = 900,000: la segunda
    #     se pasa ₡100,000, «Lo que te pasaste», NO «Otros y lo que te pasaste» porque su parte de Otros es 0)
    ('revisión (c): ₡50,000 de Otros y ₡700,000 de Comida el 10, ₡200,000 de Comida el 20: la primera «Otros −₡50,000», la segunda «Lo que te pasaste −₡100,000»', T20, _p(PLAN_E),
     [('2026-10-10', 50000), ('2026-10-10', 700000, 'comida'), ('2026-10-20', 200000, 'comida')], (200000, 150000, None, 350000), ((50000, O_), (100000, OV))),
    ('revisión §2.4: ₡700,000 de Comida el 10 y ₡200,000 el 20: la primera sin fila, la segunda «Lo que te pasaste −₡100,000»', T20, _p(PLAN_E),
     [('2026-10-10', 700000, 'comida'), ('2026-10-20', 200000, 'comida')], (250000, 150000, None, 400000), ((0, None), (100000, OV))),
    ('revisión §2.4: ₡900,000 de Comida el 10, ₡100,000 el 20 y ₡50,000 de Otros el 18: la primera «Lo que te pasaste −₡100,000», la segunda «Otros y lo que te pasaste −₡150,000»', T20, _p(PLAN_E),
     [('2026-10-10', 900000, 'comida'), ('2026-10-20', 100000, 'comida'), ('2026-10-18', 50000)], (150000, 100000, None, 250000), ((100000, OV), (150000, MAS))),
    # ---- el borde 15/16
    ('borde: ₡50,000 el 5, hoy el 15 (h = 1): Primera −₡150,000, Segunda ₡700,000, «Pasá ₡150,000»', T15, _p(PLAN_B), [('2026-10-05', 50000)],
     (-150000, 700000, ('move', 150000), 550000), ((50000, O_), (0, None))),
    ('borde: el mismo gasto, hoy el 16 (h = 2): las mismas cajitas y la misma frase (nada salta al cruzar el 15)', T16, _p(PLAN_B), [('2026-10-05', 50000)],
     (-150000, 700000, ('move', 150000), 550000), ((50000, O_), (0, None))),
    ('borde: ₡50,000 el 15, hoy el 16: es de la primera (G1)', T16, _p(PLAN_B), [('2026-10-15', 50000)],
     (-150000, 700000, ('move', 150000), 550000), ((50000, O_), (0, None))),
    ('borde: ₡50,000 el 16, hoy el 16: es de la segunda (G2): Primera −₡100,000, Segunda ₡650,000, «Pasá ₡100,000»', T16, _p(PLAN_B), [('2026-10-16', 50000)],
     (-100000, 650000, ('move', 100000), 550000), ((0, None), (50000, O_))),
    # ---- del 1 al 15 como siempre (con «Esta quincena no alcanza…»)
    # spec 6an.6: con q2' < 0 la hoja ya no dice «Esta quincena no alcanza…» (arriba ya dice «No alcanza por»)
    ('del 1 al 15, las dos cortas (q1\' −₡100,000 y q2\' −₡350,000): sin frase (6an.6)', T10, _p(PLAN_A), [('2026-10-05', 700000)],
     (-100000, -350000, None, -450000), ((700000, O_), (0, None))),
    # spec 6an.6: con q1 ≥ 0, q1' < 0 y 0 ≤ q2' < −q1' la frase sigue y dice −q1' (q1 300,000, q2 300,000; ₡700,000 el 5: q1' −₡400,000, q2' ₡300,000)
    ('del 1 al 15: «Esta quincena no alcanza por ₡400,000» con q2\' ≥ 0 (6an.6)', T10, _p(dict(inc=1000000, a=500000, ess=400000, fund=0)), [('2026-10-05', 700000)],
     (-400000, 300000, ('short', 400000), -100000), ((700000, O_), (0, None))),
    ('del 1 al 15: «Pasá ₡350,000» con q1\' y q2', T10, _p(PLAN_A), [('2026-10-05', 100000)],
     (500000, -350000, ('move', 350000), 150000), ((100000, O_), (0, None))),
]


def est_g11(plan, gastos, on, grp):
    gs = [gasto(1 + n, g[0], g[1], g[2] if len(g) > 2 else 'otros', 'g11') for n, g in enumerate(gastos)]
    return plan_q(inc=plan['inc'], a=plan['a'], ess=plan['ess'], fund=plan['fund'], payday=plan['payday'], gastos=gs, grp=grp, on=on)


async def g11(nueva):
    R = {}
    ctx, pg, errs = await nueva(W, H, est6ad())
    D = await diccionario(pg)
    T = lambda k, **v: tx6(D, 'es', k, **v)   # noqa: E731
    # -- a mano
    for nombre, reloj, plan, gastos, (p1, p2, frase, queda), ((g1, c1), (g2, c2)) in G11_FIJOS:
        mitad = plan['ess'] // 2
        for modo, on, grp in (('PRO apagado', False, None), ('PRO sin grupos', True, None), ('PRO con grupos', True, {'casa': mitad, 'comida': plan['ess'] - mitad})):
            etq = f'[{nombre} · {modo}] '
            e = est_g11(plan, gastos, on, grp)
            dif, m, Q, rd, r2, hoy_rd, _ = await revisar87(pg, e, reloj, D, etiqueta=etq)
            volcar(R, dif, 'g11')
            q = rd['quin']
            ok(R, 'fijo_hay_cajitas', q is not None, f'{etq}no hay cajitas')
            if not q:
                continue
            ok(R, 'fijo_primera_a_mano', a_num(q['q1']) == p1, lambda: f"{etq}Primera {q['q1']} ≠ {sg(p1)}")
            ok(R, 'fijo_segunda_a_mano', a_num(q['q2']) == p2, lambda: f"{etq}Segunda {q['q2']} ≠ {sg(p2)}")
            ok(R, 'fijo_suman_lo_que_te_queda', p1 + p2 == queda, f'{etq}el caso está mal escrito: {p1} + {p2} ≠ {queda}')
            ok(R, 'fijo_G1_G2_a_mano_con_el_modelo', (m['G1'], m['G2']) == (g1, g2), lambda: f"{etq}el modelo da G1 {m['G1']} y G2 {m['G2']} y a mano {g1} y {g2}")
            qd = rd['queda']
            vq = a_num(qd['big']) * (1 if qd['eb'] == T('mn_left_eb') else -1)
            ok(R, 'fijo_lo_que_te_queda_a_mano', vq == queda, lambda: f'{etq}Lo que te queda {qd["eb"]} {qd["big"]} ≠ {queda}')
            if queda < 0:
                ok(R, 'fijo_arriba_dice_no_alcanza', qd['eb'] == T('mn_short') and qd['big'] == din(-queda), lambda: f'{etq}{qd}')
            fr = frases_en(r2['frase'], D, 'es')
            esp = {} if frase is None else {frase[0]: frase[1]}
            ok(R, 'fijo_frase_a_mano', fr == esp, lambda: f"{etq}la frase dice {fr} ({r2['frase']!r}) y debe ser {esp}")
            ok(R, 'fijo_sin_no_alcanza_desde_el_16', not (hoy_de(reloj).day >= 16 and 'short' in fr), lambda: f"{etq}desde el 16 sale «Esta quincena no alcanza»: {r2['frase']!r}")
            # la hoja de la quincena: la frase es la misma y cada caja trae su fila de G (a mano: monto y nombre) solo si es > 0, con «Queda» = la cajita
            h_ = 1 if hoy_de(reloj).day <= 15 else 2
            await pg.click('#pfQNow'); await esperar(pg, 450)   # v7.95 · spec 6an: la cajita de hoy
            hh = await U.hoja(pg)
            frh = frases_en(hh.get('texto', ''), D, 'es')
            ok(R, 'fijo_hoja_misma_frase', frh == esp, lambda: f"{etq}la hoja dice {frh} ({hh.get('texto')!r}) y debe ser {esp}")
            cajas = await hoja_cajas(pg)
            nombres = {T(c) for c in (O_, OV, MAS)}
            for k, (gk, ck, qk) in ((1, (g1, c1, p1)), (2, (g2, c2, p2))):
                filas = cajas[k - 1] if cajas and len(cajas) >= k else None
                ok(R, f'fijo_hoja_hay_caja_{k}', filas is not None, f'{etq}la hoja no tiene la caja {k}')
                if filas is None:
                    continue
                gf = [f for f in filas if f[0] in nombres]
                if gk > 0:
                    ok(R, f'fijo_hoja_fila_G_caja_{k}', len(gf) == 1 and gf[0][0] == T(ck) and a_num(gf[0][1]) == -gk and len(filas) == 4,
                       lambda: f'{etq}caja {k}: fila de G {gf} ({len(filas)} filas) y debe ser «{T(ck)}» −{gk}')
                else:
                    ok(R, f'fijo_hoja_sin_fila_G_caja_{k}', gf == [] and len(filas) == 3, lambda: f'{etq}caja {k}: con G{k} = 0 salen {len(filas)} filas con {gf}')
                ok(R, f'fijo_hoja_queda_caja_{k}', a_num(filas[-1][1]) == qk, lambda: f'{etq}caja {k}: Queda {filas[-1]} ≠ {sg(qk)}')
            await cerrar(pg)
    # -- al azar: h = 2 (del 16 al fin de mes) con G > 0, con el PRO prendido y apagado, sin deudas (los valores exactos)
    rng = random.Random(7879)
    cob = {'n': 0, 'on': 0, 'off': 0, 'move': 0, 'sin_frase': 0, 'sin_frase_con_q2p_neg': 0, 'G1>0': 0, 'G2>0': 0, 'G1_y_G2': 0, 'distinta_de_2883cd89': 0, 'distinta_de_2b880849': 0,
           'q1_neg': 0, 'q1p_neg': 0}
    meta = int(os.environ.get('V787_N11', '120'))
    intentos = 0
    while cob['n'] < meta and intentos < meta * 12:
        intentos += 1
        modo = ['ok', 'sin', 'off'][intentos % 3]
        e, reloj, hoy = estado_azar87(rng, intentos, forzar={'tarjeta': True, 'q': True, 'pro': True, 'on': modo != 'off', 'grp': 'valida' if modo == 'ok' else 'ninguno',
                                                              'deudas': False, 'gastos_n': rng.choice([3, 8, 15, 25])})
        if hoy.day < 16:
            continue
        etq = f'[#{intentos} {hoy} pago {e["payday"]} {modo}] '
        dif, m, Q, rd, r2, hoy_rd, _ = await revisar87(pg, e, reloj, D, etiqueta=etq)
        if Q is None or m['G'] <= 0 or Q['h'] != 2 or not Q['exacta']:
            continue
        volcar(R, dif, 'g11_azar')
        cob['n'] += 1
        cob['on' if modo != 'off' else 'off'] += 1
        fr = frases_en(r2['frase'], D, e['lang'])
        ok(R, 'azar_nunca_no_alcanza_desde_el_16', 'short' not in fr, lambda: f'{etq}{r2["frase"]!r}')
        ok(R, 'azar_la_frase_sale_de_q1p_y_q2p', fr == ({'move': Q['move']} if Q['move'] is not None else {}), lambda: f'{etq}{fr} ≠ move {Q["move"]} (q1p {Q["q1p"]}, q2p {Q["q2p"]})')
        ok(R, 'azar_G1_mas_G2_es_G', Q['G1'] + Q['G2'] == Q['G'] and Q['G1'] >= 0 and Q['G2'] >= 0, f'{etq}G1 {Q["G1"]} + G2 {Q["G2"]} ≠ G {Q["G"]}')
        if cob['n'] % 2 == 0:       # la hoja de la quincena (las dos cajas) en la mitad de los estados
            await pg.click('#pfQNow'); await esperar(pg, 450)   # v7.95 · spec 6an: la cajita de hoy abre la hoja con las dos cajas
            revisar_hoja_cajas(R, await hoja_cajas(pg), m, Q, D, etq, 'azar_hoja', e['lang'])
            await cerrar(pg)
        cob['move' if Q['move'] is not None else 'sin_frase'] += 1
        cob['sin_frase_con_q2p_neg'] += Q['move'] is None and Q['q2p'] < 0
        cob['G1>0'] += Q['G1'] > 0
        cob['G2>0'] += Q['G2'] > 0
        cob['G1_y_G2'] += Q['G1'] > 0 and Q['G2'] > 0
        cob['distinta_de_2883cd89'] += Q['move'] != Q['move_A']
        cob['distinta_de_2b880849'] += Q['move'] != Q['move_viejo'] or Q['short_viejo'] is not None
        cob['q1_neg'] += Q['q1'] < 0
        cob['q1p_neg'] += Q['q1p'] < 0
    # -- al azar, del 1 al 15 con G > 0: sigue igual (con q1' y q2, y «Esta quincena no alcanza…» como antes)
    cob1 = {'n': 0, 'move': 0, 'short': 0, 'sin_frase': 0}
    intentos1 = 0
    while cob1['n'] < 60 and intentos1 < 60 * 15 and meta >= 100:
        intentos1 += 1
        modo = ['ok', 'sin', 'off'][intentos1 % 3]
        e, reloj, hoy = estado_azar87(rng, 5000 + intentos1, forzar={'tarjeta': True, 'q': True, 'pro': True, 'on': modo != 'off', 'grp': 'valida' if modo == 'ok' else 'ninguno',
                                                                      'deudas': False, 'gastos_n': rng.choice([3, 8, 15, 25])})
        if hoy.day > 15:
            continue
        etq = f'[1-15 #{intentos1} {hoy} pago {e["payday"]} {modo}] '
        dif, m, Q, rd, r2, hoy_rd, _ = await revisar87(pg, e, reloj, D, etiqueta=etq)
        if Q is None or m['G'] <= 0 or Q['h'] != 1 or not Q['exacta']:
            continue
        volcar(R, dif, 'g11_azar_1a15')
        cob1['n'] += 1
        fr = frases_en(r2['frase'], D, e['lang'])
        esp = {'move': Q['move']} if Q['move'] is not None else ({'short': Q['short']} if Q['short'] is not None else {})
        ok(R, 'azar_1a15_sigue_igual', fr == esp and Q['move'] == Q['move_viejo'] and Q['short'] == (Q['short_viejo'] if Q['q2p'] >= 0 else None) and Q['G1'] == Q['G'] and Q['G2'] == 0, lambda: f'{etq}{fr} ≠ {esp}')
        cob1['move' if Q['move'] is not None else ('short' if Q['short'] is not None else 'sin_frase')] += 1
    R['info_cobertura_1a15'] = cob1
    if meta >= 100:
        ok(R, 'cobertura_1a15_n', cob1['n'] >= 40, f'solo {cob1["n"]} estados del 1 al 15 con G > 0')
        ok(R, 'cobertura_1a15_short', cob1['short'] >= 3, f'solo {cob1["short"]} con «Esta quincena no alcanza…»')
        ok(R, 'cobertura_1a15_move', cob1['move'] >= 3, f'solo {cob1["move"]} con «Pasá…»')
    R['info_cobertura'] = cob
    R['info_intentos'] = intentos
    if meta >= 100:
        for k, v in cob.items():
            if k in ('on', 'off', 'move', 'sin_frase', 'sin_frase_con_q2p_neg', 'G1>0', 'G2>0'):
                ok(R, 'cobertura_' + k.replace('>', 'mayor'), v >= 10, f'solo {v} con {k}')
            elif k == 'n':
                ok(R, 'cobertura_n', v >= 100, f'solo {v} estados con h = 2 y G > 0 en {intentos} intentos')
            else:
                ok(R, 'cobertura_' + k, v >= 3, f'solo {v} con {k}')
    R['errores'] = errs
    await ctx.close()
    return R


CASOS = [('g01-bgstate', g01), ('g02-apagado', g02), ('g03-azar', g03), ('g04-invariante', g04), ('g05-quincena', g05), ('g06-sin-grupos', g06),
         ('g07-puertas', g07), ('g08-casos-6ad7', g08), ('g09-textos', g09), ('g10-galeria', g10), ('g11-frase-del-16', g11)]


async def correr():
    fallan, resumen = [], {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME)
        nueva = hacer_nueva(b)
        for nombre, fn in CASOS:
            if SOLO and nombre not in SOLO and nombre.split('-')[0] not in SOLO:
                continue
            c0, t0 = CNT[0], time.time()
            try:
                R = await fn(nueva)
            except Exception as ex:
                R = {'excepcion': (type(ex).__name__ + ': ' + (str(ex).splitlines() or [''])[0])[:400],
                     'traza': [l.strip() for l in traceback.format_exc().splitlines() if 'gratis' in l or '_g787' in l][-4:]}
            R['_comprobaciones'] = CNT[0] - c0
            malos = resultado(R)
            R['_resultado'] = 'PASA' if not malos else 'FALLA: ' + ', '.join(malos[:20]) + (f' (y {len(malos) - 20} más)' if len(malos) > 20 else '')
            R['_segundos'] = round(time.time() - t0, 1)
            resumen[nombre] = (R['_resultado'][:200], R['_comprobaciones'])
            print(json.dumps({'caso': nombre, 'app': FUENTE, 'letra': LETRA, **R}, ensure_ascii=False, indent=1, default=str)); sys.stdout.flush()
            if malos:
                fallan.append(nombre)
        await b.close()
    print(json.dumps({'resumen': 'v7.87 · gratis.py', 'app': FUENTE, 'comprobaciones_en_total': CNT[0], 'fallan': fallan,
                      'por_caso': {k: v[1] for k, v in resumen.items()}}, ensure_ascii=False)); sys.stdout.flush()
    assert not fallan, 'v7.87 gratis.py falla: ' + ', '.join(fallan)


if __name__ == '__main__':
    asyncio.run(correr())
