"""lo_que_sobra · v7.114 · spec 6bn.9 («Lo que sobra»; Wilmer 11 nov 01:55:36Z y 02:11:46Z): en la sugerencia del aguinaldo la persona elige a dónde va lo que sobra de la parte de la deuda.

Regla del spec (escrita aquí desde C15, 6bn.7 y 6bn.9, sin leer el JS de la app):
    ahorro = round(min(max(0, 3 × lo básico − ahorro de hoy), round(A / 2)));  resto = A − ahorro;  deuda = min(saldo, round(resto × 7/10), lo que falta);  vos = resto − deuda
    sobra = round(resto × 7/10) − deuda;   faltaAhorro = max(0, 3 × lo básico − ahorro de hoy) − ahorro
    Sale el rótulo «Podés ahorrar» («You can save» en inglés; Wilmer, 11 nov 06:01Z; antes «Lo que sobra» / «The rest») con a la derecha el monto que de verdad pasa al ahorro, mín(sobra, faltaAhorro) (Revisión J1), y dos botones de 44 px o más («Para vos», «A tu ahorro») si sobra > 0 y faltaAhorro > 0 (sin deudas con saldo, deuda = 0 y sobra todo el 70 %). Sin elegir: «Para vos» (las filas de 6bn.7).
    Con «A tu ahorro»: pasa = min(sobra, faltaAhorro); «A tu ahorro» suma pasa, «Para vos» resta pasa, «A {name}» igual; la suma sigue siendo el aguinaldo.
    Tocar el otro botón lo marca y rehace las filas en el momento con la hoja abierta; la elección se guarda (S.aguiSobra) y sigue después de recargar.
«Lo que falta» de la deuda se calcula por cuenta propia: saldo + interés del mes − su fila del mes (las cuentas de restando.py; sin céntimos).
Casos (ES y EN; SOLO=nombre):
  ejemplo         · el ejemplo del spec (lo básico ₡300,000, ahorro 0, aguinaldo ₡600,000, a la Tarjeta le faltan ₡94,500): «Para vos» ₡300,000 / ₡94,500 / ₡205,500 y «A tu ahorro» ₡415,500 / ₡94,500 / ₡90,000.
  sin_deuda       · sin deudas: SÍ sale (sobra todo el 70 %: ₡210,000; con «A tu ahorro» pasa ₡210,000).
  ahorro_lleno    · ahorro de hoy ≥ 3 × lo básico: no sale.     sin_basico · lo básico en 0: no sale.     sobra_cero · la deuda se lleva el 70 % entero (falta ≥ 70 %): no sale.
  falta_menor     · a «ahorro» le falta menos que lo que sobra: pasa el tope (₡50,000), no todo lo que sobra. (El mutante «pasa todo lo que sobra» falla aquí.)
  igual           · sobra igual a lo que le falta al ahorro.     plan_termina · hay una deuda con saldo pero el plan del mes la termina: deuda ₡0 y sobra el 70 % entero.
  rotulo_pasa     · (J1) lo básico ₡300,000, ahorro ₡570,000, aguinaldo ₡600,000, Tarjeta ₡150,000 al 36 % (mínimo ₡30,000, pago al mes ₡60,000): sobra ₡115,500 pero al ahorro le faltan ₡30,000;
                    el rótulo dice ₡30,000 y «A tu ahorro» da ₡330,000 / ₡94,500 / ₡175,500. Mutante: el rótulo con `sobra` (₡115,500).
  dolares         · en $ (el ejemplo a otra escala).
  ancho_320       · el ejemplo y falta_menor a 320 px: los dos botones y el rótulo dentro de la pantalla, sin desborde, y las filas bien.
  ultima_deuda_pagada · (Revisión P4; el ejemplo de la revisión del 11 nov) lo básico ₡300,000, ahorro ₡0, aguinaldo ₡600,000 y una sola deuda (Chica ₡50,000, mínimo ₡10,000, pago al mes ₡60,000) que el plan del
                    mes termina: se elige «A tu ahorro» (₡510,000 / ₡90,000), se anota el pago de Chica con «Ya pagué» (queda en ₡0) y se abre la hoja otra vez: el ahorro sugerido NO baja solo
                    (sigue ₡510,000 / ₡90,000, «A tu ahorro» sigue marcado, «Podés ahorrar ₡210,000»). Con 71b0bb94 bajaba a ₡300,000 / ₡300,000. Mutante M5 (sin deudas no hay control): falla.
  un_renglon      · (rótulo nuevo, 11 nov 06:01Z) rotulo_pasa, el ejemplo y sin_deuda a 320, 375 y 440 px, de día y de noche, ES y EN: el rótulo dice exactamente «Podés ahorrar» / «You can save», el grupo
                    de botones tiene ese mismo aria-label, el monto es mín(sobra, falta) (₡30,000 en rotulo_pasa, no ₡115,500), y rótulo y monto van en un renglón cada uno, en el mismo renglón, sin
                    tocarse (4 px o más entre los dos), sin que nada los tape (elementFromPoint en el centro de cada uno), dentro de la pantalla y de su caja, con el monto alineado a la derecha con los montos de las otras filas (±1 px). Falla con fc007bd9~1 (texto viejo).
  tocar_y_recargar· «A tu ahorro» → filas nuevas con la hoja abierta → recargar → sigue marcado y con las mismas filas → «Para vos» → recargar → sigue «Para vos».
Falla con 671535a1 (no existe el rótulo ni los botones; se corre contra 2cad764c); no debe pasar con un mutante donde «A tu ahorro» pasa sin el tope. Usa assert; imprime un JSON por caso. App: primer argumento o APP=.
"""
import asyncio, os, re, sys
from fractions import Fraction as F

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, '..', 'v766'))
from _v766 import estado, deuda, poner, a_pestana, reloj_de, fecha, esperar, cerrar_hoja  # noqa: E402,F401
from _v764 import async_playwright, CHROME, hacer_nueva, correr_casos  # noqa: E402,F401
import aguinaldo as AG  # noqa: E402
import restando as RE  # noqa: E402  (D, est, falta)

