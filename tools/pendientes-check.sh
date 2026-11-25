#!/usr/bin/env bash
# Revisa docs/PENDIENTES.md. Imprime OK y «barrido: OK», o la lista de fallas y sale con 1.
# Uso: bash tools/pendientes-check.sh [archivo]
#   BASE=<ref>   versión con la que se compara (por defecto origin/claude/tablero)
#   SIN_FETCH=1  no trae las ramas (solo si se acaba de hacer git fetch)
#   PUERTA_BETA=1  además revisa la compuerta de la beta: falla si queda una fila abierta
#                  (solo pasan «hecho», «unida» y «descartado»; «después» se lista aparte y no frena)
set -u
f="$(realpath "${1:-$(dirname "$0")/../docs/PENDIENTES.md}" 2>/dev/null)"
[ -f "$f" ] || { echo "FALLA: no existe ${1:-docs/PENDIENTES.md}"; exit 1; }
cd "$(dirname "$0")/.." || exit 1
if [ "${SIN_FETCH:-}" != 1 ]; then
  # Las ramas proto/* también: ahí viven commits que las filas citan (p. ej. proto/v781, proto/v772-sobre-766).
  # Cada rama con su refspec completo: en un clon de una sola rama, «git fetch origin X» no crea origin/X.
  git fetch -q origin \
    '+refs/heads/claude/dreamy-faraday-wt46rh:refs/remotes/origin/claude/dreamy-faraday-wt46rh' \
    '+refs/heads/claude/investigacion-finerd:refs/remotes/origin/claude/investigacion-finerd' \
    '+refs/heads/claude/tablero:refs/remotes/origin/claude/tablero' \
    '+refs/heads/beta-prueba:refs/remotes/origin/beta-prueba' \
    '+refs/heads/proto/*:refs/remotes/origin/proto/*' 2>/dev/null \
    || { echo "FALLA: no pude traer las ramas (git fetch). Sin ellas no se puede comprobar nada."; exit 1; }
fi
exec python3 - "$f" "${BASE:-origin/claude/tablero}" <<'PY'
import os, re, subprocess, sys

