# Revisión de la cuenta v7.80 · encima de la copia de parche_80q.py: las lecturas de 2B y 3B (Wilmer, 29 oct 03:38:12Z; spec @ 52f06863).
#   2B (D5): con r_i < 0, o con a_i = 0 y gastos, la barrita llena va rayada en el color del grupo. El color se lee del degradado.
#   3B (B7): la fila #bgMore se llama «Otros», «Lo que te pasaste» u «Otros y lo que te pasaste» según O y máx(0, Sg − M) = G − O.
# No cambia el modelo de la cuenta. Cada cambio reemplaza un texto que aparece las veces dichas; si no, para.
# Uso: python parche_2b3b.py <carpeta pruebas/ ya parchada con parche_80q.py>
import os, sys

P = sys.argv[1]
CAMBIOS = []


def cambio(archivo, viejo, nuevo, veces=1, por=''):
    CAMBIOS.append((archivo, viejo, nuevo, veces, por))


V = 'v780/_v780.py'
# 2B · el color y si va rayada salen del relleno .bg-b > i (background-image con el degradado)
cambio(V, "return {ratio:i&&rb.width>0?Math.min(1,ri.width/rb.width):null,color:i?getComputedStyle(i).backgroundColor:null,h:rb.height,r:R(b),via:'contrato'}});",
       "const qi=i?getComputedStyle(i):null,img=qi?qi.backgroundImage:'none',mm=img&&img!=='none'?img.match(/rgba?\\([^)]*\\)/):null;"
       "return {ratio:i&&rb.width>0?Math.min(1,ri.width/rb.width):null,color:qi?(mm?mm[0]:qi.backgroundColor):null,rayada:!!(img&&img!=='none'&&/gradient/.test(img)),h:rb.height,r:R(b),via:'contrato'}});",
       por='2B')
cambio(V, """                        if r < 0 or (a == 0 and s > 0):
                            dif.verifica('barras', b['ratio'] is not None and b['ratio'] >= 0.987, lambda b=b: f"{e}{i}: te pasaste y la barrita no está llena ({b['ratio']})")""",
       """                        if r < 0 or (a == 0 and s > 0):
                            dif.verifica('barras', b['ratio'] is not None and b['ratio'] >= 0.987, lambda b=b: f"{e}{i}: te pasaste y la barrita no está llena ({b['ratio']})")
                        dif.verifica('barras', b.get('rayada') == (r < 0 or (a == 0 and s > 0)), lambda b=b, r=r, a=a, s=s: f"{e}{i}: rayada {b.get('rayada')} con r={r} a={a} s={s} (2B)")""",
       por='2B')
# 3B · el nombre de la fila #bgMore según lo que trae
cambio(V, """                dif.verifica('tumes', hay(T('bg_more_row'), bm['texto']), lambda: f"{e}#bgMore no dice «{T('bg_more_row')}»: {bm['texto']!r}")""",
       """                exceso = m['G'] - m['O']
                clave = 'bg_more_row' if (m['O'] > 0 and exceso > 0) else ('bg_other' if m['O'] > 0 else 'bg_over_row')
                nombre_fila = re.split(MENOS + r'?[₡$]', norm(bm['texto']))[0].strip()
                dif.verifica('tumes', T(clave) is not None and nombre_fila == T(clave),
                             lambda clave=clave, nombre_fila=nombre_fila: f"{e}#bgMore se llama {nombre_fila!r} y no «{T(clave)}» (3B: O {m['O']}, exceso {m['G'] - m['O']})")""",
       por='3B')

malos = 0
for archivo, viejo, nuevo, veces, por in CAMBIOS:
    p = os.path.join(P, archivo)
    s = open(p, encoding='utf-8').read()
    n = s.count(viejo)
    if n != veces:
        print(f'PARA: {archivo} ({por}): aparece {n} veces, no {veces}: {viejo[:80]!r}')
        malos += 1
        continue
    open(p, 'w', encoding='utf-8').write(s.replace(viejo, nuevo))
    print(f'ok {archivo} ({por}) ×{veces}')
sys.exit(1 if malos else 0)
