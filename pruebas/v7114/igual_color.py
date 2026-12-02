"""igual_color · forma b (K233; la directora, 1 dic 07:37Z): spec 6bp.3 punto 8 y 6bp.1 regla 10, «Ninguna cifra cambia» por el color de cada deuda.

La referencia es la MISMA app (la punta) con el color apagado, no la v7.113 (2cad764c) con parches. Por qué (fila K233 de PENDIENTES, rama claude/tablero):
la forma de antes fallaba en 149 de 149 estados por todo lo que la v8 cambió después del color (textos, capas, votos), y no por el color. La comparación
de cifras contra 2cad764c, con cada diferencia atribuida a su sección del spec, la hace aparte v8/igual_color_cifras.py.

El color apagado (solo en la copia de referencia, por texto exacto; si un parche no calza, la prueba falla):
  · fixCols(o) no pone color; devuelve si lo habría puesto, así las dos páginas guardan en el mismo momento (load y save);
  · dcRow(d) devuelve '' (la fila «Color ›» de la hoja de la deuda, spec 6bp.1 regla 6);
  · ringColor(d) devuelve 'var(--line)' (solo dibujo: no cambia ningún texto que se lee aquí).
Lo único que puede ser distinto, y se comprueba exacto (de v7114/permitido7114.py, C):
  · el campo `color` de cada deuda en lo guardado y en cualquier JSON: entero de 0 a 11 en la app (si hay deudas), ausente en la referencia;
  · en la hoja de cada deuda (shHist), la fila «Color» con el nombre del color y «›», una sola vez, y en ninguna otra hoja ni pantalla.
Todo lo demás se compara letra por letra con las piezas de v7113/igual7112.py (los mismos estados fijos y al azar, plan(), simulate(), monthParts(),
monthPayments(), freeCash(); Hoy, Deudas, Tu plata, Progreso y Ajustes enteros; 22 hojas; CSV; .ics; lo guardado al cargar, al abrir hojas y después de
tocar «Ya pagué» y «Me cayó plata extra»). En la hoja de la plata extra la prueba contesta «De otro lado» (spec 6v8.78 punto 2: sin contestar no guarda;
Revisión 2, revision/2026-12-01-k233/INFORME.md, H1); IGUAL_XOTRO=0 no contesta.
Controles: colores de 0 a 11 vistos, alguno de 6 a 11 (spec 6bp.4, I2), ninguno raro, la fila «Color» vista y en ningún otro lado, la referencia sin color,
pagos extra guardados después de tocar (si IGUAL_XOTRO=0, cero). MUTANTE=1 (la referencia sin apagar: con color) tiene que fallar;
MUTANTE=2 (la app con una cifra cambiada por el color: freeCash +1 si alguna deuda tiene color 0) tiene que fallar.
Uso (desde pruebas/):  export CHROME=...;  IGUAL_N=60 python v7114/igual_color.py   (APP=carpeta-o-index.html para otra app; SOLO=prefijo; FALLAS=archivo)
Solo Chromium; no comprobado en iPhone ni en WebKit. La forma de antes está en git (f366e3c4:pruebas/v7114/igual_color.py).
"""
import asyncio, json, os, random, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'v7113'))
import igual7112 as I  # noqa: E402  (su main está protegido; solo se usan sus piezas)
import permitido7114 as P  # noqa: E402  (C: el campo color y la fila «Color», con su sección del spec; canon; JS_QUITAR y JS_CTX6)
from playwright.async_api import async_playwright  # noqa: E402

N = int(os.environ.get('IGUAL_N', '60'))
MUT = os.environ.get('MUTANTE', '')
XOTRO = os.environ.get('IGUAL_XOTRO', '1') != '0'
REABRIR = int(os.environ.get('IGUAL_REABRIR', '15'))
APAGAR = [   # el color apagado en la referencia (texto exacto de la app)
    ("function fixCols(o){const L=o&&Array.isArray(o.debts)?o.debts:[];let ch=false;L.forEach(d=>{if(d&&typeof d==='object'&&!okCol(d.color)){d.color=colPick(L);ch=true;}});return ch;}",
     "function fixCols(o){const L=o&&Array.isArray(o.debts)?o.debts:[];return L.some(d=>d&&typeof d==='object'&&!okCol(d.color));}"),
    ("function dcRow(d){return okCol(d.color)?", "function dcRow(d){return false?"),
    ("function ringColor(d){return d&&okCol(d.color)?", "function ringColor(d){return false?"),
]
OTRO_JS = "const _o=document.querySelector('#xFromSeg [data-v=otro]');if(_o)_o.click();"
# spec 6v8.78 punto 2 (Revisión 2, H1): contestar «De otro lado» antes de leer la vista previa y antes de «Anotar el pago»
LEER_VIEJO = "f.value=(b+(tot-b)*xAmt[0]+xAmt[1]).toFixed(2);f.dispatchEvent(new Event('input',{bubbles:true}));}"
assert I.LEER.count(LEER_VIEJO) == 1, 'igual7112.LEER cambió: el parche de «De otro lado» no calza'
if XOTRO:
    I.LEER = I.LEER.replace(LEER_VIEJO, LEER_VIEJO + OTRO_JS)
