"""color · v7.114 · spec 6bp.3 (el color de cada deuda) y 6bp.4 (I2: 12 colores en una fila que se desliza). El punto 8 (cifras iguales) es igual_color.py.

Regla 12: la escribió quien no construyó el color ni la I2, desde el spec 6bp.1 a 6bp.4. Lo esperado sale del spec: los 12 colores de la tabla de 6bp.4
(día y noche), los 12 nombres, y un modelo de la regla 4 escrito aquí. La regla 11 de 6bp.1 (gris por cantidad en la tabla) ya no vale: 6bp.4 regla 2.

Casos (SOLO=nombre,nombre corre esos). Con la app de 6 colores (17bbb3cf) fallan todos. Con la I2 (6bb4e023) pasan 12 y quedan 2 en rojo por un mismo defecto de la app (hoja_quieta y pantallas):
  estable   · cada deuda conserva su color (también los de 7 a 12) al cambiar el orden por saldo: punto de la lista de Deudas (6bq.5b 1; antes, la barrita
              del carrusel), filas y pedazos del anillo, Tu lista e historial.
  regla4    · de 0 a 25 deudas, la nueva toma el primer color de los 12 que menos se usa (incluye 1, 6, 7, 12, 13 y 25); una quitada libera el suyo
              (con 6, 7, 12, 13 y 25); las pagadas, las cuotas y «Faltan de anotar» cuentan.
  regla5    · datos de la v7.113, sin color, con 1, 6, 7, 12, 13 y 25 deudas: cada una queda con color en el orden de la lista; recargar y agregar no los cambia; los 7 ejemplos.
  migra     · datos de la v7.114 de 6 colores hechos con la app de 6 colores de verdad (git 17bbb3cf): conservan su número y su nombre; la siguiente toma de los 12.
  elegir    · la hoja «Color de {debt}» (ES y EN): 12 nombres en el orden de la tabla, uno marcado, tocar marca sin guardar, «Atrás» no guarda, «Listo» guarda
              (un color de los nuevos) y vuelve; se ve en los 4 lugares; deuda nueva y Armá tu plan no preguntan color; el color no cuenta como dato cambiado.
  nombres   · en la hoja, cada uno de los 12 con su nombre exacto (texto a la vista, que es lo que lee el lector), ES y EN; elegir cada uno y «Listo»: la fila «Color»
              dice ese nombre; diccionario dcol_0 a dcol_11 con paridad 1:1. Los 6 nuevos: 6bp.4 punto 7 (Wilmer, 11 nov 06:31:55Z).
  fila      · la fila de la hoja a 320, 360, 390 y 440 (y 375), con cada uno de los 12 elegido: una sola fila que se desliza, al abrir un color queda cortado y el
              elegido se ve; al cambiar el ancho con la hoja abierta, también; se llega al último deslizando.
  en_deuda  · con los 12 colores en uso, «en {deuda}» sale debajo del color que usa otra deuda (en su columna, sin taparse), a 320, 390 y 440, ES y EN.
  hoja_quieta · lo que se desliza es la fila, no la hoja: con «en {deuda}» bajo un color que queda fuera de la vista, la hoja no gana ancho ni se mueve de lado
              (320, 360, 390 y 440). EN ROJO con 6bb4e023 (11 nov): el texto «en {deuda}» para el lector de pantalla (.sr, position:absolute) de un color
              que no se ve se sale de la fila y ensancha la hoja (a 320: 937 px de ancho para 318 a la vista; la rueda de lado mueve la hoja 300 px).
              Con `position:relative` en `#sheet .dc-cs .bg-c` pasa (copia aparte, no en la rama). La prueba no se afloja: el arreglo es de la app.
  anillo    · con 7, 8 y 13 deudas la tabla bajo el anillo no tiene ningún punto gris (color calculado y pixel); el pedazo «Otras» del anillo sí es gris.
  archivos  · restaurar un archivo y recibir del otro teléfono (okShared → applyShared) con color 12, −1, 2.5, «"3"», null…: se borra y se repone; 6 y 11 valen.
  contraste · los 12 tokens son los de la tabla de 6bp.4; el punto de cada deuda en la lista de Deudas (6bq.5b 1: ya no hay carrusel ni barrita) y el punto de la tabla
              del anillo: pixeles de pantalla, de su color y ≥ 3:1 contra lo que tienen detrás, día y noche; con 0 % pagado el punto de la lista lleva su color.
  historial · SOLO INFORMA: contraste entre los dos pedazos de la barra del historial de una deuda («Bajó la deuda» contra «Intereses»), 12 colores, día y noche.
  pantallas · 320, 360, 390 y 440, día y noche, ES y EN: nada fuera de pantalla en la hoja de la deuda y en «Color de»; HTML en nombres no se ejecuta; diccionario.
              EN ROJO con 6bb4e023 a 320 por lo mismo que hoja_quieta (la hoja «Color de» mide 377 y 426 px para 318); a 360, 390 y 440 pasa.
Con la integración de la v7.114 (fe399f0f, que ya trae el arreglo de la hoja) pasan los 14, con las dos letras.
M1 (v7.114 · spec 6bq.5b 1): «Tus deudas» solo en lista. Lo que leía el carrusel (.dcar-card, .dcar-bar) lee la fila de la lista (#dList .row-btn) y su punto
(.ring-dot). La muestra de la hoja «Color de» sigue siendo una tarjeta con barrita (.dc-prev): esa no cambió.
Usa assert; imprime un JSON por caso; reloj fijo. App: primer argumento o APP=. Correr también con FONTCONFIG_FILE=$PWD/letra-angosta.conf.
No comprobado: iPhone ni WebKit (el deslizar con el dedo y el imán de la fila); el respaldo real entre dos teléfonos (6bp.4 punto 9).
"""
import asyncio, io, json, os, re, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v766'))
from _v766 import estado, deuda, pago, poner, a_pestana, cerrar_hoja, reloj_de, fecha, esperar  # noqa: E402,F401
from _v764 import async_playwright, CHROME, hacer_nueva, correr_casos  # noqa: E402,F401
from _v763 import contraste, rgb  # noqa: E402
from _comun import KEY_POR_DEFECTO, servir  # noqa: E402
from _pant781 import toca_afuera  # noqa: E402

RELOJ = reloj_de(fecha('2026-10-02'))
NC = 12   # spec 6bp.4 regla 1: d.color es un entero de 0 a 11
NOM = {'es': ['Azul', 'Naranja', 'Turquesa', 'Morado', 'Mostaza', 'Fucsia', 'Verde', 'Rojo', 'Celeste', 'Café', 'Lila', 'Agua'],
       'en': ['Blue', 'Orange', 'Teal', 'Purple', 'Mustard', 'Fuchsia', 'Green', 'Red', 'Sky blue', 'Brown', 'Lilac', 'Aqua']}
# la tabla de 6bp.4 regla 1
HEX = {'light': ['#5277C7', '#B95C3A', '#009276', '#9C5EAA', '#9D7200', '#B25785', '#4D8C3E', '#BB565A', '#008AAF', '#B16512', '#8168BE', '#009192'],
       'dark': ['#7BA3F6', '#E98664', '#21BFA0', '#C889D7', '#CA9D33', '#E181B0', '#77B868', '#EB8182', '#09B7DC', '#DF8F48', '#AB93ED', '#00BDBE']}
REPO = os.path.abspath(os.path.join(AQUI, '..', '..'))
REF6 = os.environ.get('REF6', '17bbb3cf')   # la v7.114 de 6 colores
TIT = {'es': 'Color de {debt}', 'en': '{debt} color'}
EN_GRUPO = {'es': 'en {g}', 'en': 'in {g}'}
LISTO = {'es': 'Listo', 'en': 'Done'}


# ---------------------------------------------------------------- el modelo de la regla 4 (spec 6bp.1 y 6bp.4 regla 4): el primero, en el orden de la tabla, que menos deudas usan
def regla4(colores, nc=NC):
    n = [0] * nc
    for c in colores:
        if isinstance(c, int) and not isinstance(c, bool) and 0 <= c < nc:
            n[c] += 1
    return n.index(min(n))


def regla5(colores, nc=NC):
    """Las que no tienen color (None) lo toman en el orden de la lista, contando las que ya lo tienen."""
    out = list(colores)
    for i, c in enumerate(out):
        if c is None:
            out[i] = regla4([x for x in out if x is not None], nc)
    return out


def hex_rgb(h):
    return 'rgb(%d, %d, %d)' % tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def px_rgb(p):
    return 'rgb(%d, %d, %d)' % tuple(p[:3])


def uso_bien(visible, completo):
    """«en {deuda}» bajo un color: entero, o recortado con «…» cuando no cabe en dos renglones (fitCu, v7.81.1: el lector de pantalla recibe el texto entero aparte)."""
    if visible == completo:
        return True
    return bool(completo) and visible.endswith('…') and len(visible) >= 5 and completo.startswith(visible[:-1].rstrip())


async def pixel(pg, x, y):
    """El color de un pixel de la pantalla (de la foto, no del CSS)."""
    from PIL import Image
    png = await pg.screenshot(clip={'x': int(x), 'y': int(y), 'width': 1, 'height': 1})
    return Image.open(io.BytesIO(png)).convert('RGB').getpixel((0, 0))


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
    return [await pg.evaluate(TOKEN_JS, k) for k in range(1, NC + 1)]


# v8 · spec 6v8.4 «Hoja oscura = tokens de noche»: dentro de la hoja valen los 12 --ring-N de noche también de día. Lo que se lee en una hoja
# (filas del anillo, historial) se compara con el token tal como vale dentro de #sheetBody; lo de la pantalla, con el de la página.
LINEA_HOJA_JS = LINEA_JS.replace("document.body.appendChild(e)", "(document.getElementById('sheetBody')||document.body).appendChild(e)")
TOKEN_HOJA_JS = TOKEN_JS.replace("document.body.appendChild(e)", "(document.getElementById('sheetBody')||document.body).appendChild(e)")


async def tokens_hoja(pg):
    return [await pg.evaluate(TOKEN_HOJA_JS, k) for k in range(1, NC + 1)]


def igual(a, b):
    A, B = rgb(a), rgb(b)
    return bool(A and B and all(abs(x - y) <= 1 for x, y in zip(A[:3], B[:3])))


async def guardado(pg):
    e = await pg.evaluate("(k)=>{try{return JSON.parse(localStorage.getItem(k))}catch(e){return null}}", KEY_POR_DEFECTO)
    return e


async def colores_guardados(pg):
    e = await guardado(pg)
    return {d['id']: d.get('color') for d in e['debts']}


async def desplegar(pg):
    """spec 6v8.1 fila 31 (plegado): con más de 5 deudas vivas el camino muestra hasta la parada resaltada y las dos que siguen; el resto queda detrás de
    «Ver las otras {n}» (.rc-pliegue). Se toca esa fila, como la persona, para que todas las paradas se vean. Sin camino o sin plegado no hace nada."""
    b = pg.locator('#view .rc-ruta .rc-pliegue')
    if await b.count() and await b.first.is_visible():
        await b.first.scroll_into_view_if_needed(); await b.first.click(); await esperar(pg, 400)