RELOJ = reloj_de(fecha('2026-12-05'))
ROT = {'es': 'Podés ahorrar', 'en': 'You can save'}     # 6bn.9, rótulo nuevo (Wilmer, 11 nov 06:01Z); antes «Lo que sobra» / «The rest»


def esperado(c, eleccion):
    """(filas esperadas [(rótulo, monto)], hay_selector) para la elección 'you' o 'fund'."""
    t = AG.T[c['L']]
    cur = c['cur']
    d = next((x for x in c['deudas'] if x['name'] == c['nom']), None)
    fal = RE.falta(d, c['fila']) if d else 0
    A = c['agu']
    ah = AG.rnd(min(max(F(0), 3 * F(c['ess']) - F(c['fund'])), F(AG.rnd(F(A, 2)))))
    resto = A - ah
    de = min(AG.rnd(F(d['bal'])), AG.rnd(F(resto) * F(7, 10)), fal) if d else 0
    vos = resto - de
    sobra = AG.rnd(F(resto) * F(7, 10)) - de      # sin deudas con saldo, deuda = 0 y sobra todo el 70 % (6bn.9, revisor, hallazgo 1)
    falta_ah = max(0, int(3 * c['ess'] - c['fund'])) - ah
    sale = sobra > 0 and falta_ah > 0
    if sale and eleccion == 'fund':
        pasa = min(sobra, falta_ah)
        ah += pasa; vos -= pasa
    filas = [(t['fund'], AG.cur_txt(cur, ah))]
    if de > 0:
        filas.append((t['debt'].replace('{name}', c['nom']), AG.cur_txt(cur, de)))
    filas.append((t['you'], AG.cur_txt(cur, vos)))
    return filas, sale, dict(ah=ah, de=de, vos=vos, sobra=sobra, falta_ah=falta_ah)


def mk(nombre, deudas, budget, agu, nom, fila, ess, fund, cur='₡', quiere=None):
    return dict(nombre=nombre, deudas=deudas, budget=budget, agu=agu, nom=nom, fila=fila, ess=ess, fund=fund, cur=cur, method='snowball', quiere=quiere)