_acciones = I.acciones


async def acciones(pg, ch):
    if XOTRO:   # el mismo camino de igual7112.acciones; el toque de «De otro lado» va después de escribir el monto (pg.fill)
        fill0 = pg.fill
        async def fill(sel, v, **k):
            r = await fill0(sel, v, **k)
            if sel == '#xAmt':
                await pg.wait_for_timeout(120); await pg.evaluate("()=>{" + OTRO_JS + "}")
            return r
        pg.fill = fill
        try:
            return await _acciones(pg, ch)
        finally:
            pg.fill = fill0
    return await _acciones(pg, ch)


def apagar(h):
    for a, b in APAGAR:
        assert h.count(a) == 1, 'el parche del color apagado no calza: ' + a[:60]
        h = h.replace(a, b)
    return h


def solo_color(a, cuenta):
    """La lectura de la APP sin lo que el color permite (permitido7114, C: sin_color y la fila «Color»); lo guardado, con canon (forma de escribir)."""
    for k, v in list(a.items()):
        if isinstance(v, str):
            v = P.sin_color(P.canon(v) if k in P.GUARDADO else v, cuenta); a[k] = v
    for g in ('tabs', 'hojas', 'wiz', 'gastos'):
        for k, v in list((a.get(g) or {}).items()):
            if isinstance(v, str):
                v = P.sin_color(v, cuenta)
                if g == 'hojas' and P.FILA.search(v):
                    if not k.startswith('shHist_') or len(P.FILA.findall(v)) != 1: cuenta['fila_en_otro_lado'].append(k)
                    else: cuenta['filas_color'] += 1
                    v = P.FILA.sub('', v)
                elif P.FILA.search(v):
                    cuenta['fila_en_otro_lado'].append(g + '_' + k); v = P.FILA.sub('', v)
                a[g][k] = v
    return a


def solo_color_acc(A, cuenta):
    out = []
    for x in A:
        if isinstance(x, str): out.append(P.sin_color(P.canon(x), cuenta))
        elif isinstance(x, dict): out.append({k: (P.sin_color(v, cuenta) if isinstance(v, str) else v) for k, v in x.items()})
        else: out.append(x)
    return out


def ref_acc(A):
    return [P.canon(x) if isinstance(x, str) else x for x in A]


def muchas():
    """I2 (spec 6bp.4): estados con 7, 8, 13 y 25 deudas, para pasar por los colores 6 a 11 (los de igual7112 tienen 4 deudas o menos)."""
    out = []
    for n, lang in ((7, 'es'), (8, 'es'), (8, 'en'), (13, 'es'), (25, 'en')):
        tipo = lambda i: 'cuotas' if i % 3 == 2 and i % 5 else ('loan' if i % 3 == 1 else 'card')
        ds = [I.deuda(f'm{i}', f'Deuda {i + 1}', tipo(i), 150000 + 37000.5 * ((i * 7) % n), 9000 + 500 * (i % 4), 1 + (i * 3) % 28, (18, 30, 42)[i % 3],
                      **({'n': 6 + i} if tipo(i) == 'cuotas' else {})) for i in range(n)]
        ps = [I.pago(f'k{i}', f'm{i}', '2026-10-%02d' % (2 + i % 20), 9000 + 500 * (i % 4), interest=(0 if tipo(i) == 'cuotas' else 1200.25)) for i in range(0, n, 2)]
        out.append((f'muchas_{n}_{lang}', I.base(ds, ps, sum(d['min'] for d in ds) + 25000, lang=lang), '2026-10-28', True, False))
    return out


def extras(A):
    """Pagos extra guardados en lo leído después de tocar (el segundo LS de igual7112.acciones)."""
    n = 0
    for x in A:
        if isinstance(x, str) and x.startswith('[['):
            try:
                for k, v in json.loads(x):
                    o = json.loads(v) if v and v[:1] == '{' else None
                    if isinstance(o, dict) and isinstance(o.get('payments'), list): n = max(n, sum(1 for p in o['payments'] if isinstance(p, dict) and p.get('extra')))
            except Exception:
                pass
    return n


