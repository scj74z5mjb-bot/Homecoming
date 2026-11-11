"""color · v7.114 · spec 6bp.3 (el color de cada deuda), puntos 1 a 7. El punto 8 (cifras iguales) es igual_color.py.

Regla 12: la escribió quien no construyó el color, desde el spec 6bp. Los colores esperados salen de los tokens --ring-1 a --ring-6 leídos en la
página (el spec dice que no cambian) y de un modelo de la regla 4 escrito aquí; los textos, de la tabla de 6bp.2. No se prueba la regla 11
(deudas de la 6.ª en adelante en gris): Wilmer la rechazó y se rediseña.

Casos (SOLO=nombre,nombre corre esos):
  estable   · 1  cada deuda conserva su color al cambiar el orden por saldo (dos «Me cayó plata extra» de verdad): punto de la lista de Deudas (6bq.5b 1; antes, barrita del carrusel), filas y pedazos del
                 anillo, Tu lista e historial de la deuda, los cuatro con el token de su color.
  regla4    · 2  con 0 a 13 deudas, la nueva toma el primer color que menos se usa (modelo propio); una quitada libera el suyo; las pagadas y las cuotas cuentan.
  regla5    · 3  datos de la v7.113 sin color: cada deuda queda con color en el orden de la lista; recargar y agregar otra no los cambia; los 7 ejemplos.
  elegir    · 4  la hoja «Color de {debt}» (ES y EN): 6 nombres, uno marcado, «en {deuda}», tocar marca sin guardar, «Atrás» no guarda, «Listo» guarda y vuelve;
                 se ve en los 4 lugares; el formulario de deuda nueva y Armá tu plan no preguntan color; cambiar un color no cuenta como datos cambiados.
  archivos  · 5  restaurar un archivo con color 6, −1, 2.5, «"3"», null, true, NaN-como-texto: se borra y se pone uno; el archivo entra. (Otro teléfono: no comprobado.)
  contraste · 6  el punto de cada deuda en la lista de Deudas (v7.114 · spec 6bq.5b 1: ya no hay carrusel ni barrita): pixeles reales, de su color y 3:1
                 contra lo que tiene detrás, en los 6 colores, día y noche; con 0 % pagado el punto lleva su color.
  pantallas · 7  320, 360, 390 y 440, día y noche, ES y EN: nada fuera de pantalla en la hoja de la deuda y en «Color de»; nombres con HTML no se ejecutan;
                 paridad y textos del diccionario.
Usa assert; imprime un JSON por caso; reloj fijo. App: primer argumento o APP=. Correr también con FONTCONFIG_FILE=$PWD/letra-angosta.conf.
"""
import asyncio, io, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v766'))
from _v766 import estado, deuda, pago, poner, a_pestana, cerrar_hoja, reloj_de, fecha, esperar  # noqa: E402,F401
from _v764 import async_playwright, CHROME, hacer_nueva, correr_casos  # noqa: E402,F401
from _v763 import contraste, rgb  # noqa: E402
from _comun import KEY_POR_DEFECTO  # noqa: E402
from _pant781 import toca_afuera  # noqa: E402

RELOJ = reloj_de(fecha('2026-10-02'))
NOM = {'es': ['Azul', 'Naranja', 'Turquesa', 'Morado', 'Mostaza', 'Fucsia'], 'en': ['Blue', 'Orange', 'Teal', 'Purple', 'Mustard', 'Fuchsia']}
TIT = {'es': 'Color de {debt}', 'en': '{debt} color'}
EN_GRUPO = {'es': 'en {g}', 'en': 'in {g}'}
LISTO = {'es': 'Listo', 'en': 'Done'}


# ---------------------------------------------------------------- el modelo de la regla 4 (spec 6bp.1): el primero, en el orden del anillo, que menos deudas usan
def regla4(colores):
    n = [0] * 6
    for c in colores:
        if isinstance(c, int) and not isinstance(c, bool) and 0 <= c <= 5:
            n[c] += 1
    return n.index(min(n))


def regla5(colores):
    """Las que no tienen color (None) lo toman en el orden de la lista, contando las que ya lo tienen."""
    out = list(colores)
    for i, c in enumerate(out):
        if c is None:
            out[i] = regla4([x for x in out if x is not None])
    return out


def est(debts, pays=(), **k):
    k.setdefault('name', 'Ana'); k.setdefault('fund', {'balance': 0, 'monthly': 0})
    k.setdefault('budget', sum(d['min'] for d in debts if d['balance'] > 0) + 20000)
    return estado(debts, pays, **k)


def deu(i, nm, bal, mn, due, color='x', tipo='card', apr=30, **k):
    d = deuda(i, nm, tipo, bal, mn, due, apr=apr, **k)
    if color != 'x':
        if color is not None:
            d['color'] = color
    return d


# ---------------------------------------------------------------- lecturas
TOKEN_JS = """(k)=>{const e=document.createElement('i');e.style.cssText='position:absolute;left:0;top:0;width:1px;height:1px;background:var(--ring-'+k+')';document.body.appendChild(e);const c=getComputedStyle(e).backgroundColor;e.remove();return c;}"""
LINEA_JS = """()=>{const e=document.createElement('i');e.style.cssText='position:absolute;left:0;top:0;width:1px;height:1px;background:var(--line)';document.body.appendChild(e);const c=getComputedStyle(e).backgroundColor;e.remove();return c;}"""