EJ = lambda **k: mk('ejemplo', [RE.D('t', 'Tarjeta', 100000, 5500)], 5500, 600000, 'Tarjeta', 5500, 300000, 0, **k)
CASOS_DATOS = {
    'ejemplo': EJ(),
    'sin_deuda': mk('sin_deuda', [], 0, 600000, None, None, 300000, 0),
    'ahorro_lleno': mk('ahorro_lleno', [RE.D('t', 'Tarjeta', 100000, 5500)], 5500, 600000, 'Tarjeta', 5500, 300000, 900000),
    'sin_basico': mk('sin_basico', [RE.D('t', 'Tarjeta', 100000, 5500)], 5500, 600000, 'Tarjeta', 5500, 0, 0),
    'sobra_cero': mk('sobra_cero', [RE.D('t', 'Tarjeta', 1000000, 20000)], 20000, 600000, 'Tarjeta', 20000, 300000, 0),
    'falta_menor': mk('falta_menor', [RE.D('t', 'Tarjeta', 100000, 5500)], 5500, 500000, 'Tarjeta', 5500, 100000, 0),
    'igual': mk('igual', [RE.D('t', 'Tarjeta', 130000, 5000)], 5000, 500000, 'Tarjeta', 5000, 100000, 0),
    'plan_termina': mk('plan_termina', [RE.D('c', 'Chica', 50000, 10000)], 60000, 200000, None, None, 100000, 0),
    # J1: lo básico ₡300,000, ahorro ₡570,000, aguinaldo ₡600,000, Tarjeta ₡150,000 al 36 % con mínimo ₡30,000 y pago al mes ₡60,000: sobra ₡115,500 pero al ahorro le faltan ₡30,000
    'rotulo_pasa': mk('rotulo_pasa', [RE.D('t', 'Tarjeta', 150000, 30000, 36)], 60000, 600000, 'Tarjeta', 60000, 300000, 570000),
    'dolares': mk('dolares', [RE.D('t', 'Tarjeta', 1000, 55)], 55, 6000, 'Tarjeta', 55, 3000, 0, cur='$'),
}
SELECTOR = r"""()=>{const g=document.getElementById('ingSug');if(!g)return null;const n=x=>x.replace(/[  ]/g,' ').replace(/\s+/g,' ').trim();
  const ps=[...g.querySelectorAll('button[aria-pressed]')];
  const rot=g.querySelector('.ing-pick .ing-pl'),rs=rot&&rot.querySelector('span'),rm=rot&&rot.querySelector('strong');
  const W=innerWidth;
  if(rot)rot.scrollIntoView({block:'center'});
  const grp=g.querySelector('.ing-pick [role=group]');
  const B=e=>{if(!e)return null;const r=e.getBoundingClientRect();const rg=document.createRange();rg.selectNodeContents(e);const tops=[...new Set([...rg.getClientRects()].filter(q=>q.width>0).map(q=>Math.round(q.top)))];
    const cs=getComputedStyle(e);const q0=[...rg.getClientRects()].filter(q=>q.width>0)[0]||r;const top=document.elementFromPoint((q0.left+q0.right)/2,(q0.top+q0.bottom)/2);
    return {encima:!!top&&(top===e||e.contains(top)),en_pantalla:r.top>=0&&r.bottom<=innerHeight,l:+r.left.toFixed(1),r:+r.right.toFixed(1),t:+r.top.toFixed(1),b:+r.bottom.toFixed(1),renglones:tops.length,sw:e.scrollWidth,cw:e.clientWidth,color:cs.color,visible:cs.visibility!=='hidden'&&cs.display!=='none'&&+cs.opacity>0}};
  const fm=[...g.querySelectorAll('.ing-r strong')].map(e=>+e.getBoundingClientRect().right.toFixed(1));
  return {aria:grp?grp.getAttribute('aria-label'):null,geo:{rot:B(rs),monto:B(rm),caja:B(rot),sug:B(g),filas_derecha:fm,fondo:getComputedStyle(document.body).backgroundColor},rotulo:rs?n(rs.innerText):null,monto:rm?n(rm.innerText):null,ptxt:rot?n(rot.innerText):null,botones:ps.map(b=>({t:n(b.innerText),on:b.getAttribute('aria-pressed')==='true',h:b.getBoundingClientRect().height,l:Math.round(b.getBoundingClientRect().left),r:Math.round(b.getBoundingClientRect().right),w:b.getBoundingClientRect().width})),
          W,hojaAbierta:!!document.querySelector('#sheet.open'),filas:[...g.querySelectorAll('.ing-r')].map(e=>({l:n(e.querySelector('span').innerText),v:n(e.querySelector('strong').innerText)}))}}"""


async def leer(pg):
    return await pg.evaluate(SELECTOR)


async def tocar(pg, texto):
    ok = await pg.evaluate("""(t)=>{const b=[...document.querySelectorAll('#ingSug button[aria-pressed]')].find(x=>x.innerText.replace(/\\s+/g,' ').trim()===t);if(!b)return false;b.click();return true}""", texto)
    await esperar(pg, 350)
    return ok