async def abrir_deuda(pg, nombre):
    """Deudas › la fila de la lista con ese nombre. v7.114 · spec 6bq.5b 1 (M1): «Tus deudas» solo en lista; antes era la tarjeta del carrusel (.dcar-card)."""
    await a_pestana(pg, 'debts')
    await desplegar(pg)   # spec 6v8.1 fila 31: las paradas plegadas se abren con «Ver las otras {n}»
    ok = await pg.evaluate("""(n)=>{const c=[...document.querySelectorAll('#view #dList .row-btn')].find(c=>c.querySelector('.name').firstChild.textContent===n);if(!c)return false;c.setAttribute('data-colt','1');return true}""", nombre)
    if not ok:
        return False
    await pg.locator('[data-colt="1"]').first.scroll_into_view_if_needed()
    await pg.locator('[data-colt="1"]').first.click(); await esperar(pg, 700)
    await pg.evaluate("()=>document.querySelectorAll('[data-colt]').forEach(e=>e.removeAttribute('data-colt'))")
    return True


async def lee_carrusel(pg):
    """v7.114 · spec 6bq.5b 1 (M1): ya no hay carrusel ni barrita en Deudas; el color de cada deuda va en el punto de su fila de la lista (#dList).
    Una fila sin punto (o con un punto que no se ve) se informa como «sin punto»: no calza con ningún color. (El nombre de la función queda por los casos que la llaman.)"""
    await a_pestana(pg, 'debts')
    await desplegar(pg)   # spec 6v8.1 fila 31: con el camino plegado, las paradas de detrás de «Ver las otras {n}» no se ven hasta tocarla
    return await pg.evaluate("""()=>Object.fromEntries([...document.querySelectorAll('#view #dList .row-btn')].map(c=>{const i=c.querySelector('.ring-dot');const r=i?i.getBoundingClientRect():null;
      return [c.querySelector('.name').firstChild.textContent,i&&r.width>0&&r.height>0&&getComputedStyle(i).visibility!=='hidden'?getComputedStyle(i).backgroundColor:'sin punto']}))""")


async def lee_anillo(pg):
    await a_pestana(pg, 'debts')
    await pg.click('#view [data-action=total]'); await esperar(pg, 900)
    r = await pg.evaluate("""()=>({filas:Object.fromEntries([...document.querySelectorAll('#sheet .ring-rows .row-btn')].map(r=>[r.querySelector('.name').firstChild.textContent,getComputedStyle(r.querySelector('.ring-dot')).backgroundColor])),
      orden:[...document.querySelectorAll('#sheet .ring-rows .row-btn')].map(r=>[r.querySelector('.name').firstChild.textContent,getComputedStyle(r.querySelector('.ring-dot')).backgroundColor]),
      otras:(e=>e?getComputedStyle(e).backgroundColor:null)(document.querySelector('#sheet .ring-other .ring-dot')),otras_txt:(e=>e?e.innerText.trim():null)(document.querySelector('#sheet .ring-other')),
      pedazos:[...document.querySelectorAll('#sheet .ring-seg')].map(s=>getComputedStyle(s).stroke),
      nombres:[...document.querySelectorAll('#sheet .ring-hit')].map(s=>s.getAttribute('aria-label'))})""")
    await cerrar_hoja(pg)
    return r


async def lee_lista(pg):
    await a_pestana(pg, 'progress')
    # v8 (corredor, v8/css/01-corredor.css «Tu lista: ficha de color con su número»): el número lleva el color de la deuda de relleno (background:var(--c))
    # y el borde en 0 px; el borde de 0 px da el color del texto (el «punto blanco», que no es error: docs/v8/clasificacion-18-pruebas-viejas.md fila 5).
    # Se lee el color que se ve: el del borde si tiene grosor; si no, el del relleno.
    return await pg.evaluate("""()=>Object.fromEntries([...document.querySelectorAll('#tuLista .tl-row')].map(r=>{const cs=getComputedStyle(r.querySelector('.tl-num'));
      return [r.querySelector('.tl-name').textContent,parseFloat(cs.borderTopWidth)>0?cs.borderTopColor:cs.backgroundColor]}))""")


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
    tk = await tokens(pg); th = await tokens_hoja(pg)
    mal = []
    car = await lee_carrusel(pg)
    for n, c in esperados.items():
        if n not in car or not igual(car[n], tk[c]):
            mal.append(f'lista de Deudas {n}: {car.get(n)} no es el color {c} {tk[c]}')
    an = await lee_anillo(pg)
    for n, c in esperados.items():
        if n in an['filas'] and not igual(an['filas'][n], th[c]):   # v8 6v8.4: la fila va en la hoja
            mal.append(f'anillo fila {n}: {an["filas"][n]} no es el color {c}')
        if n not in an['filas']:
            mal.append(f'anillo sin fila {n}')
    for k, n in enumerate(an['nombres']):
        if n in esperados and not igual(an['pedazos'][k], th[esperados[n]]):   # v8 6v8.4: el anillo va en la hoja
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
            if not h or not igual(h['barra'], th[c]) or not igual(h['llave'], th[c]):   # v8 6v8.4: el historial va en la hoja
                mal.append(f'historial {n}: {h} no es el color {c}')
    return mal


async def extra_a(pg, ident, monto):
    await a_pestana(pg, 'today')
    await pg.evaluate("document.querySelector('#view [data-action=extra]').click()"); await esperar(pg, 500)
    await pg.select_option('#xDebt', ident)
    await pg.fill('#xAmt', str(monto)); await esperar(pg, 300)
    await pg.evaluate("()=>{const b=document.querySelector('#sheet.open #xFromSeg [data-v=otro]');if(b)b.click();}")  # 6v8.78 (P210): «¿De dónde salió esta plata?» → «De otro lado», el pago extra de siempre (K164, 29 nov)
    await pg.click('#xBtn'); await esperar(pg, 1500)
    await cerrar_hoja(pg)


async def agregar(pg, nombre, bal=100000, mn=5000, due=5, apr=20):
    await a_pestana(pg, 'debts')
    await pg.click('#view [data-action=edit][data-id=""]'); await esperar(pg, 500)
    await pg.fill('#dName', nombre); await pg.fill('#dBal', str(bal)); await pg.fill('#dApr', str(apr)); await pg.fill('#dMin', str(mn)); await pg.select_option('#dDue', str(due))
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
    ds = [deu('a', 'Tarjeta A', 310000, 15000, 5, 4), deu('b', 'Prestamo B', 900000, 40000, 15, 7, tipo='loan', apr=20), deu('c', 'Visa C', 150000, 8000, 25, 11),
          deu('d', 'Moto D', 480000, 20000, 12, 0, tipo='loan', apr=18)]
    ctx, pg, errs = await nueva(390, 844, est=est(ds, pagos_para(ds), budget=200000), reloj=RELOJ)
    esp = {d['name']: d['color'] for d in ds}
    tk = await tokens(pg)
    R['ok_control_doce_colores_distintos'] = len({tuple(rgb(x)[:3]) for x in tk if rgb(x) and rgb(x)[3] > .99}) == NC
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


# ================================================================ 2 · la regla 4 con 12 colores (6bp.4 regla 4)
async def caso_regla4(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844, est=est([], [], budget=0), reloj=RELOJ)
    malos = []
    for n in range(26):    # con n deudas, la que se agrega es la n+1: pasa por 1, 6, 7, 12, 13 y 25 deudas, y agrega la 26.ª
        antes = [d.get('color') for d in (await guardado(pg))['debts']]
        await agregar(pg, f'Nueva {n}', due=1 + n % 28)
        e = await guardado(pg)
        nuevo = e['debts'][-1].get('color')
        if nuevo != regla4(antes) or len(e['debts']) != n + 1:
            malos.append({'con': n, 'dio': nuevo, 'esperaba': regla4(antes)})
    R['ok_secuencia_0_a_25'] = not malos; R['malos'] = malos[:6]
    R['colores_finales'] = [d.get('color') for d in (await guardado(pg))['debts']]
    R['ok_secuencia_exacta'] = R['colores_finales'] == list(range(12)) + list(range(12)) + [0, 1]
    fin = R['colores_finales']
    for n in (1, 6, 7, 12, 13, 25):   # spec 6bp.4 regla 4: hasta 12, ninguno repetido; desde la 13.ª, el que menos se repite
        c = fin[:n]; veces = [c.count(k) for k in range(NC)]
        R[f'ok_con_{n}_deudas'] = len(c) == n and (len(set(c)) == n if n <= NC else max(veces) - min(veces) <= 1) and c == [k % NC for k in range(n)]
    await ctx.close()
    # una quitada libera su color; pagadas, cuotas y «Faltan de anotar» cuentan (6bp.1 regla 11, primera parte: sigue)
    doce = list(range(12))
    esc = {
        'quitar_con_6': ([0, 1, 2, 3, 4, 5], 2),
        'quitar_con_7': ([0, 1, 2, 3, 4, 5, 6], 4),
        'quitar_con_12': (doce, 9),
        'quitar_con_13': (doce + [0], 3),
        'quitar_con_25': (doce + doce + [0], 5),
    }
    for nm, (cols, quita) in esc.items():
        ds = [deu(f'x{i}', f'Deuda {i}', 100000 + i * 1000, 3000, 1 + i, c) for i, c in enumerate(cols)]
        ctx, pg, errs2 = await nueva(390, 844, est=est(ds, [], budget=400000), reloj=RELOJ)
        R[f'ok_control_{nm}_entran_como_estan'] = [d.get('color') for d in (await guardado(pg))['debts']] == cols
        ix = len(cols) - 1 - cols[::-1].index(quita)   # la última que usa ese color
        await quitar(pg, f'Deuda {ix}')
        antes = [d.get('color') for d in (await guardado(pg))['debts']]
        await agregar(pg, 'Reemplazo', due=9)
        nuevo = (await guardado(pg))['debts'][-1].get('color')
        R[f'ok_{nm}'] = nuevo == regla4(antes) == quita and len(antes) == len(cols) - 1
        R[f'info_{nm}'] = {'antes': antes, 'nuevo': nuevo}
        errs += errs2; await ctx.close()
    once = lambda p: [deu(f'{p}{i}', f'{p.upper()}{i}', 10000, 3000, 1 + i, i) for i in range(11)]
    cuentan = {
        'pagada_cuenta': once('p') + [deu('p11', 'P11', 0, 3000, 12, 11)],
        'cuotas_cuenta': once('c') + [deu('c11', 'C11', 9000, 3000, 12, 11, tipo='cuotas', apr=0, n=3)],
        'faltan_de_anotar_cuenta': once('o') + [deu('o11', 'O11', 10000, 3000, 12, 11, onb=True)],
    }
    for nm, ds in cuentan.items():
        ctx, pg, errs2 = await nueva(390, 844, est=est(ds, [], budget=80000), reloj=RELOJ)
        antes = [d.get('color') for d in (await guardado(pg))['debts']]
        await agregar(pg, 'Nueva', due=9)
        e = await guardado(pg)
        nuevo = e['debts'][-1].get('color')
        # si la que cuenta se ignorara, el color 11 quedaría libre y la nueva tomaría 11; contándola, la nueva toma 0
        R[f'ok_{nm}'] = nuevo == regla4(antes) == 0 and antes == doce
        R[f'info_{nm}'] = {'antes': antes, 'nuevo': nuevo, 'n': len(e['debts'])}
        errs += errs2; await ctx.close()
    R['errores'] = errs
    return R