async def tokens(pg):
    return [await pg.evaluate(TOKEN_JS, k) for k in range(1, 7)]


def igual(a, b):
    A, B = rgb(a), rgb(b)
    return bool(A and B and all(abs(x - y) <= 1 for x, y in zip(A[:3], B[:3])))


async def guardado(pg):
    e = await pg.evaluate("(k)=>{try{return JSON.parse(localStorage.getItem(k))}catch(e){return null}}", KEY_POR_DEFECTO)
    return e


async def colores_guardados(pg):
    e = await guardado(pg)
    return {d['id']: d.get('color') for d in e['debts']}


async def abrir_deuda(pg, nombre):
    """Deudas › la fila de la lista con ese nombre. v7.114 · spec 6bq.5b 1 (M1): «Tus deudas» solo en lista; antes era la tarjeta del carrusel (.dcar-card)."""
    await a_pestana(pg, 'debts')
    ok = await pg.evaluate("""(n)=>{const c=[...document.querySelectorAll('#view #dList .row-btn')].find(c=>c.querySelector('.name').firstChild.textContent===n);if(!c)return false;c.setAttribute('data-colt','1');return true}""", nombre)
    if not ok:
        return False
    await pg.locator('[data-colt="1"]').first.scroll_into_view_if_needed()
    await pg.locator('[data-colt="1"]').first.click(); await esperar(pg, 700)
    await pg.evaluate("()=>document.querySelectorAll('[data-colt]').forEach(e=>e.removeAttribute('data-colt'))")
    return True


async def lee_carrusel(pg):
    """v7.114 · spec 6bq.5b 1 (M1): ya no hay carrusel ni barrita en Deudas; el color de cada deuda va en el punto de su fila de la lista (#dList).
    Una fila sin punto se informa como «sin punto» (no calza con ningún color)."""
    await a_pestana(pg, 'debts')
    return await pg.evaluate("""()=>Object.fromEntries([...document.querySelectorAll('#view #dList .row-btn')].map(c=>{const i=c.querySelector('.ring-dot');return [c.querySelector('.name').firstChild.textContent,i&&i.getBoundingClientRect().width>0?getComputedStyle(i).backgroundColor:'sin punto']}))""")


async def lee_anillo(pg):
    await a_pestana(pg, 'debts')
    await pg.click('#view [data-action=total]'); await esperar(pg, 900)
    r = await pg.evaluate("""()=>({filas:Object.fromEntries([...document.querySelectorAll('#sheet .ring-rows .row-btn')].map(r=>[r.querySelector('.name').firstChild.textContent,getComputedStyle(r.querySelector('.ring-dot')).backgroundColor])),
      pedazos:[...document.querySelectorAll('#sheet .ring-seg')].map(s=>getComputedStyle(s).stroke),
      nombres:[...document.querySelectorAll('#sheet .ring-hit')].map(s=>s.getAttribute('aria-label'))})""")
    await cerrar_hoja(pg)
    return r


async def lee_lista(pg):
    await a_pestana(pg, 'progress')
    return await pg.evaluate("""()=>Object.fromEntries([...document.querySelectorAll('#tuLista .tl-row')].map(r=>[r.querySelector('.tl-name').textContent,getComputedStyle(r.querySelector('.tl-num')).borderTopColor]))""")


async def lee_historial(pg, nombre):
    if not await abrir_deuda(pg, nombre):
        return None
    r = await pg.evaluate("""()=>{const s=document.querySelector('#sheet .mx-split i');const k=document.querySelector('#sheet .mx-key');if(!s||!k)return null;
      const p=document.createElement('i');p.style.cssText='position:absolute;width:1px;height:1px;background:var(--k)';k.appendChild(p);const kc=getComputedStyle(p).backgroundColor;p.remove();
      return {barra:getComputedStyle(s).backgroundColor,llave:kc}}""")
    await cerrar_hoja(pg)
    return r


async def cuatro_lugares(pg, esperados, historial=True):
    """esperados = {nombre: índice de color}. Devuelve la lista de diferencias (vacía si los cuatro lugares dicen el color de cada deuda)."""
    tk = await tokens(pg)
    mal = []
    car = await lee_carrusel(pg)
    for n, c in esperados.items():
        if n not in car or not igual(car[n], tk[c]):
            mal.append(f'lista de Deudas {n}: {car.get(n)} no es el color {c} {tk[c]}')
    an = await lee_anillo(pg)
    for n, c in esperados.items():
        if n in an['filas'] and not igual(an['filas'][n], tk[c]):
            mal.append(f'anillo fila {n}: {an["filas"][n]} no es el color {c}')
        if n not in an['filas']:
            mal.append(f'anillo sin fila {n}')
    for k, n in enumerate(an['nombres']):
        if n in esperados and not igual(an['pedazos'][k], tk[esperados[n]]):
            mal.append(f'anillo pedazo {n}: {an["pedazos"][k]} no es el color {esperados[n]}')
    li = await lee_lista(pg)
    for n, c in esperados.items():
        if n in li and not igual(li[n], tk[c]):
            mal.append(f'Tu lista {n}: {li[n]} no es el color {c}')
        if n not in li:
            mal.append(f'Tu lista sin {n}')
    if historial:
        for n, c in esperados.items():
            h = await lee_historial(pg, n)
            if not h or not igual(h['barra'], tk[c]) or not igual(h['llave'], tk[c]):
                mal.append(f'historial {n}: {h} no es el color {c}')
    return mal


