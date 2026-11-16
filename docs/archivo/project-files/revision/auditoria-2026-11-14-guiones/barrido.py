# Barrido de la regla 7 de PENDIENTES.md en más ramas y en todas las carpetas (no solo docs/).
# Marca: «INCOMPLETO», «PARADO/PARADA» o «parado por el límite» en las 5 primeras líneas de un .md (la misma regla de pendientes-check.sh).
# Uso, desde el repo con las ramas bajadas: python3 barrido.py PENDIENTES.md rama1 rama2 ...
import subprocess, re, sys
P = open(sys.argv[1], encoding='utf-8').read(); ramas = sys.argv[2:]
cab = re.compile(r'INCOMPLETO|PARAD[OA]\b|parad[oa] por (el )?l[íi]mite|se par[óo] por (el )?l[íi]mite')
g = lambda *a: subprocess.run(['git', *a], capture_output=True, text=True).stdout
por_rama = {}; unicos = {}; marcados = {}
for b in ramas:
    filas = [l.split('\t') for l in g('ls-tree', '-r', 'origin/' + b).splitlines()]
    md = [(meta.split()[2], p) for meta, p in filas if p.endswith('.md')]
    md = [(blob, p) for blob, p in md if not p.startswith(('docs/respaldo-auto/', 'docs/BITACORA')) and p != 'docs/PENDIENTES.md']
    por_rama[b] = len(md)
    for blob, p in md:
        if (p, blob) in unicos: continue
        unicos[(p, blob)] = b
        if cab.search('\n'.join(g('cat-file', '-p', blob).split('\n')[:5])): marcados.setdefault(p, b)
print('archivos .md por rama:', por_rama, '· suma', sum(por_rama.values()))
print('distintos (ruta + contenido):', len(unicos), '· rutas distintas:', len({p for p, _ in unicos}))
for p, b in sorted(marcados.items()): print('  ', 'ok      ' if p in P else 'SIN FILA', b, p)
print('marcados:', len(marcados), '· sin fila:', sum(1 for p in marcados if p not in P))