# ================================================================ 3 · la regla 5, con datos de la v7.113 (sin color)
async def caso_regla5(nueva):
    R = {}
    casos = {
        'una': [None],
        'seis': [None] * 6,
        'siete_con_pagada': [None] * 7,
        'doce': [None] * 12,
        'trece': [None] * 13,
        'veinticinco': [None] * 25,
        'mezcla': [None, 3, None, 3, None, 9, None, 11, None],
    }
    for nm, cols in casos.items():
        ds = [deu(f'x{i}', f'Deuda {i}', (0 if (nm == 'siete_con_pagada' and i == 2) else 100000 + 70000 * (i % 3)), 3000, 1 + i, c) for i, c in enumerate(cols)]
        R[f'ok_control_{nm}_dato_sin_color'] = all(('color' in d) == (c is not None) for d, c in zip(ds, cols))
        ctx, pg, errs = await nueva(390, 844, est=est(ds, [], budget=600000), reloj=RELOJ)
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
    # los 7 ejemplos: cada deuda con color entero 0-11, igual que el modelo en el orden de la lista
    ctx, pg, errs = await nueva(390, 844, est=est([], [], budget=0), reloj=RELOJ)
    from _v766 import cargar_ejemplo
    for k in ('base', 'cards', 'small', 'house', 'tight', 'split', 'cuotas'):
        await cargar_ejemplo(pg, k)
        cols = [d.get('color') for d in (await guardado(pg))['debts']]
        R[f'ok_ejemplo_{k}'] = bool(cols) and cols == regla5([None] * len(cols))
        R[f'info_ejemplo_{k}'] = cols
    R['errores_ejemplos'] = errs; await ctx.close()
    return R


# ================================================================ 3b · datos de la v7.114 de 6 colores, hechos con esa app de verdad
def app_de_6():
    """La app de 6 colores (17bbb3cf, o VIEJA6=carpeta) servida aparte. Devuelve (base_url, de_donde) o (None, por qué)."""
    d = tempfile.mkdtemp(prefix='color6-')
    try:
        if os.environ.get('VIEJA6'):
            html = open(os.path.join(os.environ['VIEJA6'], 'index.html'), 'rb').read(); de = os.environ['VIEJA6']
        else:
            html = subprocess.run(['git', '-C', REPO, 'show', REF6 + ':app/index.html'], capture_output=True, check=True).stdout; de = 'git ' + REF6
    except Exception as ex:
        return None, type(ex).__name__
    open(os.path.join(d, 'index.html'), 'wb').write(html)
    open(os.path.join(d, 'manifest.webmanifest'), 'w').write('{}')
    srv = servir(d)
    return f'http://127.0.0.1:{srv.server_address[1]}', de


async def caso_migra(nueva):
    R = {}
    base6, de = app_de_6()
    R['info_app_de_6'] = de
    R['ok_control_hay_app_de_6'] = bool(base6)
    if not base6:
        return R
    ctx, pg, errs = await nueva(390, 844, est=est([], [], budget=0), reloj=RELOJ)
    c6 = await ctx.browser.new_context(viewport={'width': 390, 'height': 844}, locale='es-CR', service_workers='block', timezone_id='America/Costa_Rica', reduced_motion='reduce')
    p6 = await c6.new_page(); await p6.clock.install(time=RELOJ)
    e6 = []; p6.on('pageerror', lambda e: e6.append(str(e)))

    async def por_la_de_6(estado0):
        """Abre el estado en la app de 6 colores y devuelve lo que ella deja guardado."""
        await p6.goto(base6 + '/manifest.webmanifest')
        await p6.evaluate("([k,v])=>{localStorage.clear();localStorage.setItem(k,v)}", [KEY_POR_DEFECTO, json.dumps(estado0)])
        await p6.goto(base6 + '/index.html'); await p6.wait_for_function("()=>{const v=document.getElementById('view');return v&&v.children.length>0}"); await esperar(p6, 500)
        return await p6.evaluate("(k)=>JSON.parse(localStorage.getItem(k))", KEY_POR_DEFECTO)

    await p6.goto(base6 + '/index.html'); await esperar(p6, 500)
    R['ok_control_la_de_6_es_de_6'] = await p6.evaluate("()=>okCol(5)&&!okCol(6)")
    for n in (1, 6, 7, 12, 13, 25):
        ds = [deu(f'x{i}', f'Deuda {i}', 100000 + 70000 * (i % 3) + i, 3000, 1 + i) for i in range(n)]     # v7.113: sin color
        g6 = await por_la_de_6(est(ds, [], budget=600000))
        c6cols = [d.get('color') for d in g6['debts']]
        R[f'ok_control_{n}_la_de_6_pone_de_0_a_5'] = c6cols == regla5([None] * n, 6)
        await poner(pg, g6)
        got = [d.get('color') for d in (await guardado(pg))['debts']]
        R[f'ok_{n}_conserva_el_numero'] = got == c6cols
        await pg.reload(); await esperar(pg, 900)
        R[f'ok_{n}_recargar'] = [d.get('color') for d in (await guardado(pg))['debts']] == c6cols
        if n in (1, 7, 13):
            # el nombre del color es el mismo (6bp.4 regla 1: «conservan su nombre y su número»): la fila «Color» de la hoja de cada deuda
            mal = []
            for i in ([0] if n == 1 else [0, 5, n - 1]):
                assert await abrir_deuda(pg, f'Deuda {i}')
                fila = await pg.evaluate("()=>{const r=document.querySelector('#sheet .dc-row');return r?r.innerText.replace(/\\s+/g,' ').trim():null}")
                if fila != f'Color {NOM["es"][c6cols[i]]} ›':
                    mal.append([i, fila])
                await cerrar_hoja(pg)
            R[f'ok_{n}_mismo_nombre_de_color'] = not mal
        # la siguiente deuda ya se reparte entre los 12 (con la de 6 colores tomaría uno de los 6)
        await agregar(pg, 'Siguiente', due=3)
        gn = (await guardado(pg))['debts']
        R[f'ok_{n}_la_siguiente_toma_de_los_12'] = gn[-1].get('color') == regla4(c6cols) and [d.get('color') for d in gn[:-1]] == c6cols
        R[f'info_{n}'] = {'de_6': c6cols, 'siguiente': gn[-1].get('color'), 'esperaba': regla4(c6cols)}
    R['errores'] = errs; R['errores_de_6'] = e6
    await c6.close(); await ctx.close()
    return R


# ================================================================ 4 · elegir el color
LEER_HOJA = """()=>{const s=document.getElementById('sheet');return {titulo:s.querySelector('h3').textContent.trim(),
  botones:[...s.querySelectorAll('.dc-cs .bg-c')].map(b=>({n:b.querySelector('span:nth-child(2)').textContent.trim(),on:b.getAttribute('aria-pressed')==='true',cls:b.classList.contains('on'),
     uso:(b.querySelector('.bg-cu')||{textContent:''}).textContent.trim(),sr:(b.querySelector('.sr')||{textContent:''}).textContent.trim(),pt:getComputedStyle(b.querySelector('.bg-ci')).backgroundColor})),
  barra:getComputedStyle(s.querySelector('.dc-prev .dcar-bar i')).backgroundColor,listo:(s.querySelector('[data-action=dc-ok]')||{textContent:''}).textContent.trim()}}"""