async def extra_a(pg, ident, monto):
    await a_pestana(pg, 'today')
    await pg.click('#view [data-action=extra]'); await esperar(pg, 500)
    await pg.select_option('#xDebt', ident)
    await pg.fill('#xAmt', str(monto)); await esperar(pg, 300)
    await pg.click('#xBtn'); await esperar(pg, 1500)
    await cerrar_hoja(pg)


async def agregar(pg, nombre, bal=100000, mn=5000, due=5, apr=20):
    await a_pestana(pg, 'debts')
    await pg.click('#view [data-action=edit][data-id=""]'); await esperar(pg, 500)
    await pg.fill('#dName', nombre); await pg.fill('#dBal', str(bal)); await pg.fill('#dApr', str(apr)); await pg.fill('#dMin', str(mn)); await pg.fill('#dDue', str(due))
    await pg.click('#sheet [data-action=debt-save]'); await esperar(pg, 600)


async def quitar(pg, nombre):
    assert await abrir_deuda(pg, nombre)
    await pg.click('#sheet [data-action=edit]'); await esperar(pg, 500)
    await pg.click('#sheet [data-action=debt-remove]'); await esperar(pg, 500)
    await pg.click('[data-action=confirm-yes]'); await esperar(pg, 700)
    await cerrar_hoja(pg)


def pagos_para(debts):
    return [pago('p' + d['id'], d['id'], '2026-09-05', max(1, d['min']), 100) for d in debts if d['balance'] > 0]


# ================================================================ 1 · el color no cambia con el orden por saldo
async def caso_estable(nueva):
    R = {}
    ds = [deu('a', 'Tarjeta A', 310000, 15000, 5, 4), deu('b', 'Prestamo B', 900000, 40000, 15, 1, tipo='loan', apr=20), deu('c', 'Visa C', 150000, 8000, 25, 3),
          deu('d', 'Moto D', 480000, 20000, 12, 0, tipo='loan', apr=18)]
    ctx, pg, errs = await nueva(390, 844, est=est(ds, pagos_para(ds), budget=200000), reloj=RELOJ)
    esp = {d['name']: d['color'] for d in ds}
    tk = await tokens(pg)
    R['ok_control_seis_colores_distintos'] = len({tuple(rgb(x)[:3]) for x in tk}) == 6
    orden = lambda e: [d['id'] for d in sorted(e['debts'], key=lambda d: -d['balance'])]
    e0 = await guardado(pg); o0 = orden(e0)
    R['ok_control_el_puesto_no_es_el_color'] = any(esp[d['name']] != o0.index(d['id']) for d in e0['debts'])
    R['paso0'] = await cuatro_lugares(pg, esp); R['ok_paso0_cuatro_lugares'] = not R['paso0']
    ordenes = [o0]
    for k, (ident, monto) in enumerate([('b', 650000), ('d', 200000)], 1):
        await extra_a(pg, ident, monto)
        e = await guardado(pg); ordenes.append(orden(e))
        R[f'ok_control_orden_cambio_{k}'] = ordenes[-1] != ordenes[-2]
        R[f'paso{k}'] = await cuatro_lugares(pg, esp); R[f'ok_paso{k}_cuatro_lugares'] = not R[f'paso{k}']
    R['ok_guardado_igual'] = await colores_guardados(pg) == {d['id']: d['color'] for d in ds}
    R['errores'] = errs; await ctx.close()
    return R