def revisar(c, L, eleccion, v, R, pref):
    """Compara lo que se ve con lo esperado; devuelve la lista de diferencias."""
    t = AG.T[L]
    cc = dict(c, L=L)
    filas, sale, num = esperado(cc, eleccion)
    d = []
    if v is None:
        return ['no hay sugerencia']
    vistas = [(x['l'], x['v']) for x in v['filas']]
    if vistas != filas:
        d.append(f'filas {vistas} != {filas}')
    if sum(AG.num(x[1]) for x in vistas) != c['agu']:
        d.append('las filas no suman el aguinaldo')
    if sale:
        if v['rotulo'] != ROT[L]:
            d.append(f"rótulo {v['rotulo']!r} != {ROT[L]!r}")
        if v['aria'] != ROT[L]:
            d.append(f"aria-label del grupo de botones {v['aria']!r} != {ROT[L]!r}")
        tx = [b['t'] for b in v['botones']]
        if tx != [t['you'], t['fund']]:
            d.append(f'botones {tx} != {[t["you"], t["fund"]]}')
        pasa_ = min(num['sobra'], num['falta_ah'])      # 6bn.9 (Revisión J1): el monto del rótulo es lo que de verdad pasa al ahorro
        if v['monto'] != AG.cur_txt(c['cur'], pasa_):
            d.append(f"monto del rótulo {v['monto']!r} != {AG.cur_txt(c['cur'], pasa_)!r} (mín(sobra, falta))")
        marcados = [b['t'] for b in v['botones'] if b['on']]
        quiere = t['fund'] if eleccion == 'fund' else t['you']
        if marcados != [quiere]:
            d.append(f'marcado {marcados} != {[quiere]}')
        for b in v['botones']:
            if b['h'] < 43.5:
                d.append(f"botón de menos de 44 px de alto {b}")
            if b['l'] < 0 or b['r'] > v['W'] or b['w'] < 40:
                d.append(f"botón fuera de pantalla o aplastado {b}")
    else:
        if v['botones'] or v['rotulo']:
            d.append(f'sale «Podés ahorrar» y no debía: {v["rotulo"]!r} {v["botones"]}')
    R[f'{pref}_filas'] = vistas; R[f'{pref}_esperadas'] = filas; R[f'{pref}_sale_selector'] = sale
    return d


def est_c(c, L):
    return RE.est(dict(c, cur=c['cur']), L)


def hacer(nombre, anchos=((390, 844),)):
    async def corre(nueva):
        c = CASOS_DATOS[nombre]
        R = {}
        malos = {}
        for W, H in anchos:
            for L in ('es', 'en'):
                ctx, pg, errs = await nueva(W, H, locale='es-CR' if L == 'es' else 'en-US', reloj=RELOJ)
                await poner(pg, est_c(c, L), espera=300)
                await AG.abrir_hoja(pg, L)
                pref = f'{L}{W}'
                v = await leer(pg)
                d = revisar(c, L, 'you', v, R, pref + '_sin_elegir')
                _, sale, _ = esperado(dict(c, L=L), 'you')
                if sale and v:
                    ds = await pg.evaluate(AG.DESBORDE)
                    if ds['doc'] > ds['W'] or ds['bad'] or ds['sheetSW'] > ds['sheetCW'] + 1:
                        d.append(f'desborde {ds}')
                    # tocar «A tu ahorro»: las filas se rehacen en el momento y la hoja sigue abierta
                    assert await tocar(pg, AG.T[L]['fund'])
                    v2 = await leer(pg)
                    d += [f'tras tocar A tu ahorro: {x}' for x in revisar(c, L, 'fund', v2, R, pref + '_fund')]
                    if not v2 or not v2['hojaAbierta']:
                        d.append('la hoja se cerró al tocar')
                    assert await tocar(pg, AG.T[L]['you'])
                    v3 = await leer(pg)
                    d += [f'tras volver a Para vos: {x}' for x in revisar(c, L, 'you', v3, R, pref + '_vos')]
                if d:
                    malos[f'{pref}'] = d
                R[f'errores_{pref}'] = errs
                await ctx.close()
        R['ok_cuadra'] = not malos
        if malos:
            R['diferencias'] = malos
        return R
    return corre


