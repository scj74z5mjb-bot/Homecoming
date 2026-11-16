# Revisión de la cuenta v7.80 · copia de la prueba independiente (origin/proto/v780-pruebas @ 80ae809e) con las lecturas de 80-Q1, 80-Q6,
# 80-Q8, 80-Q9, 80-Q10 y el contrato de las barritas (6u.6, 29 oct) puestas a mano. No cambia el modelo de la cuenta (B0 a B9): solo cómo se lee
# la pantalla. Si después de esto algo falla, no es por una lectura vieja del spec.
# Cada cambio reemplaza un texto que aparece las veces dichas; si no, para.
# Uso: python parche_80q.py <carpeta pruebas/ original> <carpeta pruebas/ nueva>
import os, shutil, sys

ORIG, NUEVA = sys.argv[1], sys.argv[2]
if os.path.exists(NUEVA):
    shutil.rmtree(NUEVA)
shutil.copytree(ORIG, NUEVA, ignore=shutil.ignore_patterns('__pycache__'))

CAMBIOS = []


def cambio(archivo, viejo, nuevo, veces=1, por=''):
    CAMBIOS.append((archivo, viejo, nuevo, veces, por))


V = 'v780/_v780.py'
# 80-Q1 · el total de «Tu mes»: el rótulo mira free; el monto es free − G, con «−» si free ≥ 0; con free < 0, «No alcanza por {G − free}»
cambio(V, """        dif.verifica('tumes', tot is not None and tot['monto'] == din(abs(q), cur), lambda: f"{e}total de Tu mes {tot and tot['monto']!r} ≠ {din(abs(q), cur)}")""",
       """        esp_tot = din(-q, cur) if m['free'] < 0 else sg(q, cur)
        dif.verifica('tumes', tot is not None and tot['monto'] == esp_tot, lambda: f"{e}total de Tu mes {tot and tot['monto']!r} ≠ {esp_tot} (80-Q1)")
        if m['free'] >= 0:
            dif.verifica('tumes', tot and tot['nombre'] == T('mn_left_eb'), lambda: f"{e}rótulo del total {tot and tot['nombre']!r} con free {m['free']} (80-Q1)")""", por='80-Q1')
# 80-Q6 · B0: la tarjeta trae su título y la puerta
cambio(V, """            dif.verifica('tarjeta', norm(card['texto']).replace('›', '').strip().casefold() == T('bg_start').casefold(), lambda: f"{e}B0 dice {card['texto']!r}")""",
       """            dif.verifica('tarjeta', norm(card['texto']).replace('›', '').strip().casefold() == (T('bg_title') + ' ' + T('bg_start')).casefold(), lambda: f"{e}B0 dice {card['texto']!r} (80-Q6)")""", por='80-Q6')
# 80-Q8 · la cajita que se pasó dice «−{x}» y «te pasaste», sin «de {a_i}»
cambio(V, """                    dif.verifica('cajitas', din(a, cur) in tk, lambda c=c, a=a: f"{e}{c['g']}: falta «de {din(a, cur)}» en {c['texto']!r}")""",
       """                    if r < 0:
                        dif.verifica('cajitas', din(a, cur) not in tk, lambda c=c, a=a: f"{e}{c['g']}: dice «de {din(a, cur)}» con r < 0 (80-Q8) en {c['texto']!r}")
                    else:
                        dif.verifica('cajitas', din(a, cur) in tk, lambda c=c, a=a: f"{e}{c['g']}: falta «de {din(a, cur)}» en {c['texto']!r}")""", por='80-Q8')
# contrato de las barritas (6u.6, 29 oct): cada cajita lleva .bg-b y su relleno es .bg-b > i; la barra grande es #bgCard .bg-big
cambio(V, "// fuera: elementos de la caja",
       "const barrasC=(root,sel)=>$$(sel,root).filter(vis).map(b=>{const i=b.querySelector(':scope > i'),rb=b.getBoundingClientRect(),ri=i?i.getBoundingClientRect():null;"
       "return {ratio:i&&rb.width>0?Math.min(1,ri.width/rb.width):null,color:i?getComputedStyle(i).backgroundColor:null,h:rb.height,r:R(b),via:'contrato'}});\n"
       "// fuera: elementos de la caja", por='contrato barritas')
cambio(V, "const cajas=cs.map(c=>{const bs=barras(c),", "const cajas=cs.map(c=>{const bs=barrasC(c,'.bg-b'),", por='contrato barritas')
cambio(V, "const bg=barras(bc).filter(b=>!cajas.some(c=>c.barras.some(x=>x.r.join()===b.r.join())));", "const bg=barrasC(bc,'.bg-big');", por='contrato barritas')