# ================================================================ 2 · la regla 4
async def caso_regla4(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844, est=est([], [], budget=0), reloj=RELOJ)
    malos = []
    for n in range(14):    # con n deudas, la que se agrega es la n+1; incluye 1, 6, 7 y 13
        antes = [d.get('color') for d in (await guardado(pg))['debts']]
        await agregar(pg, f'Nueva {n}', due=1 + n)
        e = await guardado(pg)
        nuevo = e['debts'][-1].get('color')
        if nuevo != regla4(antes) or len(e['debts']) != n + 1:
            malos.append({'con': n, 'dio': nuevo, 'esperaba': regla4(antes)})
    R['ok_secuencia_0_a_13'] = not malos; R['malos'] = malos
    R['colores_finales'] = [d.get('color') for d in (await guardado(pg))['debts']]
    R['ok_secuencia_exacta'] = R['colores_finales'] == [0, 1, 2, 3, 4, 5, 0, 1, 2, 3, 4, 5, 0, 1]
    await ctx.close()
    # una quitada libera su color (con 6, 7 y 13 deudas); pagadas, cuotas y «Faltan de anotar» cuentan (regla 11 del spec, primera parte)
    esc = {
        'quitar_con_6': ([0, 1, 2, 3, 4, 5], 2),
        'quitar_con_7': ([0, 1, 2, 3, 4, 5, 0], 4),
        'quitar_con_13': ([0, 1, 2, 3, 4, 5, 0, 1, 2, 3, 4, 5, 0], 3),
    }
    for nm, (cols, quita) in esc.items():
        ds = [deu(f'x{i}', f'Deuda {i}', 100000 + i * 1000, 3000, 1 + i, c) for i, c in enumerate(cols)]
        ctx, pg, errs2 = await nueva(390, 844, est=est(ds, [], budget=400000), reloj=RELOJ)
        ix = cols.index(quita)
        await quitar(pg, f'Deuda {ix}')
        antes = [d.get('color') for d in (await guardado(pg))['debts']]
        await agregar(pg, 'Reemplazo', due=9)
        nuevo = (await guardado(pg))['debts'][-1].get('color')
        R[f'ok_{nm}'] = nuevo == regla4(antes) == quita and len(antes) == len(cols) - 1
        R[f'info_{nm}'] = {'antes': antes, 'nuevo': nuevo}
        errs += errs2; await ctx.close()
    cuentan = {
        'pagada_cuenta': [deu('p0', 'P0', 10000, 3000, 1, 0), deu('p1', 'P1', 10000, 3000, 2, 1), deu('p2', 'P2', 10000, 3000, 3, 2), deu('p3', 'P3', 10000, 3000, 4, 3),
                          deu('p4', 'P4', 10000, 3000, 5, 4), deu('p5', 'P5', 0, 3000, 6, 5)],
        'cuotas_cuenta': [deu('c0', 'C0', 10000, 3000, 1, 0), deu('c1', 'C1', 10000, 3000, 2, 1), deu('c2', 'C2', 10000, 3000, 3, 2), deu('c3', 'C3', 10000, 3000, 4, 3),
                          deu('c4', 'C4', 10000, 3000, 5, 4), deu('c5', 'C5', 9000, 3000, 6, 5, tipo='cuotas', apr=0, n=3)],
        'faltan_de_anotar_cuenta': [deu('o0', 'O0', 10000, 3000, 1, 0), deu('o1', 'O1', 10000, 3000, 2, 1), deu('o2', 'O2', 10000, 3000, 3, 2), deu('o3', 'O3', 10000, 3000, 4, 3),
                                    deu('o4', 'O4', 10000, 3000, 5, 4), deu('o5', 'O5', 10000, 3000, 6, 5, onb=True)],
    }
    for nm, ds in cuentan.items():
        ctx, pg, errs2 = await nueva(390, 844, est=est(ds, [], budget=40000), reloj=RELOJ)
        antes = [d.get('color') for d in (await guardado(pg))['debts']]
        await agregar(pg, 'Nueva', due=9)
        e = await guardado(pg)
        nuevo = e['debts'][-1].get('color')
        # si la que cuenta se ignorara, el color 5 quedaría libre y la nueva tomaría 5; contándola, la nueva toma 0
        R[f'ok_{nm}'] = nuevo == regla4(antes) == 0 and len(antes) == 6
        R[f'info_{nm}'] = {'antes': antes, 'nuevo': nuevo, 'n': len(e['debts'])}
        errs += errs2; await ctx.close()
    R['errores'] = errs
    return R


# ================================================================ 3 · la regla 5, con datos de la v7.113 (sin color)
async def caso_regla5(nueva):
    R = {}
    casos = {
        'ocho_sin_color': [None] * 8,
        'mezcla': [None, 3, None, 3, None, 5, None],
        'una': [None],
        'siete_con_pagada': [None, None, None, None, None, None, None],
    }
    for nm, cols in casos.items():
        ds = [deu(f'x{i}', f'Deuda {i}', (0 if (nm == 'siete_con_pagada' and i == 2) else 100000 + 70000 * (i % 3)), 3000, 1 + i, c) for i, c in enumerate(cols)]
        ctx, pg, errs = await nueva(390, 844, est=est(ds, [], budget=300000), reloj=RELOJ)
        esp = regla5(cols)
        got = [d.get('color') for d in (await guardado(pg))['debts']]
        R[f'ok_{nm}_al_abrir'] = got == esp
        R[f'info_{nm}'] = {'dio': got, 'esperaba': esp}
        # una sola vez: reordenar saldos (un pago extra), agregar otra deuda y recargar no cambia las que ya tienen
        if len(ds) > 1:
            await extra_a(pg, 'x0', 90000)
        await agregar(pg, 'Otra', due=3)
        despues = [d.get('color') for d in (await guardado(pg))['debts']]
        R[f'ok_{nm}_no_cambian'] = despues[:len(esp)] == esp and despues[-1] == regla4(esp)
        await pg.reload(); await esperar(pg, 900)
        recarga = [d.get('color') for d in (await guardado(pg))['debts']]
        R[f'ok_{nm}_recargar'] = recarga == despues
        R[f'errores_{nm}'] = errs; await ctx.close()
    # los 7 ejemplos: cada deuda con color entero 0-5, igual que el modelo en el orden de la lista
    ctx, pg, errs = await nueva(390, 844, est=est([], [], budget=0), reloj=RELOJ)
    from _v766 import cargar_ejemplo
    for k in ('base', 'cards', 'small', 'house', 'tight', 'split', 'cuotas'):
        await cargar_ejemplo(pg, k)
        cols = [d.get('color') for d in (await guardado(pg))['debts']]
        R[f'ok_ejemplo_{k}'] = bool(cols) and cols == regla5([None] * len(cols))
        R[f'info_ejemplo_{k}'] = cols
    R['errores_ejemplos'] = errs; await ctx.close()
    return R