async def caso_elegir(nueva):
    R = {}
    for L in ('es', 'en'):
        ds = [deu('a', 'Tarjeta A', 310000, 15000, 5, 0), deu('b', 'Prestamo B', 900000, 40000, 15, 8, tipo='loan', apr=20), deu('c', 'Visa C', 150000, 8000, 25, 8)]
        ctx, pg, errs = await nueva(390, 844, est=est(ds, pagos_para(ds), budget=200000, lang=L), reloj=RELOJ)
        tk = await tokens_hoja(pg)   # v8 · spec 6v8.4: todo este caso pasa en la hoja oscura, con los --ring-N de noche también de día
        nm = NOM[L]
        solo = lambda k: [i == k for i in range(NC)]
        assert await abrir_deuda(pg, 'Tarjeta A')
        fila = await pg.evaluate("""()=>{const r=document.querySelector('#sheet .dc-row');return r?{t:r.innerText.replace(/\\s+/g,' ').trim(),dot:getComputedStyle(r.querySelector('.dc-dot')).backgroundColor}:null}""")
        R[f'ok_{L}_fila_color'] = bool(fila) and fila['t'] == f'Color {nm[0]} ›' and igual(fila['dot'], tk[0])
        await pg.click('#sheet [data-action=dcol]'); await esperar(pg, 700)
        h = await pg.evaluate(LEER_HOJA)
        R[f'ok_{L}_titulo'] = h['titulo'] == TIT[L].replace('{debt}', 'Tarjeta A')
        R[f'ok_{L}_doce_nombres_en_orden'] = [b['n'] for b in h['botones']] == nm
        R[f'ok_{L}_puntos_son_los_tokens'] = len(h['botones']) == NC and all(igual(b['pt'], tk[i]) for i, b in enumerate(h['botones']))
        R[f'ok_{L}_uno_marcado_el_actual'] = [b['on'] for b in h['botones']] == solo(0) and [b['cls'] for b in h['botones']] == solo(0)
        en8 = EN_GRUPO[L].replace('{g}', 'Prestamo B, Visa C')
        R[f'ok_{L}_en_deuda'] = len(h['botones']) == NC and uso_bien(h['botones'][8]['uso'], en8) and h['botones'][8]['sr'] == en8 and all(h['botones'][i]['uso'] == '' and h['botones'][i]['sr'] == '' for i in range(NC) if i != 8)
        R[f'info_{L}_en_deuda'] = h['botones'][8]['uso'] if len(h['botones']) == NC else None
        R[f'ok_{L}_listo'] = h['listo'] == LISTO[L]
        # tocar marca, no guarda (el 12.º: hay que deslizar la fila para llegar)
        await pg.locator('#sheet .dc-cs .bg-c').nth(11).click(); await esperar(pg, 300)
        h2 = await pg.evaluate(LEER_HOJA)
        R[f'ok_{L}_tocar_marca'] = [b['on'] for b in h2['botones']] == solo(11) and igual(h2['barra'], tk[11]) and h2['titulo'] == h['titulo']
        R[f'ok_{L}_tocar_no_guarda'] = (await colores_guardados(pg))['a'] == 0
        # Atrás sin Listo: nada cambia
        await toca_afuera(pg, position={'x': 100, 'y': 8}); await esperar(pg, 700)   # «Atrás» de la hoja corta: tocar lo oscuro de arriba
        R[f'ok_{L}_atras_vuelve_a_la_deuda'] = await pg.evaluate("()=>{const s=document.getElementById('sheet');return s.classList.contains('open')&&!s.querySelector('.dc-cs')&&!!s.querySelector('.dc-row')}")
        R[f'ok_{L}_atras_no_guarda'] = (await colores_guardados(pg))['a'] == 0
        await cerrar_hoja(pg)
        mal = await cuatro_lugares(pg, {'Tarjeta A': 0, 'Prestamo B': 8, 'Visa C': 8})
        R[f'ok_{L}_atras_cuatro_lugares_igual'] = not mal; R[f'mal_atras_{L}'] = mal
        # Listo guarda y vuelve a la hoja de la deuda
        assert await abrir_deuda(pg, 'Tarjeta A')
        await pg.click('#sheet [data-action=dcol]'); await esperar(pg, 600)
        await pg.locator('#sheet .dc-cs .bg-c').nth(11).click(); await esperar(pg, 300)
        await pg.click('#sheet [data-action=dc-ok]'); await esperar(pg, 800)
        vuelve = await pg.evaluate("""()=>{const s=document.getElementById('sheet');const r=s.querySelector('.dc-row');return {abierta:s.classList.contains('open'),dcol:!!s.querySelector('.dc-cs'),fila:r?r.innerText.replace(/\\s+/g,' ').trim():null}}""")
        R[f'ok_{L}_listo_vuelve_a_la_hoja_de_la_deuda'] = vuelve['abierta'] and not vuelve['dcol'] and vuelve['fila'] == f'Color {nm[11]} ›'
        R[f'ok_{L}_listo_guarda'] = (await colores_guardados(pg))['a'] == 11
        await cerrar_hoja(pg)
        mal = await cuatro_lugares(pg, {'Tarjeta A': 11, 'Prestamo B': 8, 'Visa C': 8})
        R[f'ok_{L}_listo_cuatro_lugares'] = not mal; R[f'mal_listo_{L}'] = mal
        await pg.reload(); await esperar(pg, 900)
        R[f'ok_{L}_recargar'] = (await colores_guardados(pg))['a'] == 11
        # no se pregunta al crear: ni el formulario de deuda nueva ni los 5 pasos de Armá tu plan traen la palabra «Color» ni los nombres
        # (sin «Café», «Agua», «Red», «Green», «Brown»: son palabras de todos los días y pueden salir en otra frase)
        raros = [n for n in NOM['es'] + NOM['en'] if n not in ('Café', 'Agua', 'Red', 'Green', 'Brown', 'Rojo', 'Verde')]
        pat = r'\bcolou?r\b|' + '|'.join(r'\b' + re.escape(n) + r'\b' for n in raros)
        await a_pestana(pg, 'debts')
        await pg.click('#view [data-action=edit][data-id=""]'); await esperar(pg, 500)
        tf = await pg.evaluate("()=>document.getElementById('sheet').innerText")
        R[f'ok_{L}_formulario_nuevo_sin_color'] = not re.search(pat, tf, re.I) and 'dName' in await pg.evaluate("()=>document.getElementById('sheet').innerHTML") \
            and not await pg.evaluate("()=>!!document.querySelector('#sheet .dc-cs,#sheet .dc-row,#sheet [data-action=dcol]')")
        await cerrar_hoja(pg)
        pasos = await pg.evaluate("""()=>{const o=[];try{closeSheet(true)}catch(e){};try{localStorage.removeItem(KEY+'.wizPausa')}catch(e){};tab='today';render(true);wiz=null;wizOpen();
          for(let s=1;s<=5;s++){try{wiz.step=s;render(true);o.push(document.getElementById('view').innerText+(document.querySelector('#view .dc-cs,#view .dc-row,#view [data-action=dcol]')?' color':''))}catch(e){o.push('error')}}wiz=null;tab='today';render(true);return o}""")
        R[f'ok_{L}_armatuplan_sin_color'] = len(pasos) == 5 and not any(re.search(pat, p, re.I) for p in pasos)
        R[f'errores_{L}'] = errs; await ctx.close()
    # el color no es un dato: elegirlo en un ejemplo no hace que «Cargar otro ejemplo» pregunte si ya cambiaste datos; un dato de verdad sí
    from _v766 import abrir_ajustes
    ctx, pg, errs = await nueva(390, 844, est=est([], [], budget=0), reloj=RELOJ)
    from _v766 import cargar_ejemplo
    await cargar_ejemplo(pg, 'base')
    nom0 = (await pg.evaluate("()=>S.debts[0].name"))
    assert await abrir_deuda(pg, nom0)
    await pg.click('#sheet [data-action=dcol]'); await esperar(pg, 600)
    await pg.locator('#sheet .dc-cs .bg-c').nth(9).click(); await pg.click('#sheet [data-action=dc-ok]'); await esperar(pg, 700)
    await cerrar_hoja(pg)
    R['ok_control_color_cambio'] = (await pg.evaluate("()=>S.debts[0].color")) == 9

    async def pregunta(otro):
        await abrir_ajustes(pg)
        await pg.evaluate("(()=>{const b=document.querySelector('#view .aj-grupo[data-g=ayuda] .reac-ir');if(!b)throw new Error('Ajustes sin la pantalla ayuda (fila 45, 6v8.40)');b.click()})()"); await pg.click('#sheet.open [data-action=more]'); await esperar(pg, 650)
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


# ================================================================ 4a · los 12 nombres, uno por uno (6bp.4 regla 1 y punto 7; los 6 nuevos aprobados por Wilmer el 11 nov 06:31:55Z)
NOMBRE_JS = """()=>{const s=document.getElementById('sheet');return [...s.querySelectorAll('.dc-cs .bg-c')].map(b=>{const n=b.querySelector('span:nth-child(2)'),r=n.getBoundingClientRect(),q=getComputedStyle(n);
  const dicho=b.getAttribute('aria-label')!=null?b.getAttribute('aria-label'):[...b.childNodes].filter(e=>!(e.nodeType===1&&e.getAttribute('aria-hidden')==='true')).map(e=>e.textContent.trim()).filter(Boolean).join(' ');
  return {c:b.dataset.c,visible:n.textContent,dicho,se_ve:r.width>4&&r.height>4&&q.visibility!=='hidden'&&q.display!=='none'&&+q.opacity>.9&&n.getAttribute('aria-hidden')!=='true'&&!n.closest('[aria-hidden=true]'),
    pt:getComputedStyle(b.querySelector('.bg-ci')).backgroundColor}})}"""


async def caso_nombres(nueva):
    """En la hoja «Color de {deuda}», cada uno de los 12 colores con su nombre exacto, en ES y EN: el texto a la vista (el código no usa aria-label: el lector lee ese mismo texto),
    al lado del punto de su color; al elegirlo y tocar «Listo», la fila «Color» de la hoja de la deuda dice ese nombre. Y el diccionario: dcol_0 a dcol_11, paridad 1:1."""
    R = {}
    for L in ('es', 'en'):
        ds = [deu('a', 'Tarjeta A', 310000, 15000, 5, 0)]     # una sola deuda: ningún «en {deuda}» se mezcla con el nombre
        ctx, pg, errs = await nueva(390, 844, est=est(ds, pagos_para(ds), budget=200000, lang=L), reloj=RELOJ)
        tk = await tokens_hoja(pg)   # v8 · spec 6v8.4: la hoja «Color de {deuda}» es oscura, con los --ring-N de noche
        await abrir_color(pg, 'Tarjeta A')
        b = await pg.evaluate(NOMBRE_JS)
        mal = [[i, x] for i, x in enumerate(b) if i >= NC or x['visible'] != NOM[L][i] or x['dicho'] != NOM[L][i] or not x['se_ve'] or x['c'] != str(i) or not igual(x['pt'], tk[i])]
        R[f'ok_{L}_doce_nombres_exactos_en_la_hoja'] = len(b) == NC and not mal
        R[f'info_{L}_nombres'] = [x['visible'] for x in b]
        if mal:
            R[f'mal_{L}_hoja'] = mal[:4]
        R[f'ok_{L}_ningun_nombre_repetido'] = len({x['visible'] for x in b}) == len(b) == NC
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}")
        # elegir cada uno: la fila «Color» de la hoja de la deuda dice su nombre
        filas = []
        for k in (list(range(1, NC)) + [0] if len(b) == NC else []):    # sin los 12 en la hoja no hay qué tocar: ya falló arriba
            await abrir_color(pg, 'Tarjeta A')
            await pg.locator('#sheet .dc-cs .bg-c').nth(k).click(); await esperar(pg, 250)
            await pg.click('#sheet [data-action=dc-ok]'); await esperar(pg, 700)
            fila = await pg.evaluate("()=>{const r=document.querySelector('#sheet .dc-row');return r?r.innerText.replace(/\\s+/g,' ').trim():null}")
            filas.append([k, fila, (await colores_guardados(pg))['a']])
            await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}")
        R[f'ok_{L}_la_fila_color_dice_cada_nombre'] = len(filas) == NC and all(f == f'Color {NOM[L][k]} ›' and g == k for k, f, g in filas)
        R[f'info_{L}_filas'] = [f for _, f, _ in filas]
        dic = json.loads(await pg.evaluate("()=>JSON.stringify({es:I18N.es,en:I18N.en})"))
        R[f'ok_{L}_diccionario_dcol_0_a_11'] = [dic[L].get(f'dcol_{i}') for i in range(NC)] == NOM[L]
        if L == 'es':
            claves = lambda x: sorted(k for k in dic[x] if k.startswith('dcol_'))
            R['ok_paridad_de_las_claves_dcol'] = claves('es') == claves('en') == sorted([f'dcol_{i}' for i in range(NC)] + ['dcol_row', 'dcol_t', 'dcol_t_onb'])   # dcol_t_onb: 6v8.95 punto 2 (B021, Wil 29 nov 07:05:33Z)
        R[f'errores_{L}'] = errs; await ctx.close()
    return R


# ================================================================ 4b · la fila que se desliza (6bp.4 regla 3)
FILA_JS = """()=>{const s=document.getElementById('sheet'),g=s.querySelector('.dc-cs');if(!g)return null;const R=e=>{const r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]};
 const q=getComputedStyle(g),ok=s.querySelector('[data-action=dc-ok]');
 return {W:innerWidth,H:innerHeight,fila:R(g),sl:g.scrollLeft,sw:g.scrollWidth,cw:g.clientWidth,sh:g.scrollHeight,ch:g.clientHeight,ox:q.overflowX,listo:ok?R(ok):null,
  bot:[...g.querySelectorAll('.bg-c')].map(b=>{const ci=b.querySelector('.bg-ci'),nm=b.querySelector('span:nth-child(2)'),cu=b.querySelector('.bg-cu');const rc=ci.getBoundingClientRect();
    const cx=(rc.left+rc.right)/2,cy=(rc.top+rc.bottom)/2;const el=(cx>=0&&cx<innerWidth&&cy>=0&&cy<innerHeight)?document.elementFromPoint(cx,cy):null;
    return {c:+b.dataset.c,on:b.classList.contains('on'),b:R(b),ci:R(ci),nm:R(nm),n:nm.textContent.trim(),arriba:!!(el&&b.contains(el))}})}}"""