async def caso_ancho_320(nueva):
    R = {}
    malos = {}
    for nm in ('ejemplo', 'falta_menor'):
        c = CASOS_DATOS[nm]
        for L in ('es', 'en'):
            ctx, pg, errs = await nueva(320, 568, locale='es-CR' if L == 'es' else 'en-US', reloj=RELOJ)
            await poner(pg, est_c(c, L), espera=300)
            await AG.abrir_hoja(pg, L)
            v = await leer(pg)
            d = revisar(c, L, 'you', v, R, f'{nm}_{L}')
            assert await tocar(pg, AG.T[L]['fund'])
            d += revisar(c, L, 'fund', await leer(pg), R, f'{nm}_{L}_fund')
            ds = await pg.evaluate(AG.DESBORDE)
            if ds['doc'] > ds['W'] or ds['cli'] > ds['W'] or ds['bad'] or ds['sheetSW'] > ds['sheetCW'] + 1:
                d.append(f'desborde {ds}')
            if v and v['botones'] and len(v['botones']) == 2 and v['botones'][0]['r'] > v['botones'][1]['l'] + 1:
                d.append('los dos botones se pisan')
            if d:
                malos[f'{nm}_{L}'] = d
            R[f'errores_{nm}_{L}'] = errs
            await ctx.close()
    R['ok_a_320_cuadra'] = not malos
    if malos:
        R['diferencias'] = malos
    return R


def un_renglon(v):
    """Rótulo y monto de «Podés ahorrar»: un renglón cada uno, el mismo renglón, sin tocarse, dentro de la pantalla y de su caja, monto a la derecha como las otras filas."""
    g = v['geo']; ro, mo, caja, sug = g['rot'], g['monto'], g['caja'], g['sug']
    if not (ro and mo and caja):
        return ['no hay rótulo o monto que medir'], None
    d = []
    for nom, e in (('rótulo', ro), ('monto', mo)):
        if not e['visible']:
            d.append(f'{nom} no se ve')
        if not e['en_pantalla'] or not e['encima']:
            d.append(f'{nom} tapado por otra cosa o fuera de la pantalla a lo alto {e}')
        if e['renglones'] != 1:
            d.append(f"{nom} en {e['renglones']} renglones")
        if e['l'] < caja['l'] - .5 or e['r'] > caja['r'] + .5:
            d.append(f'{nom} fuera de su caja {e} {caja}')
        if e['l'] < sug['l'] - .5 or e['r'] > sug['r'] + .5 or e['l'] < 0 or e['r'] > v['W']:
            d.append(f'{nom} fuera de la sugerencia o de la pantalla {e}')
        if e['r'] - e['l'] < 20:
            d.append(f'{nom} aplastado {e}')
    hueco = round(mo['l'] - ro['r'], 1)
    if hueco < 4:
        d.append(f'rótulo y monto se tocan o se pisan (hueco {hueco} px)')
    if not (ro['b'] > mo['t'] and mo['b'] > ro['t']):
        d.append(f'rótulo y monto no están en el mismo renglón {ro} {mo}')
    if not g['filas_derecha'] or any(abs(mo['r'] - x) > 1 for x in g['filas_derecha']):
        d.append(f"el monto no queda a la derecha como las otras filas: {mo['r']} y {g['filas_derecha']}")
    return d, dict(rotulo=[ro['l'], ro['r']], monto=[mo['l'], mo['r']], hueco=hueco, caja=[caja['l'], caja['r']], filas_derecha=g['filas_derecha'][0] if g['filas_derecha'] else None)


MONTO_FIJO = {'rotulo_pasa': '₡30,000', 'ejemplo': '₡115,500', 'sin_deuda': '₡210,000'}     # a mano desde el spec: mín(sobra, falta)