# ================================================================ 4 · elegir el color
async def caso_elegir(nueva):
    R = {}
    for L in ('es', 'en'):
        ds = [deu('a', 'Tarjeta A', 310000, 15000, 5, 0), deu('b', 'Prestamo B', 900000, 40000, 15, 1, tipo='loan', apr=20), deu('c', 'Visa C', 150000, 8000, 25, 1)]
        ctx, pg, errs = await nueva(390, 844, est=est(ds, pagos_para(ds), budget=200000, lang=L), reloj=RELOJ)
        tk = await tokens(pg)
        nm = NOM[L]
        assert await abrir_deuda(pg, 'Tarjeta A')
        fila = await pg.evaluate("""()=>{const r=document.querySelector('#sheet .dc-row');return r?{t:r.innerText.replace(/\\s+/g,' ').trim(),dot:getComputedStyle(r.querySelector('.dc-dot')).backgroundColor}:null}""")
        R[f'ok_{L}_fila_color'] = bool(fila) and fila['t'] == f'Color {nm[0]} ›' and igual(fila['dot'], tk[0])
        await pg.click('#sheet [data-action=dcol]'); await esperar(pg, 700)
        leer = """()=>{const s=document.getElementById('sheet');return {titulo:s.querySelector('h3').textContent.trim(),
          botones:[...s.querySelectorAll('.dc-cs .bg-c')].map(b=>({n:b.querySelector('span:nth-child(2)').textContent.trim(),on:b.getAttribute('aria-pressed')==='true',cls:b.classList.contains('on'),
             uso:(b.querySelector('.bg-cu')||{textContent:''}).textContent.trim(),pt:getComputedStyle(b.querySelector('.bg-ci')).backgroundColor})),
          barra:getComputedStyle(s.querySelector('.dc-prev .dcar-bar i')).backgroundColor,listo:(s.querySelector('[data-action=dc-ok]')||{textContent:''}).textContent.trim()}}"""
        h = await pg.evaluate(leer)
        R[f'ok_{L}_titulo'] = h['titulo'] == TIT[L].replace('{debt}', 'Tarjeta A')
        R[f'ok_{L}_seis_nombres_en_orden'] = [b['n'] for b in h['botones']] == nm
        R[f'ok_{L}_puntos_son_los_tokens'] = all(igual(b['pt'], tk[i]) for i, b in enumerate(h['botones']))
        R[f'ok_{L}_uno_marcado_el_actual'] = [b['on'] for b in h['botones']] == [True] + [False] * 5 and [b['cls'] for b in h['botones']] == [True] + [False] * 5
        R[f'ok_{L}_en_deuda'] = h['botones'][1]['uso'] == EN_GRUPO[L].replace('{g}', 'Prestamo B, Visa C') and all(h['botones'][i]['uso'] == '' for i in (0, 2, 3, 4, 5))
        R[f'ok_{L}_listo'] = h['listo'] == LISTO[L]
        # tocar marca, no guarda
        await pg.locator('#sheet .dc-cs .bg-c').nth(5).click(); await esperar(pg, 300)
        h2 = await pg.evaluate(leer)
        R[f'ok_{L}_tocar_marca'] = [b['on'] for b in h2['botones']] == [False] * 5 + [True] and igual(h2['barra'], tk[5]) and h2['titulo'] == h['titulo']
        R[f'ok_{L}_tocar_no_guarda'] = (await colores_guardados(pg))['a'] == 0
        # Atrás sin Listo: nada cambia
        await toca_afuera(pg, position={'x': 100, 'y': 8}); await esperar(pg, 700)   # «Atrás» de la hoja corta: tocar lo oscuro de arriba
        R[f'ok_{L}_atras_vuelve_a_la_deuda'] = await pg.evaluate("()=>{const s=document.getElementById('sheet');return s.classList.contains('open')&&!s.querySelector('.dc-cs')&&!!s.querySelector('.dc-row')}")
        R[f'ok_{L}_atras_no_guarda'] = (await colores_guardados(pg))['a'] == 0
        await cerrar_hoja(pg)
        mal = await cuatro_lugares(pg, {'Tarjeta A': 0, 'Prestamo B': 1, 'Visa C': 1})
        R[f'ok_{L}_atras_cuatro_lugares_igual'] = not mal; R[f'mal_atras_{L}'] = mal
        # Listo guarda y vuelve a la hoja de la deuda
        assert await abrir_deuda(pg, 'Tarjeta A')
        await pg.click('#sheet [data-action=dcol]'); await esperar(pg, 600)
        await pg.locator('#sheet .dc-cs .bg-c').nth(5).click(); await esperar(pg, 300)
        await pg.click('#sheet [data-action=dc-ok]'); await esperar(pg, 800)
        vuelve = await pg.evaluate("""()=>{const s=document.getElementById('sheet');const r=s.querySelector('.dc-row');return {abierta:s.classList.contains('open'),dcol:!!s.querySelector('.dc-cs'),fila:r?r.innerText.replace(/\\s+/g,' ').trim():null}}""")
        R[f'ok_{L}_listo_vuelve_a_la_hoja_de_la_deuda'] = vuelve['abierta'] and not vuelve['dcol'] and vuelve['fila'] == f'Color {nm[5]} ›'
        R[f'ok_{L}_listo_guarda'] = (await colores_guardados(pg))['a'] == 5
        await cerrar_hoja(pg)
        mal = await cuatro_lugares(pg, {'Tarjeta A': 5, 'Prestamo B': 1, 'Visa C': 1})
        R[f'ok_{L}_listo_cuatro_lugares'] = not mal; R[f'mal_listo_{L}'] = mal
        await pg.reload(); await esperar(pg, 900)
        R[f'ok_{L}_recargar'] = (await colores_guardados(pg))['a'] == 5
        # no se pregunta al crear: ni el formulario de deuda nueva ni los 5 pasos de Armá tu plan traen la palabra «Color» ni los nombres
        await a_pestana(pg, 'debts')
        await pg.click('#view [data-action=edit][data-id=""]'); await esperar(pg, 500)
        tf = await pg.evaluate("()=>document.getElementById('sheet').innerText")
        R[f'ok_{L}_formulario_nuevo_sin_color'] = not re.search(r'\bcolor\b|' + '|'.join(NOM['es'] + NOM['en']), tf, re.I) and 'dName' in await pg.evaluate("()=>document.getElementById('sheet').innerHTML")
        await cerrar_hoja(pg)
        pasos = await pg.evaluate("""()=>{const o=[];try{closeSheet(true)}catch(e){};try{localStorage.removeItem(KEY+'.wizPausa')}catch(e){};tab='today';render(true);wiz=null;wizOpen();
          for(let s=1;s<=5;s++){try{wiz.step=s;render(true);o.push(document.getElementById('view').innerText)}catch(e){o.push('error')}}wiz=null;tab='today';render(true);return o}""")
        R[f'ok_{L}_armatuplan_sin_color'] = len(pasos) == 5 and not any(re.search(r'\bcolor\b|' + '|'.join(NOM['es'] + NOM['en']), p, re.I) for p in pasos)
        R[f'errores_{L}'] = errs; await ctx.close()
    # el color no es un dato: elegirlo en un ejemplo no hace que «Cargar otro ejemplo» pregunte si ya cambiaste datos; un dato de verdad sí
    from _v766 import abrir_ajustes
    ctx, pg, errs = await nueva(390, 844, est=est([], [], budget=0), reloj=RELOJ)
    from _v766 import cargar_ejemplo
    await cargar_ejemplo(pg, 'base')
    nom0 = (await pg.evaluate("()=>S.debts[0].name"))
    assert await abrir_deuda(pg, nom0)
    await pg.click('#sheet [data-action=dcol]'); await esperar(pg, 600)
    await pg.locator('#sheet .dc-cs .bg-c').nth(3).click(); await pg.click('#sheet [data-action=dc-ok]'); await esperar(pg, 700)
    await cerrar_hoja(pg)
    R['ok_control_color_cambio'] = (await pg.evaluate("()=>S.debts[0].color")) == 3

    async def pregunta(otro):
        await abrir_ajustes(pg)
        await pg.click('#view [data-action=more]'); await esperar(pg, 650)
        await pg.click(f'#sheet [data-action=demo-load][data-k="{otro}"]'); await esperar(pg, 600)
        y = pg.locator('[data-action=confirm-yes]')
        pregunto = bool(await y.count() and await y.first.is_visible())
        if pregunto:
            await y.first.click(); await esperar(pg, 700)
        await cerrar_hoja(pg)
        return pregunto
    R['ok_color_no_cuenta_como_dato'] = not await pregunta('cards')
    await extra_a(pg, await pg.evaluate("()=>S.debts.find(d=>d.balance>1000).id"), 500)
    R['ok_control_un_dato_si_pregunta'] = await pregunta('small')
    R['errores_huella'] = errs; await ctx.close()
    return R