MARGEN = 8   # un círculo de 48 px «cortado»: el borde de la fila lo cruza dejando 8 px o más a cada lado


def mira_fila(m, k):
    """Lo que 6bp.4 regla 3 pide al abrir con el color k elegido. Devuelve {nombre: bien?} y un resumen de lo medido."""
    if not m or len(m['bot']) != NC:
        return {'doce_botones': False}, {'botones': len(m['bot']) if m else None}
    L, T, Rr, B = m['fila']; bots = m['bot']; e = bots[k]
    der = [b['c'] for b in bots if b['ci'][0] + MARGEN <= Rr <= b['ci'][2] - MARGEN]
    izq = [b['c'] for b in bots if b['ci'][0] + MARGEN <= L <= b['ci'][2] - MARGEN]
    al_final = m['sl'] + m['cw'] >= m['sw'] - 1
    enteros = [b['c'] for b in bots if b['ci'][0] >= L - .5 and b['ci'][2] <= Rr + .5]
    ok = {
        'doce_botones': True,
        'una_sola_fila': all(abs(b['b'][1] - bots[0]['b'][1]) < 1 for b in bots),
        'se_desliza': m['sw'] > m['cw'] + 40 and m['ox'] in ('auto', 'scroll'),
        'fila_dentro_de_la_pantalla': L >= -.5 and Rr <= m['W'] + .5,
        'sin_deslizar_hacia_abajo': m['sh'] <= m['ch'] + 1,
        'elegido_marcado': [b['c'] for b in bots if b['on']] == [k],
        'elegido_a_la_vista': e['ci'][0] >= L - .5 and e['ci'][2] <= Rr + .5 and e['nm'][0] >= L - .5 and e['nm'][2] <= Rr + .5 and e['arriba'] and e['nm'][3] <= m['H'] + .5,
        'un_color_cortado': bool(der) or (al_final and bool(izq)),
    }
    return ok, {'sl': m['sl'], 'ancho_fila': round(Rr - L, 1), 'ancho_boton': round(bots[0]['b'][2] - bots[0]['b'][0], 1), 'enteros': enteros, 'cortado_der': der, 'cortado_izq': izq, 'al_final': al_final}


async def abrir_color(pg, nombre):
    assert await abrir_deuda(pg, nombre)
    await pg.click('#sheet [data-action=dcol]'); await esperar(pg, 700)


async def caso_fila(nueva):
    R = {}
    malos = {}; info = {}; errs_todos = []
    for W, H in [(320, 568), (360, 740), (375, 667), (390, 844), (440, 956)]:
        ctx, pg, errs = await nueva(W, H, est=est([], [], budget=0), reloj=RELOJ)
        info[W] = {}
        for k in range(NC):
            ds = [deu('a', 'Tarjeta A', 310000, 15000, 5, k), deu('b', 'Prestamo B', 900000, 40000, 15, (k + 5) % NC, tipo='loan', apr=20), deu('c', 'Visa C', 150000, 8000, 25, (k + 6) % NC)]
            await poner(pg, est(ds, pagos_para(ds), budget=200000))
            await abrir_color(pg, 'Tarjeta A')
            m = await pg.evaluate(FILA_JS)
            ok, res = mira_fila(m, k)
            if not ok.get('doce_botones'):     # sin los 12 en la hoja no hay fila que medir: falla aquí, sin seguir
                malos[f'{W}-elegido-{k}'] = {'falla': ['doce_botones'], **res}
                await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}")
                continue
            info[W][k] = [res.get('sl'), res.get('cortado_der'), res.get('cortado_izq')]
            if k == 0:
                info[W]['medidas'] = res
                # al abrir con el primero elegido, la fila está al principio y el cortado es el de la derecha, por la mitad
                ok['al_principio_cortado_a_la_derecha'] = res.get('sl') == 0 and len(res.get('cortado_der') or []) == 1
            if not all(ok.values()):
                malos[f'{W}-elegido-{k}'] = {'falla': [n for n, v in ok.items() if not v], **res}
            if k == 0:
                # tocar el cortado lo marca (y la fila no salta hasta esconder el que se tocó); deslizar hasta el final deja ver el último y se puede tocar
                cort = res['cortado_der'][0] if res.get('cortado_der') else None
                if cort is not None:
                    await pg.locator('#sheet .dc-cs .bg-c').nth(cort).click(); await esperar(pg, 400)
                    m2 = await pg.evaluate(FILA_JS); ok2, res2 = mira_fila(m2, cort)
                    if not ok2.get('elegido_marcado'):
                        malos[f'{W}-tocar-el-cortado'] = res2
                    # el spec pide el elegido a la vista «al abrir»; después de tocar el cortado no lo pide: se informa, no falla
                    info[W]['tocar_el_cortado_lo_deja_entero'] = bool(ok2.get('elegido_a_la_vista'))
                await pg.evaluate("()=>{const g=document.querySelector('#sheet .dc-cs');g.scrollLeft=g.scrollWidth}"); await esperar(pg, 400)
                m3 = await pg.evaluate(FILA_JS); u = m3['bot'][NC - 1]; L3, _, R3, _ = m3['fila']
                if not (m3['sl'] > 0 and u['ci'][0] >= L3 - .5 and u['ci'][2] <= R3 + .5 and u['arriba'] and u['n'] == NOM['es'][NC - 1]):
                    malos[f'{W}-deslizar-hasta-el-ultimo'] = {'sl': m3['sl'], 'ultimo': u}
                await pg.locator('#sheet .dc-cs .bg-c').nth(NC - 1).click(); await esperar(pg, 300)
                await pg.click('#sheet [data-action=dc-ok]'); await esperar(pg, 700)
                if (await colores_guardados(pg))['a'] != NC - 1:
                    malos[f'{W}-listo-con-el-ultimo'] = await colores_guardados(pg)
            await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}")
        errs_todos += errs; await ctx.close()
    R['ok_al_abrir_un_cortado_y_el_elegido_se_ve'] = not malos
    R['info_combinaciones'] = 5 * NC
    R['malos'] = dict(list(malos.items())[:8]); R['malos_n'] = len(malos)
    R['info_por_ancho'] = {str(W): v.get('medidas') for W, v in info.items()}
    R['info_despues_de_tocar_el_cortado_queda_entero'] = {str(W): v.get('tocar_el_cortado_lo_deja_entero') for W, v in info.items()}
    R['info_scroll_y_cortados_por_elegido'] = {str(W): ' · '.join(f'{k}: {v[k][0]:g} der{v[k][1]} izq{v[k][2]}' for k in range(NC) if k in v) for W, v in info.items()}
    # cambiar el ancho con la hoja abierta (girar el teléfono, partir la pantalla): la fila se vuelve a acomodar
    cambios = {}
    for (W0, W1) in [(440, 320), (320, 440), (390, 360)]:
        for k in (0, 7):
            ds = [deu('a', 'Tarjeta A', 310000, 15000, 5, k), deu('b', 'Prestamo B', 900000, 40000, 15, 3, tipo='loan', apr=20)]
            ctx, pg, errs = await nueva(W0, 844, est=est(ds, pagos_para(ds), budget=200000), reloj=RELOJ)
            await abrir_color(pg, 'Tarjeta A')
            await pg.set_viewport_size({'width': W1, 'height': 844}); await esperar(pg, 700)
            ok, res = mira_fila(await pg.evaluate(FILA_JS), k)
            if not all(ok.values()):
                cambios[f'{W0}-a-{W1}-elegido-{k}'] = {'falla': [n for n, v in ok.items() if not v], **res}
            errs_todos += errs; await ctx.close()
    R['ok_al_cambiar_el_ancho_sigue_cortado_y_a_la_vista'] = not cambios; R['malos_cambio_de_ancho'] = cambios
    R['errores'] = errs_todos
    return R


# ================================================================ 4c · «en {deuda}» debajo del color que usa otra deuda, con los 12 en uso
EN_JS = """()=>{const s=document.getElementById('sheet'),g=s.querySelector('.dc-cs');if(!g)return null;const R=e=>{const r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]};
 return {W:innerWidth,sh:g.scrollHeight,ch:g.clientHeight,bot:[...g.querySelectorAll('.bg-c')].map(b=>{const fl=g.getBoundingClientRect();g.scrollLeft+=b.getBoundingClientRect().left-fl.left-(g.clientWidth-b.offsetWidth)/2;
   const ci=b.querySelector('.bg-ci'),nm=b.querySelector('span:nth-child(2)'),cu=b.querySelector('.bg-cu'),sr=b.querySelector('.sr');
   let visto=false;if(cu){const r=cu.getBoundingClientRect();const el=document.elementFromPoint((r.left+r.right)/2,(r.top+r.bottom)/2);visto=!!(el&&(el===cu||cu.contains(el)||b.contains(el)));}
   return {c:+b.dataset.c,fila:R(g),b:R(b),ci:R(ci),nm:R(nm),cu:cu?R(cu):null,txt:cu?cu.textContent.trim():'',sr:sr?sr.textContent.trim():'',cabe:cu?cu.scrollHeight<=cu.clientHeight+1&&cu.scrollWidth<=cu.clientWidth+1:null,
     oculto:cu?cu.getAttribute('aria-hidden'):null,visto}})}}"""


def mira_en(m, esperado):
    """esperado = {índice de color: texto «en …»}. Devuelve la lista de lo que está mal."""
    mal = []
    if not m or len(m['bot']) != NC:
        return ['no hay 12 botones']
    for b in m['bot']:
        k = b['c']; esp = esperado.get(k, '')
        if b['txt'] != esp:
            mal.append(f'color {k}: dice «{b["txt"]}» y esperaba «{esp}»'); continue
        if not esp:
            continue
        cu = b['cu']; cx = (b['ci'][0] + b['ci'][2]) / 2
        if b['sr'] != esp or b['oculto'] != 'true':
            mal.append(f'color {k}: el lector no lo dice una sola vez ({b["sr"]!r}, aria-hidden {b["oculto"]})')
        if not (cu[1] >= b['nm'][3] - 1 and cu[1] >= b['ci'][3]):
            mal.append(f'color {k}: no está debajo del nombre del color ({cu} / nombre {b["nm"]})')
        if not (cu[0] >= b['b'][0] - .5 and cu[2] <= b['b'][2] + .5 and cu[0] <= cx <= cu[2]):
            mal.append(f'color {k}: no está en la columna de su color ({cu} / botón {b["b"]})')
        if not (cu[0] >= b['fila'][0] - .5 and cu[2] <= b['fila'][2] + .5 and cu[3] <= b['fila'][3] + .5 and cu[3] > cu[1] + 8 and b['visto']):
            mal.append(f'color {k}: cortado o tapado ({cu} / fila {b["fila"]}, visto {b["visto"]})')
        if b['cabe'] is False:
            mal.append(f'color {k}: el texto no cabe en su cajita')
    if m['sh'] > m['ch'] + 1:
        mal.append('la fila se desliza hacia abajo: %s > %s' % (m['sh'], m['ch']))
    return mal


