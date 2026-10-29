#!/usr/bin/env bash
# Revisa docs/PENDIENTES.md. Imprime OK o la lista de fallas y sale con 1.
# Uso: bash tools/pendientes-check.sh [archivo]
set -u
f="${1:-$(dirname "$0")/../docs/PENDIENTES.md}"
[ -f "$f" ] || { echo "FALLA: no existe $f"; exit 1; }

awk -F'|' '
function trim(s) { gsub(/^[ \t]+|[ \t]+$/, "", s); return s }
function falla(m) { print "FALLA línea " NR ": " m; n++ }
# Un commit: una palabra de 7 a 40 letras hexadecimales con al menos una letra.
function tiene_commit(s,   w, i, k) {
  k = split(s, w, /[^0-9A-Za-z]+/)
  for (i = 1; i <= k; i++)
    if (w[i] ~ /^[0-9a-f]+$/ && length(w[i]) >= 7 && length(w[i]) <= 40 && w[i] ~ /[a-f]/) return 1
  return 0
}
# Solo las filas de las tablas cuyo primer campo es un id (P001, K001…).
/^\|/ {
  id = trim($2)
  if (id !~ /^[A-Z][0-9][0-9][0-9]$/) {
    # Una fila que parece de la tabla pero con un id mal escrito.
    if (id != "Id" && id !~ /^-+$/ && id != "") falla("id raro «" id "»")
    next
  }
  filas++
  if (NF != 9) { falla(id ": tiene " NF-2 " columnas y deben ser 7"); next }
  pedido = trim($3); hora = trim($4); fuente = trim($5)
  dueno = trim($6); estado = trim($7); evid = trim($8)
  if (id in visto) falla(id ": id repetido (también en la línea " visto[id] ")")
  visto[id] = NR
  if (pedido == "" || pedido == "—") falla(id ": sin pedido")
  if (hora !~ /^20[0-9][0-9]-[01][0-9]-[0-3][0-9]/) falla(id ": la hora no empieza con AAAA-MM-DD")
  if (fuente == "" || fuente == "—" || fuente == "?") falla(id ": sin fuente")
  if (dueno == "") falla(id ": sin dueño")
  k = split(dueno, ds, / \+ /)
  for (i = 1; i <= k; i++)
    if (ds[i] !~ /^(App|Diseño|Tablero|Revisión|Wil|Directora)$/) falla(id ": dueño desconocido «" ds[i] "»")
  if (estado !~ /^(abierto|en curso|hecho|después|descartado|sin comprobar)$/) falla(id ": estado desconocido «" estado "»")
  if (estado == "hecho" && !tiene_commit(evid) && evid !~ /(^|[^A-Za-z])[ADT][0-9][0-9][0-9]([^0-9]|$)|cmsg_/)
    falla(id ": «hecho» sin evidencia (commit, aviso A/D/T o cmsg_)")
  if ((estado == "después" || estado == "descartado") && evid !~ /«[^»]+»/)
    falla(id ": «" estado "» sin las palabras de Wil entre «»")
  if (evid == "" || evid == "—") falla(id ": sin evidencia ni qué sigue")
}
END {
  if (filas == 0) { print "FALLA: ninguna fila con id"; n++ }
  if (n) { print n " falla(s)"; exit 1 }
  print "OK"
}' "$f" || fallo=1

# Barrido: lo que quedó a medias en git tiene que tener su fila.
# Sin las ramas no se puede saber: eso también es falla.
[ "${SIN_BARRIDO:-}" = 1 ] && { [ "${fallo:-0}" = 1 ] && exit 1; echo "barrido: saltado (SIN_BARRIDO=1)"; exit 0; }
python3 - "$f" <<'PY' || fallo=1
import re, subprocess, sys
lista = open(sys.argv[1], encoding='utf-8').read()
ramas = ['origin/claude/dreamy-faraday-wt46rh', 'origin/claude/investigacion-finerd',
         'origin/claude/tablero', 'origin/beta-prueba']
def git(*a):
    return subprocess.run(['git', *a], capture_output=True, text=True).stdout
fallas = []
for r in ramas:
    if not git('rev-parse', '--verify', '-q', r).strip():
        fallas.append(f'falta la rama {r}: corré git fetch origin {r[7:]}')
if fallas:
    print('\n'.join('FALLA barrido: ' + x for x in fallas)); sys.exit(1)
# A) Un archivo de docs/ que en sus 5 primeras líneas dice que quedó a medias.
cabeza = re.compile(r'INCOMPLETO|PARAD[OA]\b|parad[oa] por (el )?l[íi]mite|se par[óo] por (el )?l[íi]mite')
vistos = set()
for r in ramas[:3]:
    for ruta in git('ls-tree', '-r', '--name-only', r, '--', 'docs').split():
        if not ruta.endswith('.md') or ruta in vistos: continue
        if ruta.startswith(('docs/respaldo-auto/', 'docs/BITACORA')) or ruta == 'docs/PENDIENTES.md': continue
        txt = '\n'.join(git('show', f'{r}:{ruta}').split('\n')[:5])
        if cabeza.search(txt):
            vistos.add(ruta)
            if ruta not in lista: fallas.append(f'{ruta} ({r[7:]}) dice que quedó a medias y no está en la lista')
# B) Un commit desde el 14 oct que dice que se paró por el límite.
log = git('log', '--remotes', '--since=2026-10-14', '--format=%h %s', '-E', '-i',
          '--grep=parad[oa] por (el )?l[íi]mite|se par[óo] por (el )?l[íi]mite')
for linea in log.splitlines():
    h = linea.split()[0][:7]
    if h not in lista: fallas.append(f'commit {linea[:90]} se paró y no está en la lista')
# C) El spec publicado deja algo para otra tanda o fuera de esta versión.
spec = git('show', 'origin/beta-prueba:docs/HOMECOMING-v7-SPEC.md').split('\n')
marca = re.compile(r'tanda aparte|otra tanda|no se construye en esta versi[óo]n|[Ss]igue abierto|[Qq]ueda para Wilmer')
seccion = ''
for n, l in enumerate(spec, 1):
    m = re.match(r'#{2,4} (\S+)', l)
    if m: seccion = m.group(1).rstrip('.,·')
    if not marca.search(l): continue
    q = re.search(r'\b\d\d-Q\d+\b', l)
    ancla = q.group(0) if q else seccion
    if not re.search(r'(?<![\w.])' + re.escape(ancla) + r'(?![\w])', lista):
        fallas.append(f'spec línea {n} (sección {ancla}) deja algo aparte y la lista no nombra «{ancla}»')
if fallas:
    print('\n'.join('FALLA barrido: ' + x for x in fallas)); print(f'{len(fallas)} falla(s) del barrido'); sys.exit(1)
print('barrido: OK')
PY
[ "${fallo:-0}" = 1 ] && exit 1
exit 0