# ================================================================ 5 · archivos (y otro teléfono: no comprobado aquí)
async def caso_archivos(nueva):
    import tempfile
    R = {}
    ctx, pg, errs = await nueva(390, 844, est=est([deu('z', 'Previa', 1000, 100, 1, 0)], [], budget=100), reloj=RELOJ)
    malos = {'6': 6, 'menos1': -1, 'decimal': 2.5, 'texto3': '3', 'nulo': None, 'verdadero': True, 'texto_vacio': '', 'grande': 1e9, 'lista': [1]}
    validos = {'cero': 0, 'tres': 3, 'cinco': 5}
    for grupo, caso in (('malo', malos), ('valido', validos)):
        for nm, v in caso.items():
            ds = [deu('a', 'Uno', 100000, 5000, 5), deu('b', 'Dos', 200000, 6000, 6, 1), deu('c', 'Tres', 300000, 7000, 7, 2)]
            ds[0]['color'] = v
            arch = est(ds, pagos_para(ds), budget=40000)
            f = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False); json.dump(arch, f); f.close()
            await pg.evaluate("()=>{try{closeSheet(true)}catch(e){};S=sample();S.onboarded=true;S.toured=true;S.tips={today:1,debts:1,money:1,progress:1};save(true);render()}")
            await pg.evaluate("()=>shSettings()"); await esperar(pg, 400)
            await pg.set_input_files('#restoreFile', f.name); await esperar(pg, 500)
            y = pg.locator('#confirmYes')
            if await y.count() and await y.first.is_visible():
                await y.first.click(); await esperar(pg, 700)
            os.unlink(f.name)
            e = await guardado(pg)
            nombres = [d['name'] for d in e['debts']]
            c0 = e['debts'][0].get('color') if e['debts'] else 'sin deudas'
            if grupo == 'malo':
                ok = nombres == ['Uno', 'Dos', 'Tres'] and isinstance(c0, int) and not isinstance(c0, bool) and 0 <= c0 <= 5 and c0 == regla4([1, 2])
            else:
                ok = nombres == ['Uno', 'Dos', 'Tres'] and c0 == v
            R[f'ok_{grupo}_{nm}'] = ok
            if not ok:
                R[f'dio_{nm}'] = {'color': c0, 'nombres': nombres}
            await pg.evaluate("()=>{try{closeSheet(true)}catch(e){};setScr=null}")
    R['info_otro_telefono'] = 'no comprobado: la rama de okShared/sync no se corre aquí'
    R['errores'] = errs; await ctx.close()
    return R