async def caso_en_deuda(nueva):
    R = {}
    malos = {}; errs_todos = []
    for W, H in [(320, 568), (390, 844), (440, 956)]:
        for L in ('es', 'en'):
            # 13 deudas: «Mía» y otras 12, una en cada color (en otro orden que el de la tabla)
            otras = [deu(f'o{k}', f'Deu{k}', 100000 + 5000 * k, 3000, 1 + k, (k * 5) % NC) for k in range(NC)]
            ds = [deu('a', 'Mía', 310000, 15000, 5, 4)] + otras
            ctx, pg, errs = await nueva(W, H, est=est(ds, pagos_para(ds), budget=400000, lang=L), reloj=RELOJ)
            await abrir_color(pg, 'Mía')
            esp = {(k * 5) % NC: EN_GRUPO[L].replace('{g}', f'Deu{k}') for k in range(NC)}
            mal = mira_en(await pg.evaluate(EN_JS), esp)
            if len(esp) != NC:
                mal.append('control: los 12 colores no están en uso')
            if mal:
                malos[f'{W}-{L}-doce'] = mal[:6]
            await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}")
            # la misma deuda no se nombra a sí misma; dos deudas en un color de los nuevos salen juntas; un color sin uso, sin línea
            ds = [deu('a', 'Mía', 310000, 15000, 5, 10), deu('b', 'Carro', 900000, 40000, 15, 10, tipo='loan', apr=20), deu('c', 'Visa', 150000, 8000, 25, 6), deu('d', 'Moto', 150000, 8000, 25, 6)]
            await poner(pg, est(ds, pagos_para(ds), budget=400000, lang=L))
            await abrir_color(pg, 'Mía')
            mal = mira_en(await pg.evaluate(EN_JS), {10: EN_GRUPO[L].replace('{g}', 'Carro'), 6: EN_GRUPO[L].replace('{g}', 'Visa, Moto')})
            if mal:
                malos[f'{W}-{L}-cuatro'] = mal[:6]
            errs_todos += errs; await ctx.close()
    R['ok_en_deuda_debajo_de_su_color'] = not malos; R['malos'] = malos
    R['info_combinaciones'] = 3 * 2 * 2
    R['errores'] = errs_todos
    return R


# ================================================================ 4c2 · la hoja «Color de» no se desliza de lado: solo la fila
QUIETA_JS = """()=>{const s=document.getElementById('sheet'),g=s.querySelector('.dc-cs');return {botones:g?g.querySelectorAll('.bg-c').length:0,sr:g?g.querySelectorAll('.sr').length:0,
  sw:s.scrollWidth,cw:s.clientWidth,sl:s.scrollLeft,fila_sl:g?g.scrollLeft:null,doc:document.documentElement.scrollWidth,W:innerWidth}}"""


async def caso_hoja_quieta(nueva):
    """6bp.3 punto 7 («nada fuera de pantalla») con la fila de 6bp.4 regla 3: lo que se desliza es la fila de colores, no la hoja entera.
    Con «en {deuda}» debajo de un color que queda fuera de la vista (a la derecha), la hoja no puede ganar ancho ni moverse de lado."""
    R = {}
    malos = {}; errs_todos = []
    for W, H in [(320, 568), (360, 740), (390, 844), (440, 956)]:
        estados = {
            'usan_el_10_y_el_12': [deu('a', 'Mía', 310000, 15000, 5, 0), deu('b', 'Carro', 900000, 40000, 15, 9, tipo='loan', apr=20), deu('c', 'Visa', 150000, 8000, 25, 11)],
            'los_doce_en_uso': [deu('a', 'Mía', 310000, 15000, 5, 4)] + [deu(f'o{k}', f'Deu{k}', 100000 + 5000 * k, 3000, 1 + k, k) for k in range(NC)],
            'ninguna_otra': [deu('a', 'Mía', 310000, 15000, 5, 0)],
        }
        ctx, pg, errs = await nueva(W, H, est=est([], [], budget=0), reloj=RELOJ)
        for nm, ds in estados.items():
            await poner(pg, est(ds, pagos_para(ds), budget=400000))
            await abrir_color(pg, 'Mía')
            m = await pg.evaluate(QUIETA_JS)
            # deslizar de lado de verdad (rueda en horizontal) con el puntero sobre el título, fuera de la fila
            t = await pg.evaluate("()=>{const r=document.querySelector('#sheet h3').getBoundingClientRect();return [(r.left+r.right)/2,(r.top+r.bottom)/2]}")
            await pg.mouse.move(t[0], t[1]); await pg.mouse.wheel(300, 0); await esperar(pg, 350)
            m2 = await pg.evaluate(QUIETA_JS)
            # control: sobre la fila, la rueda sí la desliza a ella
            await pg.evaluate("()=>{document.getElementById('sheet').scrollLeft=0}")     # primero la hoja a su lugar: si se movió, la fila no está donde se midió
            f = await pg.evaluate("()=>{const r=document.querySelector('#sheet .dc-cs').getBoundingClientRect();return [(r.left+r.right)/2,(r.top+r.bottom)/2]}")
            await pg.mouse.move(f[0], f[1]); await pg.mouse.wheel(200, 0); await esperar(pg, 350)
            m3 = await pg.evaluate(QUIETA_JS)
            mal = []
            if m['botones'] != NC:
                mal.append('control: no hay 12 colores en la hoja (%s)' % m['botones'])
            if nm != 'ninguna_otra' and not m['sr']:
                mal.append('control: no hay «en {deuda}» para el lector')
            if m['sw'] > m['cw'] + 1 or m['doc'] > m['W']:
                mal.append('la hoja mide %s de ancho y deja ver %s: se puede deslizar de lado' % (m['sw'], m['cw']))
            if m2['sl'] != 0:
                mal.append('con la rueda de lado sobre el título la hoja se movió %s px' % m2['sl'])
            if not (m3['fila_sl'] and m3['fila_sl'] > 0) or m3['sl'] != 0:
                mal.append('control: sobre la fila, la rueda tenía que deslizar la fila y no la hoja (fila %s, hoja %s)' % (m3['fila_sl'], m3['sl']))
            if mal:
                malos[f'{W}-{nm}'] = mal
            await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}")
        errs_todos += errs; await ctx.close()
    R['ok_la_hoja_no_se_desliza_de_lado'] = not malos; R['malos'] = malos
    R['info_combinaciones'] = 4 * 3
    R['errores'] = errs_todos
    return R


# ================================================================ 4d · la tabla bajo el anillo sin gris por cantidad (6bp.4 regla 2)
async def caso_anillo(nueva):
    R = {}
    casos = {
        'ocho_de_0_a_5': [0, 1, 2, 3, 4, 5, 0, 1],        # colores que la app de 6 también acepta: ahí solo falla por el gris de la regla 11
        'ocho_con_nuevos': [6, 7, 8, 9, 10, 11, 2, 3],
        'siete': [3, 9, 0, 6, 11, 1, 5],
        'trece': list(range(12)) + [0],
        'seis': [0, 7, 2, 9, 4, 11],                      # sin «Otras»: seis pedazos, ninguno gris
    }
    for tema in ('light', 'dark'):
        for nm, cols in casos.items():
            n = len(cols)
            # el saldo no va en el orden de la lista: la deuda i tiene el puesto (i*3) mod n por saldo
            ds = [deu(f'x{i}', f'Deuda {i}', 900000 - 60000 * ((i * 3) % n) - i, 3000, 1 + i, c) for i, c in enumerate(cols)]
            ctx, pg, errs = await nueva(390, 844, est=est(ds, [], budget=600000, theme=tema), reloj=RELOJ)
            tk = await tokens_hoja(pg); linea = await pg.evaluate(LINEA_HOJA_JS)   # v8 · spec 6v8.4: el anillo y su tabla van en la hoja oscura (--ring-N de noche y su --line)
            K = f'{tema}_{nm}'
            R[f'ok_control_{K}_entran_como_estan'] = [d.get('color') for d in (await guardado(pg))['debts']] == cols
            R[f'ok_control_{K}_el_gris_no_es_un_color'] = len(tk) == NC and all(rgb(tk[c]) and rgb(tk[c])[3] > .99 and not igual(tk[c], linea) for c in set(cols))
            await a_pestana(pg, 'debts')
            await pg.click('#view [data-action=total]'); await esperar(pg, 900)
            an = await pg.evaluate("""()=>({orden:[...document.querySelectorAll('#sheet .ring-rows .row-btn')].map(r=>{const d=r.querySelector('.ring-dot');return [r.querySelector('.name').firstChild.textContent,getComputedStyle(d).backgroundColor]}),
              otras:(e=>e?getComputedStyle(e).backgroundColor:null)(document.querySelector('#sheet .ring-other .ring-dot')),otras_txt:(e=>e?e.innerText.trim():null)(document.querySelector('#sheet .ring-other')),
              pedazos:[...document.querySelectorAll('#sheet .ring-seg')].map(s=>getComputedStyle(s).stroke),nombres:[...document.querySelectorAll('#sheet .ring-hit')].map(s=>s.getAttribute('aria-label'))})""")
            por_saldo = sorted(ds, key=lambda d: -d['balance'])
            color_de = {d['name']: d['color'] for d in ds}
            filas = an['orden']
            R[f'ok_{K}_una_fila_por_deuda_por_saldo'] = [f[0] for f in filas] == [d['name'] for d in por_saldo]
            grises = [f[0] for f in filas if igual(f[1], linea)]
            R[f'ok_{K}_tabla_sin_ningun_punto_gris'] = len(filas) == n and not grises
            R[f'ok_{K}_cada_fila_con_su_color'] = len(filas) == n and all(igual(f[1], tk[color_de[f[0]]]) for f in filas)
            # y en la pantalla: el pixel del centro de cada punto
            px_mal = []
            for i in range(len(filas)):
                c = await pg.evaluate("""(i)=>{const d=document.querySelectorAll('#sheet .ring-rows .row-btn .ring-dot')[i];d.scrollIntoView({block:'center'});const r=d.getBoundingClientRect();return [(r.left+r.right)/2,(r.top+r.bottom)/2]}""", i)
                await esperar(pg, 60)
                p = px_rgb(await pixel(pg, c[0], c[1]))
                if not igual(p, tk[color_de[filas[i][0]]]) or igual(p, linea):
                    px_mal.append([filas[i][0], p])
            R[f'ok_{K}_pixeles_de_los_puntos'] = len(filas) == n and not px_mal
            if grises or px_mal:
                R[f'mal_{K}'] = {'grises': grises, 'pixeles': px_mal[:4]}
            if n > 6:
                # el anillo: 5 pedazos con el color de las 5 de más saldo y «Otras», gris (junta varias deudas)
                R[f'ok_{K}_anillo_5_de_color_y_otras_gris'] = len(an['pedazos']) == 6 and all(igual(an['pedazos'][i], tk[por_saldo[i]['color']]) for i in range(5)) \
                    and igual(an['pedazos'][5], linea) and an['nombres'][:5] == [d['name'] for d in por_saldo[:5]] and str(n - 5) in (an['nombres'][5] or '')
                R[f'ok_{K}_punto_de_otras_gris'] = bool(an['otras']) and igual(an['otras'], linea) and str(n - 5) in (an['otras_txt'] or '')
            else:
                R[f'ok_{K}_anillo_sin_otras'] = len(an['pedazos']) == n and an['otras'] is None and all(igual(an['pedazos'][i], tk[por_saldo[i]['color']]) for i in range(n))
            R[f'errores_{K}'] = errs; await ctx.close()
    return R