async def caso_un_renglon(nueva):
    R = {}
    malos = {}
    fondos = {}
    for nm in ('rotulo_pasa', 'ejemplo', 'sin_deuda'):
        c = CASOS_DATOS[nm]
        for W, H in ((320, 568), (375, 667), (440, 956)):
            for tema in ('light', 'dark'):
                for L in ('es', 'en'):
                    ctx, pg, errs = await nueva(W, H, locale='es-CR' if L == 'es' else 'en-US', reloj=RELOJ, tema=tema)
                    await poner(pg, dict(est_c(c, L), theme=tema), espera=300)
                    await AG.abrir_hoja(pg, L)
                    k = f'{nm}_{W}_{tema}_{L}'
                    d = []
                    for eleccion in ('you', 'fund'):
                        if eleccion == 'fund':
                            assert await tocar(pg, AG.T[L]['fund'])
                        v = await leer(pg)
                        d += [f'{eleccion}: {x}' for x in revisar(c, L, eleccion, v, {}, 'x')]
                        if not v or v['rotulo'] is None:
                            d.append(f'{eleccion}: no sale el rótulo'); continue
                        if v['rotulo'] != ROT[L] or v['aria'] != ROT[L]:
                            d.append(f"{eleccion}: texto: rótulo {v['rotulo']!r} y aria-label {v['aria']!r}, se espera {ROT[L]!r}")
                        if v['monto'] != MONTO_FIJO[nm]:
                            d.append(f"{eleccion}: monto {v['monto']!r} != {MONTO_FIJO[nm]!r}")
                        if v['ptxt'] != f'{ROT[L]} {MONTO_FIJO[nm]}':
                            d.append(f"{eleccion}: se lee {v['ptxt']!r} y no {ROT[L] + ' ' + MONTO_FIJO[nm]!r}")
                        dd, med = un_renglon(v)
                        d += [f'{eleccion}: {x}' for x in dd]
                        ds = await pg.evaluate(AG.DESBORDE)
                        if ds['doc'] > ds['W'] or ds['cli'] > ds['W'] or ds['bad'] or ds['sheetSW'] > ds['sheetCW'] + 1:
                            d.append(f'{eleccion}: desborde {ds}')
                        if eleccion == 'you':
                            R[f'medidas_{k}'] = med
                            fondos.setdefault(tema, set()).add(v['geo']['fondo'])
                            if v['geo']['rot']['color'] == v['geo']['fondo']:
                                d.append('el rótulo tiene el color del fondo')
                    if d:
                        malos[k] = d
                    if errs:
                        R[f'errores_{k}'] = errs
                    await ctx.close()
    R['fondos'] = {k: sorted(x) for k, x in fondos.items()}
    R['ok_de_dia_y_de_noche_son_distintos'] = bool(fondos.get('light')) and bool(fondos.get('dark')) and not (fondos['light'] & fondos['dark'])
    R['ok_texto_exacto_monto_y_un_renglon'] = not malos
    if malos:
        R['diferencias'] = malos
    return R


async def caso_ultima_deuda_pagada(nueva):
    R = {}
    malos = []
    d = RE.D('c', 'Chica', 50000, 10000)
    c = mk('ultima', [d], 60000, 600000, None, None, 300000, 0)
    for L in ('es', 'en'):
        ctx, pg, errs = await nueva(390, 844, locale='es-CR' if L == 'es' else 'en-US', reloj=RELOJ)
        await poner(pg, est_c(c, L), espera=300)
        await AG.abrir_hoja(pg, L)
        assert await tocar(pg, AG.T[L]['fund'])
        antes = await leer(pg)
        malos += [f'{L} antes: {x}' for x in revisar(c, L, 'fund', antes, R, f'{L}_antes')]
        R[f'ok_{L}_antes_510000_90000'] = bool(antes) and [x['v'] for x in antes['filas']] == ['₡510,000', '₡90,000']
        await cerrar_hoja(pg); await esperar(pg, 400)
        # «Ya pagué» de la única deuda, desde «Pagos de este mes» (hoja sin tocar)
        await pg.evaluate("()=>shMonth()"); await esperar(pg, 500)
        await pg.locator('#sheet #mpPay').first.click(); await esperar(pg, 500)
        await pg.locator('#sheet [data-action=pay-confirm]').first.click(); await esperar(pg, 900)
        si = pg.locator('#sheet [data-action=pay-all][data-v="1"]')
        if await si.count():
            await si.first.click(); await esperar(pg, 800)
        await cerrar_hoja(pg); await esperar(pg, 400)
        saldo = await pg.evaluate("()=>S.debts.map(x=>x.balance)")
        R[f'ok_{L}_la_deuda_quedo_en_cero'] = saldo == [0]
        await AG.abrir_hoja(pg, L)
        despues = await leer(pg)
        c0 = dict(c, deudas=[dict(d, bal=0)])         # sin deudas con saldo: deuda = 0 y sobra todo el 70 %
        malos += [f'{L} después: {x}' for x in revisar(c0, L, 'fund', despues, R, f'{L}_despues')]
        R[f'ok_{L}_despues_sigue_510000_90000_y_marcado'] = bool(despues) and [x['v'] for x in despues['filas']] == ['₡510,000', '₡90,000'] and [b['t'] for b in despues['botones'] if b['on']] == [AG.T[L]['fund']]
        R[f'ok_{L}_el_rotulo_dice_210000'] = bool(despues) and despues['monto'] == '₡210,000'
        R[f'errores_{L}'] = errs
        await ctx.close()
    R['ok_la_eleccion_sobrevive_a_anotar_el_ultimo_pago'] = not malos
    if malos:
        R['diferencias'] = malos
    return R