# ================================================================ 6 · contraste de la barrita (pixeles reales)
def fila_pixeles(png, y):
    from PIL import Image
    im = Image.open(io.BytesIO(png)).convert('RGB')
    return [im.getpixel((x, y)) for x in range(im.width)]


def cerca(p, c, tol=8):
    return all(abs(a - b) <= tol for a, b in zip(p[:3], c[:3]))


async def caso_contraste(nueva):
    R = {}
    for tema in ('light', 'dark'):
        ds = [deu(f'x{i}', f'Deuda {i}', 100000, 5000, 1 + i, i) for i in range(6)]
        ps = [pago(f'p{i}', f'x{i}', '2026-09-05', 100000 + 0, 0) for i in range(6)]    # 50 % pagado: capital 100000 de 200000
        ctx, pg, errs = await nueva(390, 1400, est=est(ds, ps, budget=60000, theme=tema), reloj=RELOJ)
        await a_pestana(pg, 'debts')
        tk = await tokens(pg)
        # v7.114 · spec 6bq.5b 1 (M1): en Deudas ya no hay carrusel ni barrita con hueco (6bp.1 reglas 7 y 8 hablaban de ella); el color de cada deuda es
        # el punto de su fila en la lista. Se mide lo mismo que pedía la regla 8, con pixeles reales: el punto es del color de su deuda y llega a 3:1
        # contra lo que tiene detrás (el pixel de al lado, en la fila).
        nombres = await pg.evaluate("""()=>[...document.querySelectorAll('#view #dList .row-btn .name')].map(e=>e.firstChild.textContent)""")
        malos = []; filas = []
        for k, nom in enumerate(nombres):
            it = await pg.evaluate("""(n)=>{const c=[...document.querySelectorAll('#view #dList .row-btn')].find(c=>c.querySelector('.name').firstChild.textContent===n);c.scrollIntoView({block:'center'});
              const i=c.querySelector('.ring-dot');if(!i)return null;const r=i.getBoundingClientRect();return {x:r.left,y:r.top,w:r.width,h:r.height}}""", nom)
            if not it or it['w'] < 1:
                filas.append({'n': nom, 'punto': None}); malos.append(filas[-1]); continue
            await esperar(pg, 150)
            x0 = max(0, int(it['x']) - 6)
            png = await pg.screenshot(clip={'x': x0, 'y': int(it['y'] + it['h'] / 2), 'width': int(it['w']) + 12, 'height': 1})
            px = fila_pixeles(png, 0)
            centro = px[int(it['x'] + it['w'] / 2) - x0]; detras = px[max(0, int(it['x']) - 4 - x0)]
            tok = rgb(tk[k])[:3]
            c_ct = contraste('rgb(%d, %d, %d)' % tuple(centro[:3]), 'rgb(%d, %d, %d)' % tuple(detras[:3]))
            filas.append({'n': nom, 'punto': list(centro[:3]), 'detras': list(detras[:3]), 'ancho': it['w'], 'contraste_vs_lo_de_detras': c_ct})
            if not cerca(centro, tok, 10) or (c_ct or 0) < 3:
                malos.append(filas[-1])
        R[f'info_{tema}'] = filas
        R[f'ok_{tema}_punto_de_su_color'] = len(filas) == 6 and all(f.get('punto') and cerca(f['punto'], rgb(tk[k])[:3], 10) for k, f in enumerate(filas))
        R[f'ok_{tema}_punto_3a1'] = not malos and len(filas) == 6
        if malos:
            R[f'malos_{tema}'] = malos
        # con 0 % pagado (6bp.1 regla 7: la barrita no mostraba color): con la lista (6bq.5b 1) el punto lleva el color de la deuda siempre
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}")
        ds0 = [deu(f'x{i}', f'Deuda {i}', 100000, 5000, 1 + i, i) for i in range(6)]
        await poner(pg, est(ds0, [], budget=60000, theme=tema))
        cero = await lee_carrusel(pg)
        R[f'ok_{tema}_cero_por_ciento_el_punto_lleva_su_color'] = len(cero) == 6 and all(igual(cero.get(f'Deuda {i}'), tk[i]) for i in range(6))
        R[f'errores_{tema}'] = errs; await ctx.close()
    return R