# ================================================================ 5 · archivos y otro teléfono (6bp.1 regla 9 con 6bp.4 regla 5: vale un entero de 0 a 11)
async def caso_archivos(nueva):
    R = {}
    ctx, pg, errs = await nueva(390, 844, est=est([deu('z', 'Previa', 1000, 100, 1, 0)], [], budget=100), reloj=RELOJ)
    malos = {'12': 12, 'menos1': -1, 'decimal': 2.5, 'texto3': '3', 'nulo': None, 'verdadero': True, 'texto_vacio': '', 'grande': 1e9, 'lista': [1], 'trece': 13, 'once_y_medio': 11.5, 'texto11': '11'}
    validos = {'cero': 0, 'tres': 3, 'cinco': 5, 'seis': 6, 'once': 11}
    otros = [0, 1]    # las otras dos deudas del archivo: a la que se le borra el color le toca el 2
    for grupo, caso in (('malo', malos), ('valido', validos)):
        for nm, v in caso.items():
            ds = [deu('a', 'Uno', 100000, 5000, 5), deu('b', 'Dos', 200000, 6000, 6, otros[0]), deu('c', 'Tres', 300000, 7000, 7, otros[1])]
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
            resto = [d.get('color') for d in e['debts'][1:]]
            if grupo == 'malo':
                ok = nombres == ['Uno', 'Dos', 'Tres'] and isinstance(c0, int) and not isinstance(c0, bool) and c0 == regla4(otros) == 2 and resto == otros
            else:
                ok = nombres == ['Uno', 'Dos', 'Tres'] and c0 == v and not isinstance(c0, bool) and resto == otros
            R[f'ok_archivo_{grupo}_{nm}'] = ok
            if not ok:
                R[f'dio_archivo_{nm}'] = {'color': c0, 'nombres': nombres, 'resto': resto}
            await pg.evaluate("()=>{try{closeSheet(true)}catch(e){};setScr=null}")
            # del otro teléfono, directo: okShared lo acepta y applyShared lo aplica (lo que hacen syncNow y syncJoin; como en v751/v750-6)
            await poner(pg, est([deu('a', 'Uno', 100000, 5000, 5, 4), deu('b', 'Dos', 200000, 6000, 6, otros[0]), deu('c', 'Tres', 300000, 7000, 7, otros[1])], [], budget=40000))
            r = await pg.evaluate("""(v)=>{const d=JSON.parse(JSON.stringify(shared()));d.debts[0].color=v;const ok=okShared(d);if(ok){applyShared(d);save(true);render();}
              const g=JSON.parse(localStorage.getItem(KEY));return {ok,c:S.debts.map(x=>x.color),g:g.debts.map(x=>x.color),n:S.debts.map(x=>x.name)}}""", v)
            if grupo == 'malo':
                ok = r['ok'] is True and r['n'] == ['Uno', 'Dos', 'Tres'] and r['c'] == [2] + otros and r['g'] == [2] + otros
            else:
                ok = r['ok'] is True and r['n'] == ['Uno', 'Dos', 'Tres'] and r['c'] == [v] + otros and r['g'] == [v] + otros
            R[f'ok_otro_{grupo}_{nm}'] = ok
            if not ok:
                R[f'dio_otro_{nm}'] = r
    R['info_otro_telefono'] = 'directo (okShared → applyShared); el respaldo real con servidor y dos teléfonos no se corre aquí (6bp.4 punto 9: pendiente antes de encenderlo)'
    R['errores'] = errs; await ctx.close()
    return R


# ================================================================ 6 · contraste de los 12 colores, medido en pantalla (6bp.4 reglas 1 y 6)
def fila_pixeles(png, y):
    from PIL import Image
    im = Image.open(io.BytesIO(png)).convert('RGB')
    return [im.getpixel((x, y)) for x in range(im.width)]


def cerca(p, c, tol=8):
    return all(abs(a - b) <= tol for a, b in zip(p[:3], c[:3]))


async def caso_contraste(nueva):
    R = {}
    for tema in ('light', 'dark'):
        ds = [deu(f'x{i}', f'Deuda {i}', 100000 + i, 5000, 1 + i, i) for i in range(NC)]
        ps = [pago(f'p{i}', f'x{i}', '2026-09-05', 100000 + i, 0) for i in range(NC)]    # 50 % pagado: capital 100000 de 200000
        ctx, pg, errs = await nueva(390, 1400, est=est(ds, ps, budget=120000, theme=tema), reloj=RELOJ)
        await a_pestana(pg, 'debts')
        await desplegar(pg)   # spec 6v8.1 fila 31: 12 deudas vivas: el camino se pliega; se abre con «Ver las otras {n}» para medir los 12 puntos
        tk = await tokens(pg)
        R[f'ok_{tema}_tokens_de_la_tabla_de_6bp4'] = len(tk) == NC and all(rgb(x) and rgb(x)[3] > .99 and igual(x, hex_rgb(HEX[tema][i])) for i, x in enumerate(tk))
        R[f'info_{tema}_tokens'] = tk
        R[f'ok_control_{tema}_los_doce_entran'] = [d.get('color') for d in (await guardado(pg))['debts']] == list(range(NC))
        # v7.114 · spec 6bq.5b 1 (M1): en Deudas ya no hay carrusel ni barrita con hueco (6bp.1 reglas 7 y 8 y 6bp.4 regla 6 hablaban de ella); el color de cada
        # deuda es el punto de su fila en la lista. Se mide lo que pedía la regla, con pixeles de pantalla: el punto es del color de su deuda y llega a 3:1 contra
        # lo que tiene detrás: la fila. El punto va pegado al borde izquierdo de la fila (a su izquierda ya es la página), así que lo de detrás se toma 3 px arriba
        # del punto, dentro de la fila; control: 3 px abajo hay lo mismo. Lo de la izquierda se informa aparte (hoy la fila no tiene fondo y es igual).
        nombres = await pg.evaluate("()=>[...document.querySelectorAll('#view #dList .row-btn .name')].map(e=>e.firstChild.textContent)")
        malos = []; filas = []
        for nom in nombres:
            k = int(nom.split()[-1])
            it = await pg.evaluate("""(n)=>{const c=[...document.querySelectorAll('#view #dList .row-btn')].find(c=>c.querySelector('.name').firstChild.textContent===n);c.scrollIntoView({block:'center'});
              const i=c.querySelector('.ring-dot');if(!i)return null;const r=i.getBoundingClientRect();return {x:r.left,y:r.top,w:r.width,h:r.height}}""", nom)
            if not it or it['w'] < 1 or it['h'] < 1:
                filas.append({'color': k, 'nombre': NOM['es'][k], 'punto': None, 'contraste_en_pantalla': None}); malos.append(filas[-1]); continue
            await esperar(pg, 150)
            cx = it['x'] + it['w'] / 2; cy = it['y'] + it['h'] / 2
            # v8 fila 31: el punto de la próxima deuda (.rc-va) lleva un aro de su color a 3 px (outline-offset 3px); lo de detrás se mide a 2 px, en la
            # rendija entre el punto y el aro, que es la fila. Antes se medía a 3 px y caía en el aro.
            p = await pixel(pg, cx, cy); f = await pixel(pg, cx, it['y'] - 2)
            f_abajo = await pixel(pg, cx, it['y'] + it['h'] + 2); f_izq = await pixel(pg, it['x'] - 2, cy)
            tok = rgb(tk[k])[:3] if rgb(tk[k]) else (-99, -99, -99)
            c_px = contraste(px_rgb(p), px_rgb(f))
            filas.append({'color': k, 'nombre': NOM['es'][k], 'punto': '#%02X%02X%02X' % p, 'detras': '#%02X%02X%02X' % f, 'ancho': it['w'], 'alto': it['h'], 'contraste_en_pantalla': c_px,
                          'fondo_parejo': cerca(f, f_abajo, 2), 'a_la_izquierda': '#%02X%02X%02X' % f_izq, 'contraste_con_la_izquierda': contraste(px_rgb(p), px_rgb(f_izq)), 'de_su_color': cerca(p, tok, 3)})
            # v8 · spec 6v8.1 fila 31 («El camino a casa», parada resaltada): detrás del punto de la próxima deuda el fondo no es parejo (arriba la parada
            # resaltada, abajo otra cosa). En lugar de pedir fondo parejo, el punto tiene que llegar a 3:1 contra lo de arriba Y contra lo de abajo.
            filas[-1]['contraste_abajo'] = contraste(px_rgb(p), px_rgb(f_abajo))
            if not cerca(p, tok, 3) or (c_px or 0) < 3 or (filas[-1]['contraste_abajo'] or 0) < 3 or it['w'] < 8 or it['h'] < 8:
                malos.append(filas[-1])
        R[f'info_{tema}_punto_de_la_lista'] = [[f['color'], f['nombre'], f.get('punto'), f.get('detras'), f['contraste_en_pantalla']] for f in filas]
        cs = [f['contraste_en_pantalla'] or 0 for f in filas]
        R[f'info_{tema}_punto_de_la_lista_de_a'] = [min(cs), max(cs)] if cs else None
        R[f'info_{tema}_punto_de_la_lista_bajo_3a1'] = [[f['color'], f['nombre'], f['contraste_en_pantalla']] for f in filas if (f['contraste_en_pantalla'] or 0) < 3]
        R[f'ok_{tema}_punto_de_la_lista_los_doce_de_su_color'] = sorted(f['color'] for f in filas) == list(range(NC)) and all(f.get('de_su_color') for f in filas)
        R[f'ok_{tema}_punto_de_la_lista_se_ve_y_3a1_arriba_y_abajo'] = len(filas) == NC and all((f.get('contraste_en_pantalla') or 0) >= 3 and (f.get('contraste_abajo') or 0) >= 3 and f.get('ancho', 0) >= 8 and f.get('alto', 0) >= 8 for f in filas)   # v8 fila 31 (antes: fondo parejo)
        R[f'ok_{tema}_punto_de_la_lista_3a1_los_doce'] = len(filas) == NC and all((f['contraste_en_pantalla'] or 0) >= 3 for f in filas)
        if malos:
            R[f'malos_{tema}'] = malos[:6]
        # el punto de la tabla bajo el anillo contra el fondo de la hoja (pixeles)
        await pg.click('#view [data-action=total]'); await esperar(pg, 900)
        pts = []
        nrows = await pg.evaluate("()=>document.querySelectorAll('#sheet .ring-rows .row-btn .ring-dot').length")
        for i in range(nrows):
            c = await pg.evaluate("""(i)=>{const r0=document.querySelectorAll('#sheet .ring-rows .row-btn')[i],d=r0.querySelector('.ring-dot');d.scrollIntoView({block:'center'});const r=d.getBoundingClientRect();
              return {x:(r.left+r.right)/2,y:(r.top+r.bottom)/2,xf:r.left-5,n:r0.querySelector('.name').firstChild.textContent}}""", i)
            await esperar(pg, 60)
            p = await pixel(pg, c['x'], c['y']); f = await pixel(pg, c['xf'], c['y'])
            pts.append([int(c['n'].split()[-1]), contraste(px_rgb(p), px_rgb(f))])
        R[f'info_{tema}_punto_del_anillo'] = sorted(pts)
        R[f'ok_{tema}_punto_del_anillo_3a1_los_doce'] = sorted(k for k, _ in pts) == list(range(NC)) and all((c or 0) >= 3 for _, c in pts)
        await cerrar_hoja(pg)
        # con 0 % pagado (6bp.1 regla 7: la barrita no mostraba color): con la lista (6bq.5b 1) el punto lleva el color de la deuda siempre
        await pg.evaluate("()=>{try{closeSheet(true)}catch(e){}}")
        ds0 = [deu(f'x{i}', f'Deuda {i}', 100000, 5000, 1 + i, i) for i in range(NC)]
        await poner(pg, est(ds0, [], budget=120000, theme=tema))
        cero = await lee_carrusel(pg)
        R[f'ok_{tema}_cero_por_ciento_el_punto_lleva_su_color'] = len(cero) == NC and all(igual(cero.get(f'Deuda {i}'), tk[i]) for i in range(NC))
        R[f'errores_{tema}'] = errs; await ctx.close()
    return R