async def caso_tocar_y_recargar(nueva):
    R = {}
    malos = []
    c = CASOS_DATOS['ejemplo']
    for L in ('es', 'en'):
        ctx, pg, errs = await nueva(390, 844, locale='es-CR' if L == 'es' else 'en-US', reloj=RELOJ)
        await poner(pg, est_c(c, L), espera=300)
        await AG.abrir_hoja(pg, L)
        assert await tocar(pg, AG.T[L]['fund'])
        malos += [f'{L} tras tocar: {x}' for x in revisar(c, L, 'fund', await leer(pg), R, f'{L}_t1')]
        for paso, eleccion, boton in (('recargar', 'fund', AG.T[L]['you']), ('recargar2', 'you', None)):
            await pg.reload(); await pg.wait_for_function("()=>document.getElementById('view').children.length>0"); await esperar(pg, 500)
            await AG.abrir_hoja(pg, L)
            malos += [f'{L} {paso}: {x}' for x in revisar(c, L, eleccion, await leer(pg), R, f'{L}_{paso}')]
            if boton:
                assert await tocar(pg, boton)
        R[f'errores_{L}'] = errs
        await ctx.close()
    R['ok_la_eleccion_sigue_despues_de_recargar'] = not malos
    if malos:
        R['diferencias'] = malos
    return R


CASOS = [(n, hacer(n)) for n in CASOS_DATOS] + [('ancho_320', caso_ancho_320), ('un_renglon', caso_un_renglon), ('tocar_y_recargar', caso_tocar_y_recargar), ('ultima_deuda_pagada', caso_ultima_deuda_pagada)]


async def caso_modelo_propio(nueva):
    """El ejemplo del spec a mano, para que la prueba no pase con una referencia equivocada."""
    R = {}
    c = dict(CASOS_DATOS['ejemplo'], L='es')
    R['ok_ejemplo_para_vos'] = esperado(c, 'you')[0] == [('A tu ahorro', '₡300,000'), ('A Tarjeta', '₡94,500'), ('Para vos', '₡205,500')]
    R['ok_ejemplo_a_tu_ahorro'] = esperado(c, 'fund')[0] == [('A tu ahorro', '₡415,500'), ('A Tarjeta', '₡94,500'), ('Para vos', '₡90,000')]
    f = esperado(dict(CASOS_DATOS['falta_menor'], L='es'), 'fund')
    R['ok_falta_menor_tope'] = f[2]['sobra'] == 80500 and f[2]['falta_ah'] == 50000 and f[0][0] == ('A tu ahorro', '₡300,000')
    R['ok_sin_selector'] = not any(esperado(dict(CASOS_DATOS[k], L='es'), 'you')[1] for k in ('ahorro_lleno', 'sin_basico', 'sobra_cero'))
    R['ok_con_selector'] = all(esperado(dict(CASOS_DATOS[k], L='es'), 'you')[1] for k in ('sin_deuda', 'ejemplo', 'falta_menor', 'igual', 'plan_termina', 'dolares', 'rotulo_pasa'))
    sd = esperado(dict(CASOS_DATOS['sin_deuda'], L='es'), 'fund')
    rp = esperado(dict(CASOS_DATOS['rotulo_pasa'], L='es'), 'fund')
    R['ok_rotulo_pasa_spec_J1'] = rp[2]['sobra'] == 115500 and rp[2]['falta_ah'] == 30000 and rp[0] == [('A tu ahorro', '₡330,000'), ('A Tarjeta', '₡94,500'), ('Para vos', '₡175,500')]
    R['ok_sin_deuda_pasa_210000'] = sd[2]['sobra'] == 210000 and sd[0] == [('A tu ahorro', '₡510,000'), ('Para vos', '₡90,000')]
    return R


CASOS.insert(0, ('modelo_propio', caso_modelo_propio))

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'lo_que_sobra v7.114'))