ruta, base = sys.argv[1], sys.argv[2]
texto = open(ruta, encoding='utf-8').read()
fallas = []
def falla(m): fallas.append(m)
def git(*a):
    r = subprocess.run(['git', *a], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ''

RAMAS = ['origin/claude/dreamy-faraday-wt46rh', 'origin/claude/investigacion-finerd',
         'origin/claude/tablero', 'origin/beta-prueba']
for r in RAMAS:
    if not git('rev-parse', '--verify', '-q', r).strip():
        print(f'FALLA: falta la rama {r}'); sys.exit(1)

DUENOS = {'App', 'Diseño', 'Tablero', 'Revisión', 'Wil', 'Directora', 'Narrativa', 'Ahorro', 'Kimi'}
ESTADOS = {'abierto', 'en curso', 'hecho', 'unida', 'después', 'descartado', 'sin comprobar'}
ABIERTOS = {'abierto', 'en curso'}

def leer_filas(t, avisar=True):
    filas = {}
    for n, l in enumerate(t.split('\n'), 1):
        s = l.strip()
        if not s.startswith('|'):
            # Un id de fila fuera de una tabla (viñeta, texto suelto) no cuenta como fila.
            if avisar and re.match(r'^[-*]?\s*[PK]\d{3}\s*\|', s):
                falla(f'línea {n}: parece una fila pero no empieza con «|»')
            continue
        c = [x.strip() for x in s.strip('|').split('|')]
        if c[0] in ('Id', '') or set(c[0]) <= set('-: '):
            continue
        if not re.fullmatch(r'[PK]\d{3}', c[0]):
            if avisar: falla(f'línea {n}: id raro «{c[0]}»')
            continue
        if len(c) != 7:
            if avisar: falla(f'{c[0]}: tiene {len(c)} columnas y deben ser 7')
            continue
        if c[0] in filas and avisar:
            falla(f'{c[0]}: id repetido')
        filas[c[0]] = dict(zip(['id', 'pedido', 'hora', 'fuente', 'dueno', 'estado', 'evid'], c))
    return filas

filas = leer_filas(texto)
if not filas: falla('ninguna fila con id')

# Lo que se puede citar como evidencia, leído de las ramas.
avisos = ''.join(git('show', f'{r}:docs/avisos.md') for r in RAMAS[:3])
def commit_existe(h):
    return bool(git('rev-parse', '--verify', '-q', h + '^{commit}').strip())
def evidencias(s):
    """(commits que existen, commits que no, avisos que existen, avisos que no, trae cmsg_)"""
    ok_c, mal_c, ok_a, mal_a = [], [], [], []
    for w in re.split(r'[^0-9A-Za-z_]+', s):
        if 7 <= len(w) <= 40 and re.fullmatch(r'[0-9a-f]+', w) and re.search(r'[a-f]', w) and re.search(r'\d', w):
            (ok_c if commit_existe(w) else mal_c).append(w)
        elif re.fullmatch(r'[ADT]\d{3}', w):
            (ok_a if re.search(r'^- ' + w + r' ·', avisos, re.M) else mal_a).append(w)
    return ok_c, mal_c, ok_a, mal_a, bool(re.search(r'cmsg_[0-9A-Za-z]{20,}', s))

for i, r in filas.items():
    if r['pedido'] in ('', '—'): falla(f'{i}: sin pedido')
    if not re.match(r'20\d\d-[01]\d-[0-3]\d', r['hora']): falla(f'{i}: la hora no empieza con AAAA-MM-DD')
    if len(r['fuente']) < 6: falla(f'{i}: la fuente «{r["fuente"]}» no dice dónde está')
    ds = r['dueno'].split(' + ') if r['dueno'] else []
    if not ds: falla(f'{i}: sin dueño')
    for d in ds:
        if d not in DUENOS: falla(f'{i}: dueño desconocido «{d}»')
    if r['estado'] not in ESTADOS: falla(f'{i}: estado desconocido «{r["estado"]}»')
    if r['evid'] in ('', '—'): falla(f'{i}: sin evidencia ni qué sigue')
    ok_c, mal_c, ok_a, mal_a, cm = evidencias(r['fuente'] + ' ' + r['evid'])
    for h in mal_c: falla(f'{i}: el commit {h} no existe en ninguna rama traída')
    for a in mal_a: falla(f'{i}: el aviso {a} no está en docs/avisos.md de App, Diseño ni Tablero')
    if r['estado'] == 'hecho' and not (ok_c or ok_a or cm):
        falla(f'{i}: «hecho» sin evidencia que exista (commit, aviso A/D/T o cmsg_)')
    if r['estado'] in ('después', 'descartado'):
        if not re.search(r'«[^»]+»', r['evid']):
            falla(f'{i}: «{r["estado"]}» sin las palabras de Wil entre «»')
        if not (cm or ok_a or re.search(r'\d\d:\d\d', r['evid'])):
            falla(f'{i}: «{r["estado"]}» sin de dónde salen sus palabras (cmsg_, aviso u hora)')
    if r['estado'] == 'unida':
        # Una fila unida no se pierde: apunta a una fila viva, y esa fila la nombra.
        m = re.match(r'Unida a ([PK]\d{3})\b', r['evid'])
        if not m:
            falla(f'{i}: «unida» sin «Unida a Pnnn» al empezar la evidencia')
        else:
            d = filas.get(m.group(1))
            if not d:
                falla(f'{i}: unida a {m.group(1)}, que no existe')
            elif d['estado'] == 'unida':
                falla(f'{i}: unida a {m.group(1)}, que también está unida (tiene que apuntar a una fila viva)')
            elif not re.search(r'(^|[^0-9A-Za-z])' + i + r'([^0-9A-Za-z]|$)', d['pedido'] + ' ' + d['evid']):
                falla(f'{i}: unida a {m.group(1)}, pero {m.group(1)} no nombra a {i}')

# Contra la versión anterior: ninguna fila desaparece, y ninguna abierta se apaga sin palabras de Wil.
viejo = git('show', f'{base}:docs/PENDIENTES.md')
if viejo:
    antes = leer_filas(viejo, avisar=False)
    for i, a in antes.items():
        if i not in filas:
            falla(f'{i}: estaba en {base} y desapareció (una fila no se borra: se cierra con evidencia)')
            continue
        e = filas[i]['estado']
        if a['estado'] in ABIERTOS and e in ('sin comprobar', 'después', 'descartado'):
            _, _, ok_a, _, cm = evidencias(filas[i]['evid'])
            if not (cm or ok_a):
                falla(f'{i}: pasó de «{a["estado"]}» a «{e}» sin un mensaje de Wil (cmsg_) ni un aviso que lo diga')
else:
    print(f'aviso: no hay {base}:docs/PENDIENTES.md para comparar')

# Regla 3 del orden hasta la beta (Wil, «Las seis», 25 nov 02:22:37Z): toda fila abierta o en curso que diga
# «Espera:» dice «La destraba:» después. Misma regla que tools/espera-check.py; la metió la directora (25 nov).
for l in texto.split('\n'):
    x = l.split(' | ')
    if len(x) < 7 or not re.match(r'\| [PK]\d', x[0]) or x[5] not in ('abierto', 'en curso'): continue
    i = x[-1].rfind('Espera:')
    if i >= 0 and 'La destraba:' not in x[-1][i:]:
        falla(f"{x[0][2:].strip()}: dice «Espera:» y no dice «La destraba:» (regla 3)")
for m in fallas: print('FALLA ' + m)
if not fallas: print('OK')

# Barrido: lo que quedó a medias en git tiene que tener su fila. Solo cuenta lo nombrado DENTRO de una fila.
en_filas = '\n'.join(r['pedido'] + ' ' + r['fuente'] + ' ' + r['evid'] for r in filas.values())
b = []
cabeza = re.compile(r'INCOMPLETO|PARAD[OA]\b|parad[oa] por (el )?l[íi]mite|se par[óo] por (el )?l[íi]mite')
vistos = set()
for r in RAMAS[:3]:
    for p in git('ls-tree', '-r', '--name-only', r, '--', 'docs').split():
        if not p.endswith('.md') or p in vistos: continue
        if p.startswith(('docs/respaldo-auto/', 'docs/BITACORA', 'docs/archivo/')) or p == 'docs/PENDIENTES.md': continue  # docs/archivo/ es una copia (P150)
        if cabeza.search('\n'.join(git('show', f'{r}:{p}').split('\n')[:5])):
            vistos.add(p)
            if p not in en_filas: b.append(f'{p} ({r[7:]}) dice que quedó a medias y ninguna fila lo nombra')
log = git('log', '--remotes', '--since=2026-10-14', '--format=%h %s', '-E', '-i',
          '--grep=parad[oa] por (el )?l[íi]mite|se par[óo] por (el )?l[íi]mite')
for l in log.splitlines():
    if l.split()[0][:7] not in en_filas: b.append(f'commit {l[:90]} se paró y ninguna fila lo nombra')
spec = git('show', 'origin/beta-prueba:docs/HOMECOMING-v7-SPEC.md').split('\n')
marca = re.compile(r'tanda aparte|otra tanda|no se construye en esta versi[óo]n|[Ss]igue abierto|[Qq]ueda para Wilmer'
                   r'|punto abierto|sin decidir|[Ee]spera decisi[óo]n')
cola = texto.split('\n## 4.', 1)[1] if '\n## 4.' in texto else ''
excepciones = set(re.findall(r'^- (\S+): ', cola, re.M))
def separado(t, a, z):
    izq = t[a - 1] if a else ' '
    der = t[z] if z < len(t) else ' '
    return not (izq.isalnum() or izq in '._-') and not (der.isalnum() or der in '_-')
def nombrado(ancla):
    if ancla in excepciones: return True
    if len(ancla) < 3:  # «R», «8», «U2»: solo cuenta escrito como «sección X»
        return re.search('sección ' + re.escape(ancla) + r'(\W|$)', en_filas) is not None
    return any(separado(en_filas, m.start(), m.end()) for m in re.finditer(re.escape(ancla), en_filas))
seccion = ''
for n, l in enumerate(spec, 1):
    m = re.match(r'#{2,4} (\S+)', l)
    if m: seccion = m.group(1).rstrip('.,·')
    if not marca.search(l): continue
    q = re.search(r'\b\d\d-Q\d+\b', l)
    ancla = q.group(0) if q else seccion
    if not nombrado(ancla):
        b.append(f'spec línea {n} (sección {ancla}) deja algo abierto y ninguna fila nombra «{ancla}»')
for m in b: print('FALLA barrido: ' + m)
print(f'{len(b)} falla(s) del barrido' if b else 'barrido: OK')
if fallas: print(f'{len(fallas)} falla(s) de la lista')
puerta = []
if os.environ.get('PUERTA_BETA') == '1':
    # Compuerta de la beta (Wil, 29 oct 20:04:53Z): `beta` no sale mientras quede una fila abierta.
    frenan = [r for r in filas.values() if r['estado'] not in ('hecho', 'unida', 'descartado', 'después')]
    luego = [r for r in filas.values() if r['estado'] == 'después']
    for r in sorted(frenan, key=lambda r: r['id']):
        puerta.append(r['id'])
        print(f"FRENA la beta: {r['id']} ({r['estado']}, {r['dueno']})")
    for r in sorted(luego, key=lambda r: r['id']):
        print(f"no frena (después, con palabras de Wil): {r['id']} ({r['dueno']})")
    print(f'puerta de la beta: CERRADA, {len(puerta)} fila(s) abiertas' if puerta else 'puerta de la beta: ABIERTA')
sys.exit(1 if (fallas or b or puerta) else 0)
PY