async def main():
    nuevo_txt = open(I.HTML, encoding='utf-8').read()
    ref_txt = apagar(nuevo_txt)
    if MUT == '1':   # la referencia sin apagar el color
        ref_txt = nuevo_txt
    if MUT == '2':   # una cifra que cambia por el color: freeCash() +1 si alguna deuda tiene color 0
        k = 'function freeCash('
        assert nuevo_txt.count(k) == 1, 'el mutante 2 no aplicó'
        nuevo_txt = nuevo_txt.replace(k, 'function freeCash(...a){return freeCash0(...a)+(S.debts.some(d=>d.color===0)?1:0);}\nfunction freeCash0(', 1)
    rng = random.Random(I.SEMILLA)
    F = I.fijos() + muchas(); nf = len(F)
    casos = list(F)
    for i in range(N):
        dia = I.DIAS[i % len(I.DIAS)]; con = (i % 4) != 3
        casos.append((f'azar{i}', I.azar(rng, dia, con), dia, con, False))
    F0 = F[0][1]
    if os.environ.get('SOLO'):
        casos = [c for c in casos if c[0].startswith(tuple(os.environ['SOLO'].split(',')))]; nf = len([c for c in casos if not c[0].startswith('azar')])
    cuenta = P.cuenta_nueva()
    R = {'resumen': 'igual_color (forma b)', 'html': I.HTML, 'mutante': MUT or None, 'xotro': XOTRO, 'casos': 0, 'acciones': 0, 'hojas_leidas': 0,
         'extras_guardados': 0, 'fallan': [], 'ref_con_color': 0}
    pantalla = None
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=I.CHROME)
        pgs = [await I.abrir(br, nuevo_txt.encode('utf-8'), False, 'app', F0), await I.abrir(br, ref_txt.encode('utf-8'), False, 'color apagado', F0)]
        for k, (nom, st, dia, con, enorme) in enumerate(casos):
            if k and k % REABRIR == 0:   # páginas nuevas cada REABRIR casos: la misma página con decenas de estados se cayó dos veces («Page crashed», 2 dic)
                for pg in pgs: await pg.context.close()
                pgs = [await I.abrir(br, nuevo_txt.encode('utf-8'), False, 'app', F0), await I.abrir(br, ref_txt.encode('utf-8'), False, 'color apagado', F0)]
            print(k, nom, file=sys.stderr, flush=True)
            R['casos'] += 1
            wiAmt = [300000, 150000.5 if con else 150000, 1000][k % 3]
            xAmt = [(k * 37 % 100) / 100, ([0, .5, .3, .7, .01] if con else [0, 1, 2, 7, 13])[k % 5]]
            a = await I.cargar_leer(pgs[0], st, dia, wiAmt, xAmt, F0, nom)
            b = await I.cargar_leer(pgs[1], st, dia, wiAmt, xAmt, F0, nom)
            R['hojas_leidas'] += len(a['hojas'])
            if '\\"color\\"' in b['ls0'] or '"color"' in b['ls0']: R['ref_con_color'] += 1
            solo_color(a, cuenta)
            for kk in P.GUARDADO:
                if isinstance(b.get(kk), str): b[kk] = P.canon(b[kk])
            dif, pant = I.comparar(a, b)
            if k < nf or k % I.ACC == 0:
                R['acciones'] += 1
                A = []
                ch = [k % 2, (k * 53 % 100) / 100, ([0, .5, .3, .7, .01] if con else [0, 1, 3])[k % (5 if con else 3)]]
                for pg in pgs:
                    await pg.evaluate(I.SEMBRAR)
                    A.append(await acciones(pg, ch))
                R['extras_guardados'] += extras(A[0])
                A[0] = solo_color_acc(A[0], cuenta); A[1] = ref_acc(A[1])
                if A[0] != A[1]:
                    dif['despues_de_tocar'] = I.primera_dif(A[0], A[1])
            if dif:
                R['fallan'].append({'caso': nom, 'dia': dia, 'que': dif})
                if pantalla is None and pant: pantalla = {'caso': nom, **pant}
        await br.close()
    import shutil
    for d in I.TMP:
        shutil.rmtree(d, True)
    R['colores_enteros_0_a_11_vistos'] = cuenta['color_bien']; R['colores_de_6_a_11_vistos'] = cuenta['color_6_a_11']; R['colores_raros'] = cuenta['color_raro']
    R['filas_color_vistas'] = cuenta['filas_color']; R['fila_en_otro_lado'] = cuenta['fila_en_otro_lado'][:5]
    R['errores_consola'] = I.ERRS[:10]
    R['ok_controles'] = (cuenta['color_bien'] > 0 and cuenta['color_6_a_11'] > 0 and cuenta['color_raro'] == 0 and cuenta['filas_color'] > 0
                         and not cuenta['fila_en_otro_lado'] and R['ref_con_color'] == 0 and ((R['extras_guardados'] > 0) == XOTRO))
    if os.environ.get('FALLAS'):
        json.dump({'fallan': R['fallan'], 'errores': I.ERRS}, open(os.environ['FALLAS'], 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
    R['fallan_n'] = len(R['fallan']); R['fallan'] = R['fallan'][:8]; R['pantalla_del_primero'] = pantalla
    R['pasa'] = not R['fallan_n'] and not I.ERRS and R['ok_controles']
    print(json.dumps(R, ensure_ascii=False, indent=1))
    print(f"igual_color (forma b): {R['casos'] - R['fallan_n']} de {R['casos']} estados iguales; controles {'bien' if R['ok_controles'] else 'MAL'}; errores {len(I.ERRS)}")
    assert R['pasa'], 'igual_color falla: %d estados distintos (el primero: %s); controles %s; errores %d' % (
        R['fallan_n'], R['fallan'][0]['caso'] if R['fallan'] else '-', R['ok_controles'], len(I.ERRS))


if __name__ == '__main__':
    asyncio.run(main())