# ================================================================ 7 · pantallas, HTML y diccionario
MEDIDA_JS = """()=>{const W=innerWidth,out=[];const s=document.getElementById('sheet');const d=document.documentElement;
  for(const e of s.querySelectorAll('*')){const r=e.getBoundingClientRect();if(!r.width||!r.height)continue;const q=getComputedStyle(e);if(q.visibility==='hidden'||q.display==='none')continue;
    if(e.closest('.sr,[aria-hidden=true]')&&e.classList.contains('sr'))continue;
    if(r.left<-0.5||r.right>W+0.5)out.push((e.className||e.tagName)+' '+Math.round(r.left)+'..'+Math.round(r.right));}
  return {W,docSW:d.scrollWidth,bodySW:document.body.scrollWidth,sheetSW:s.scrollWidth,sheetCW:s.clientWidth,fuera:out.slice(0,6)}}"""


async def caso_pantallas(nueva):
    R = {}
    malos = {}; errs_todos = []
    feo = '<img src=x onerror="window.__x=1">&"'
    largo = 'Tarjeta de crédito Banco Nacional CR '[:40]
    for W, H in [(320, 568), (360, 740), (390, 844), (440, 956)]:
        for L in ('es', 'en'):
            for tema in ('light', 'dark'):
                ds = [deu('a', feo, 310000, 15000, 5, 4), deu('b', largo, 900000, 40000, 15, 1, tipo='loan', apr=20), deu('c', 'Visa', 150000, 8000, 25, 4)]
                ctx, pg, errs = await nueva(W, H, est=est(ds, pagos_para(ds), budget=200000, lang=L, theme=tema), reloj=RELOJ)
                d = []
                for nombre in (feo, largo):
                    cards = await pg.evaluate("()=>[...document.querySelectorAll('#view #dList .row-btn .name')].map(e=>e.firstChild.textContent)") if await a_pestana(pg, 'debts') is None else []   # v7.114 · spec 6bq.5b 1: filas de la lista (antes, tarjetas del carrusel)
                    if nombre not in cards:
                        d.append('no está la tarjeta ' + nombre[:12]); continue
                    assert await abrir_deuda(pg, nombre)
                    m = await pg.evaluate(MEDIDA_JS)
                    if m['fuera'] or m['docSW'] > m['W'] or m['bodySW'] > m['W'] or m['sheetSW'] > m['sheetCW'] + 1:
                        d.append({'hoja_deuda': m})
                    await pg.click('#sheet [data-action=dcol]'); await esperar(pg, 700)
                    m = await pg.evaluate(MEDIDA_JS)
                    if m['fuera'] or m['docSW'] > m['W'] or m['bodySW'] > m['W'] or m['sheetSW'] > m['sheetCW'] + 1:
                        d.append({'hoja_color': m})
                    h = await pg.evaluate("""()=>{const s=document.getElementById('sheet');return {t:s.querySelector('h3').textContent,img:s.querySelectorAll('img[src=x]').length,x:window.__x===1,
                      nombres:[...s.querySelectorAll('.dc-cs .bg-c')].length}}""")
                    esp_t = TIT[L].replace('{debt}', nombre)
                    if h['t'] != esp_t or h['img'] or h['x'] or h['nombres'] != 6:
                        d.append({'texto_o_html': h, 'esperaba': esp_t})
                    await toca_afuera(pg, position={'x': 5, 'y': 4}); await esperar(pg, 600)
                    await cerrar_hoja(pg)
                if d:
                    malos[f'{W}-{L}-{tema}'] = d
                errs_todos += errs; await ctx.close()
    R['ok_sin_desbordes_ni_html'] = not malos
    if malos:
        R['malos'] = dict(list(malos.items())[:4])
    R['info_combinaciones'] = 4 * 2 * 2
    # diccionario: paridad 1:1 y los textos de 6bp.2
    ctx, pg, errs = await nueva(390, 844, est=est([], [], budget=0), reloj=RELOJ)
    dic = json.loads(await pg.evaluate("()=>JSON.stringify({es:I18N.es,en:I18N.en})"))
    R['ok_paridad_de_claves'] = set(dic['es']) == set(dic['en'])
    esp = {'es': {'dcol_row': 'Color', 'dcol_t': 'Color de {debt}'}, 'en': {'dcol_row': 'Color', 'dcol_t': '{debt} color'}}
    for L in ('es', 'en'):
        for i, n in enumerate(NOM[L]):
            esp[L][f'dcol_{i}'] = n
    R['ok_textos_de_6bp2'] = all(dic[L].get(k) == v for L in esp for k, v in esp[L].items())
    R['errores_dic'] = errs; await ctx.close()
    R['errores'] = errs_todos
    return R


CASOS = [('estable', caso_estable), ('regla4', caso_regla4), ('regla5', caso_regla5), ('elegir', caso_elegir), ('archivos', caso_archivos),
         ('contraste', caso_contraste), ('pantallas', caso_pantallas)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'color v7.114'))