# ================================================================ 6b · SOLO INFORMA: los dos pedazos de la barra del historial de una deuda (mxPaySum)
async def caso_historial(nueva):
    """Contraste de «Bajó la deuda» (el color de la deuda) contra «Intereses» (--apricot), con cada uno de los 12, día y noche, en pixeles de pantalla.
    No falla por el valor: informa cuáles quedan bajo 3:1. Solo fallan los controles (que se pudo medir)."""
    R = {}
    tabla = {}
    for tema in ('light', 'dark'):
        ds = [deu(f'x{i}', f'Deuda {i}', 100000 + i, 5000, 1 + i, i) for i in range(NC)]
        ps = [pago(f'p{i}', f'x{i}', '2026-09-05', 100000, 40000) for i in range(NC)]    # 60 000 bajaron la deuda y 40 000 fueron intereses: los dos pedazos se ven
        ctx, pg, errs = await nueva(390, 844, est=est(ds, ps, budget=120000, theme=tema), reloj=RELOJ)
        tk = await tokens_hoja(pg)   # v8 · spec 6v8.4: el historial va en la hoja oscura
        medidos = 0
        for k in range(NC):
            assert await abrir_deuda(pg, f'Deuda {k}')
            g = await pg.evaluate("""()=>{const s=document.querySelector('#sheet .mx-split');if(!s)return null;s.scrollIntoView({block:'center'});const I=[...s.querySelectorAll('i')].map(i=>{const r=i.getBoundingClientRect();
              return {x:(r.left+r.right)/2,y:(r.top+r.bottom)/2,w:r.width,bg:getComputedStyle(i).backgroundColor}});const r=s.getBoundingClientRect();
              const k=[...document.querySelectorAll('#sheet .mx-key span')].map(e=>e.textContent.trim());return {I,fondo:{x:r.left+r.width/2,y:r.top-5},k}}""")
            await esperar(pg, 80)
            if g and len(g['I']) == 2 and min(i['w'] for i in g['I']) > 20:
                a = await pixel(pg, g['I'][0]['x'], g['I'][0]['y']); b = await pixel(pg, g['I'][1]['x'], g['I'][1]['y']); f = await pixel(pg, g['fondo']['x'], g['fondo']['y'])
                if igual(px_rgb(a), tk[k]):
                    medidos += 1
                tabla.setdefault(k, {})[tema] = {'entre_los_dos': contraste(px_rgb(a), px_rgb(b)), 'color_vs_hoja': contraste(px_rgb(a), px_rgb(f)), 'intereses_vs_hoja': contraste(px_rgb(b), px_rgb(f)),
                                                 'color': '#%02X%02X%02X' % a, 'intereses': '#%02X%02X%02X' % b, 'hoja': '#%02X%02X%02X' % f, 'rotulos': g['k']}
            await cerrar_hoja(pg)
        R[f'ok_control_{tema}_se_midieron_los_doce_con_su_color'] = medidos == NC
        R[f'errores_{tema}'] = errs; await ctx.close()
    R['info_tabla'] = [{'n': k + 1, 'color': NOM['es'][k], 'dia': (tabla.get(k, {}).get('light') or {}).get('entre_los_dos'), 'noche': (tabla.get(k, {}).get('dark') or {}).get('entre_los_dos'),
                        'dia_color_vs_hoja': (tabla.get(k, {}).get('light') or {}).get('color_vs_hoja'), 'noche_color_vs_hoja': (tabla.get(k, {}).get('dark') or {}).get('color_vs_hoja')} for k in range(NC)]
    R['info_intereses_vs_hoja'] = {t: (tabla.get(0, {}).get(t) or {}).get('intereses_vs_hoja') for t in ('light', 'dark')}
    R['info_colores_medidos'] = {t: {'intereses': (tabla.get(0, {}).get(t) or {}).get('intereses'), 'hoja': (tabla.get(0, {}).get(t) or {}).get('hoja')} for t in ('light', 'dark')}
    R['info_bajo_3_a_1'] = {'dia': [NOM['es'][k] for k in range(NC) if ((tabla.get(k, {}).get('light') or {}).get('entre_los_dos') or 0) < 3],
                            'noche': [NOM['es'][k] for k in range(NC) if ((tabla.get(k, {}).get('dark') or {}).get('entre_los_dos') or 0) < 3]}
    R['info_nota'] = 'no falla por el contraste: el número de cada pedazo también va escrito al lado de su rótulo'
    return R


# ================================================================ 7 · pantallas, HTML y diccionario
# Lo que está dentro de la fila que se desliza (.dc-cs) puede pasar del borde: la fila lo corta. La fila misma no puede.
MEDIDA_JS = """()=>{const W=innerWidth,out=[];const s=document.getElementById('sheet');const d=document.documentElement;
  for(const e of s.querySelectorAll('*')){const r=e.getBoundingClientRect();if(!r.width||!r.height)continue;const q=getComputedStyle(e);if(q.visibility==='hidden'||q.display==='none')continue;
    if(e.closest('.sr,[aria-hidden=true]')&&e.classList.contains('sr'))continue;
    const f=e.closest('.dc-cs');if(f&&f!==e&&getComputedStyle(f).overflowX!=='visible'&&f.getBoundingClientRect().right<=W+0.5&&f.getBoundingClientRect().left>=-0.5)continue;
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
                      nombres:[...s.querySelectorAll('.dc-cs .bg-c')].length,uso:[...s.querySelectorAll('.dc-cs .bg-cu')].map(e=>e.textContent),sr:[...s.querySelectorAll('.dc-cs .sr')].map(e=>e.textContent)}}""")
                    esp_t = TIT[L].replace('{debt}', nombre)
                    # «en {deuda}», en el orden de los colores; el nombre con HTML sale como texto (entero para el lector; a la vista puede ir recortado con «…»)
                    esp_u = [EN_GRUPO[L].replace('{g}', largo), EN_GRUPO[L].replace('{g}', 'Visa')] if nombre == feo else [EN_GRUPO[L].replace('{g}', feo + ', Visa')]
                    limpio = lambda x: [' '.join(v.split()) for v in x]
                    if h['t'] != esp_t or h['img'] or h['x'] or h['nombres'] != NC or limpio(h['sr']) != limpio(esp_u) or len(h['uso']) != len(esp_u) \
                            or not all(uso_bien(' '.join(a.split()), ' '.join(e.split())) for a, e in zip(h['uso'], esp_u)):
                        d.append({'texto_o_html': h, 'esperaba': esp_t, 'esperaba_uso': esp_u})
                    await toca_afuera(pg, position={'x': 5, 'y': 4}); await esperar(pg, 600)
                    await cerrar_hoja(pg)
                if d:
                    malos[f'{W}-{L}-{tema}'] = d
                errs_todos += errs; await ctx.close()
    R['ok_sin_desbordes_ni_html'] = not malos
    if malos:
        R['malos'] = dict(list(malos.items())[:4])
    R['info_combinaciones'] = 4 * 2 * 2
    # diccionario: paridad 1:1 y los textos de 6bp.2 y de la tabla de 6bp.4
    ctx, pg, errs = await nueva(390, 844, est=est([], [], budget=0), reloj=RELOJ)
    dic = json.loads(await pg.evaluate("()=>JSON.stringify({es:I18N.es,en:I18N.en})"))
    R['ok_paridad_de_claves'] = set(dic['es']) == set(dic['en'])
    esp = {'es': {'dcol_row': 'Color', 'dcol_t': 'Color de {debt}', 'dcol_t_onb': 'Color de tu total'},   # dcol_t_onb: 6v8.95 punto 2
           'en': {'dcol_row': 'Color', 'dcol_t': '{debt} color', 'dcol_t_onb': 'Color for your total'}}
    for L in ('es', 'en'):
        for i, n in enumerate(NOM[L]):
            esp[L][f'dcol_{i}'] = n
    R['ok_textos_de_6bp2_y_6bp4'] = all(dic[L].get(k) == v for L in esp for k, v in esp[L].items())
    R['ok_ni_un_nombre_de_mas'] = all(sorted(k for k in dic[L] if re.fullmatch(r'dcol_\d+', k)) == sorted(f'dcol_{i}' for i in range(NC)) for L in ('es', 'en'))
    R['errores_dic'] = errs; await ctx.close()
    R['errores'] = errs_todos
    return R


CASOS = [('estable', caso_estable), ('regla4', caso_regla4), ('regla5', caso_regla5), ('migra', caso_migra), ('elegir', caso_elegir), ('nombres', caso_nombres), ('fila', caso_fila),
         ('en_deuda', caso_en_deuda), ('hoja_quieta', caso_hoja_quieta), ('anillo', caso_anillo), ('archivos', caso_archivos), ('contraste', caso_contraste), ('historial', caso_historial),
         ('pantallas', caso_pantallas)]

if __name__ == '__main__':
    asyncio.run(correr_casos(CASOS, 'color v7.114 (I2, 12 colores)'))