U = 'v780/_ui780.py'
# 80-Q9 · se lee también el placeholder de cada campo (el nombre de fábrica)
cambio(U, "valor:i.value,r:R(i),amt:i.hasAttribute('data-amt')", "valor:i.value,ph:i.placeholder||'',r:R(i),amt:i.hasAttribute('data-amt')", por='80-Q9')

C6 = 'v780/c06-dos-numeros.py'
cambio(C6, "== tx(D, 'es', 'bg_start').casefold()", "== (tx(D, 'es', 'bg_title') + ' ' + tx(D, 'es', 'bg_start')).casefold()", por='80-Q6')
# 80-Q9 · los campos sin data-amt son los nombres: los montos son los que tienen data-amt
cambio(C6, "[c['valor'].replace(',', '') for c in h['campos']]", "[c['valor'].replace(',', '') for c in h['campos'] if c['amt']]", veces=2, por='80-Q9')
cambio(C6, "all(c['valor'] in ('', '0') for c in h['campos']) and len(h['campos']) == 5",
       "all(c['valor'] in ('', '0') for c in h['campos'] if c['amt']) and len([c for c in h['campos'] if c['amt']]) == 5", por='80-Q9')
cambio(C6, "await escribir(pg, 0, '123456')", "await escribir(pg, [c['amt'] for c in h['campos']].index(True), '123456')", por='80-Q9')

C7 = 'v780/c07-llegan.py'
cambio(C7, "all(n in hs['texto'] or n in ' '.join(b['texto'] for b in hs['botones']) for n in HTML)",
       "all(n in hs['texto'] or n in ' '.join(b['texto'] for b in hs['botones']) or n in ' '.join(c['valor'] for c in hs['campos']) for n in HTML)", por='80-Q9')

C11 = 'v780/c11-hojas.py'
cambio(C11, "for c in h.get('campos', [])]", "for c in h.get('campos', []) if c['amt']]", veces=2, por='80-Q9')
cambio(C11, "nombres_ = [b['texto'] for b in h.get('botones', [])]",
       "nombres_ = [b['texto'] for b in h.get('botones', [])] + [c['valor'] or c['ph'] for c in h.get('campos', []) if not c['amt']]", por='80-Q9')
cambio(C11, "await escribir(pg, 0, '100000')", "await escribir(pg, [c['amt'] for c in h['campos']].index(True), '100000')", por='80-Q9')
cambio(C11, """    for i in range(5):
        await escribir(pg, i, '0')""", """    for i in [k for k, c in enumerate((await hoja(pg))['campos']) if c['amt']]:
        await escribir(pg, i, '0')""", por='80-Q9')
# 80-Q10 y el contrato (29 oct): en «Color de {grupo}» los botones son [data-action="bg-c"] y el círculo es .bg-ci (el borde puede ser outline)
cambio(C11, "sh.querySelectorAll('button,[role=button],[data-action]')", "sh.querySelectorAll('[data-action=\"bg-c\"] .bg-ci')", veces=3, por='80-Q10')
cambio(C11, "borde:o.q.borderTopWidth,borde_color:o.q.borderTopColor",
       "borde:(o.q.outlineStyle!=='none'&&parseFloat(o.q.outlineWidth)>0?o.q.outlineWidth:o.q.borderTopWidth),borde_color:(o.q.outlineStyle!=='none'&&parseFloat(o.q.outlineWidth)>0?o.q.outlineColor:o.q.borderTopColor)", por='80-Q10')
cambio(C11, "borde:o.q.borderTopWidth,x:o.r.left",
       "borde:(o.q.outlineStyle!=='none'&&parseFloat(o.q.outlineWidth)>0?o.q.outlineWidth:o.q.borderTopWidth),x:o.r.left", por='80-Q10')

malos = 0
for archivo, viejo, nuevo, veces, por in CAMBIOS:
    p = os.path.join(NUEVA, archivo)
    s = open(p, encoding='utf-8').read()
    n = s.count(viejo)
    if n != veces:
        print(f'PARA: {archivo} ({por}): aparece {n} veces, no {veces}: {viejo[:80]!r}')
        malos += 1
        continue
    open(p, 'w', encoding='utf-8').write(s.replace(viejo, nuevo))
    print(f'ok {archivo} ({por}) ×{veces}')
sys.exit(1 if malos else 0)
