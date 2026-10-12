#!/bin/bash
# Ayudas mecánicas del encargo de cada noche (docs/tablero/NOCHE.md). Se corre con: bash docs/tablero/noche.sh <orden>
#   inicio          fecha y hora de Costa Rica, el título de la noche, la hora en UTC para el kanban y la carpeta de lectura (la deja vacía)
#   git             baja las ramas e imprime, por rama, los commits nuevos desde docs/tablero/ULTIMA.txt
#   avisos          avisos de App y de Diseño para Tablero que nadie atendió
#   anterior        la sesión de la noche anterior, leída de la línea «Sesión:» del último diario que no es de hoy
#   base CARPETA    arma docs/tablero/kanban/base.json con lo que ArtifactData guardó en CARPETA (out_dir)
#   camino CARPETA  calcula el camino de versiones con la regla de NOCHE.md; si cambia algo, deja CARPETA/escribir-camino.json
#   chats CARPETA [N "título nuevo"]...  muestra los chats de meta/chats; con N y título, deja la lista completa en CARPETA/escribir-chats.json
#   ultima          pone al día docs/tablero/ULTIMA.txt con las ramas que «git» miró
#   revisar         comprueba lo que se va a subir
# Sin orden hace «git». Solo escribe dentro de docs/tablero/, de .git/ y de un archivo temporal. Nunca hace commit ni push.
# Se prueba con docs/tablero/probar-noche.sh (origin local de mentira).
# Un clon de una sola rama (el de una sesión nueva) no trae las otras ramas: «git» ensancha el refspec y baja cada una.
export PYTHONIOENCODING=utf-8
# cut y awk cuentan letras, no bytes, para no partir una «ñ» o una tilde
if locale -a 2>/dev/null | grep -qi '^c\.utf'; then export LC_ALL=C.UTF-8; fi
cd "$(dirname "${BASH_SOURCE[0]}")/../.." || exit 1
GD=$(git rev-parse --git-dir 2>/dev/null) || { echo "No estoy dentro de un repositorio git."; exit 1; }
APP=claude/dreamy-faraday-wt46rh
DIS=claude/investigacion-finerd
TAB=claude/tablero
BETA=beta-prueba
ULT=docs/tablero/ULTIMA.txt
BASE=docs/tablero/kanban/base.json
ESTADO="$GD/noche-mirado.txt"

necesita_python() {
  command -v python3 >/dev/null 2>&1 && return 0
  echo "Falta python3: «$1» no se puede. Hacelo a mano como dice NOCHE.md y anotalo en el diario."
  exit 3
}
visto() { awk -v r="$1" '$1 == r { print $2; exit }' "$ULT" 2>/dev/null; }
grupo() { case "$1" in "$DIS") echo D ;; "$TAB") echo T ;; *) echo A ;; esac; }
# Costa Rica es UTC-6 todo el año. Si esta máquina no tiene la zona (sin tzdata), date contesta +0000 sin avisar:
# se comprueba y, si no da -0600, se usa CST6, que no necesita tzdata.
TZCR=America/Costa_Rica
[ "$(TZ=$TZCR date +%z)" = "-0600" ] || TZCR=CST6
cr() { TZ=$TZCR date "$@"; }
hoy_cr() { cr +%Y-%m-%d; }

cmd_inicio() {
  local m=(ene feb mar abr may jun jul ago set oct nov dic) dia mes hora
  read -r dia mes hora < <(cr '+%d %m %H:%M')
  echo "hoy_cr=$(hoy_cr)   hora_cr=$hora   (diario: docs/tablero/diario/$(hoy_cr).md)"
  echo "titulo=Homecoming · Tablero · noche $((10#$dia)) ${m[$((10#$mes - 1))]}"
  echo "iso_utc=$(date -u +%Y-%m-%dT%H:%M:%SZ)   (para meta/tablero.fecha)"
  rm -rf "$PWD/docs/tablero/kanban/lectura"
  echo "lectura=$PWD/docs/tablero/kanban/lectura   (la carpeta <L> del paso 5: out_dir de las lecturas del kanban; no se sube)"
}

cmd_git() {
  git config remote.origin.fetch '+refs/heads/*:refs/remotes/origin/*'
  local protos="" protos_ok=0 lista r u h n tmp comunes fallaron mirados=0
  if lista=$(git ls-remote --heads origin 'proto/*' 2>/dev/null); then
    protos_ok=1
    protos=$(printf '%s\n' "$lista" | sed 's#.*refs/heads/##' | sort)
  else
    echo "AVISO: no pude listar las ramas proto/* de origin (¿sin red?). Uso solo las ramas fijas."
  fi
  : > "$ESTADO"
  if [ $protos_ok -eq 1 ]; then
    echo "#protos-ok" >> "$ESTADO"
    # las proto/* que origin dice tener (aunque su bajada falle): «ultima» solo quita de ULTIMA.txt las que no están aquí
    printf '%s\n' "$protos" | grep -v '^$' | sed 's/^/#remoto /' >> "$ESTADO"
  fi
  fallaron=" "
  for r in $APP $DIS $TAB $BETA $protos; do
    git fetch -q --depth=100 origin "$r" 2>/dev/null || { echo "NO BAJÓ $r"; fallaron="$fallaron$r "; }
  done
  tmp=$(mktemp)
  # mostrar RAMA ASUNTOS COMMITS REV...: los asuntos (hasta ASUNTOS), cuántos archivos tocaron los COMMITS y los primeros; guarda los archivos para la pista de choques
  mostrar() {
    local r=$1 max=$2 cuantos=$3 g files nf
    shift 3
    g=$(grupo "$r")
    git -c core.quotepath=off log -n "$max" --format='  %h %ad %s' --date=short "$@" | cut -c1-170
    files=$(git -c core.quotepath=off log -n "$cuantos" --name-only --format= "$@" | grep -v '^$' | sort -u)
    [ -n "$files" ] || return 0
    printf '%s\n' "$files" | awk -v g="$g" '{ print g "\t" $0 }' >> "$tmp"
    nf=$(printf '%s\n' "$files" | wc -l)
    echo "  archivos ($nf): $(printf '%s\n' "$files" | head -10 | paste -sd' ' -)$([ "$nf" -gt 10 ] && echo " … (+$((nf - 10)) más)")" | cut -c1-600
  }
  for r in $APP $DIS $TAB $BETA $protos; do
    u=$(visto "$r")
    case "$fallaron" in *" $r "*) echo "== $r  no se pudo bajar: no la miré"; continue ;; esac
    if ! git rev-parse -q --verify "origin/$r^{commit}" >/dev/null 2>&1; then
      echo "== $r  no está bajada: no la miré"
      continue
    fi
    h=$(git rev-parse --short "origin/$r")
    echo "$r $h" >> "$ESTADO"
    mirados=$((mirados + 1))
    if [ -z "$u" ]; then
      echo "== $r  NUEVA (no está en ULTIMA.txt), ahora en $h; los últimos 5:"
      mostrar "$r" 5 5 "origin/$r"
    elif ! git cat-file -e "$u^{commit}" 2>/dev/null; then
      echo "== $r  el commit visto ($u) no está en este clon; ahora en $h; los últimos 5:"
      mostrar "$r" 5 5 "origin/$r"
    else
      n=$(git rev-list --count "$u..origin/$r")
      if [ "$n" = 0 ]; then
        echo "== $r  sin commits nuevos (sigue en $h)"
      else
        echo "== $r  $n commits nuevos desde $u, ahora en $h"
        mostrar "$r" 20 100 "$u..origin/$r"
        [ "$n" -gt 20 ] && echo "  … y $((n - 20)) commits más"
      fi
    fi
  done
  echo
  if [ "$mirados" -eq 0 ]; then
    echo "No pude mirar ninguna rama: anotalo en el diario y no toques ULTIMA.txt."
    rm -f "$tmp"
    return 0
  fi
  echo "== Archivos tocados por más de un chat (A App, D Diseño, T Tablero). Es una pista, no un veredicto; no cuentan los archivos de memoria de cada rama, los pases (docs/handoff) ni .claude/:"
  comunes=$(sort -u "$tmp" | awk -F'\t' '
    $2 ~ /^docs\/(avisos\.md|avisos-vistos\.txt|MEMORIA-CORTA\.md|ESTADO\.md|BITACORA\.md)$/ { next }
    $2 ~ /^docs\/handoff\// { next }
    $2 ~ /^\.claude\// { next }
    { g[$2] = g[$2] $1; c[$2]++ }
    END { for (f in c) if (c[f] > 1) print "  " f "  (" g[f] ")" }' | sort | head -15)
  echo "${comunes:-  ninguno}"
  rm -f "$tmp"
}

cmd_avisos() {
  necesita_python avisos
  python3 - "$APP" "$DIS" <<'PY'
import re, subprocess, sys, unicodedata

def sin_tildes(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')

vistos = set()
try:
    for l in open('docs/avisos-vistos.txt', encoding='utf-8'):
        l = l.strip()
        if l and not l.startswith('#'):
            vistos.add(l.split()[0].upper())
except OSError:
    pass

total = 0
for rama in sys.argv[1:]:
    r = subprocess.run(['git', 'show', 'origin/%s:docs/avisos.md' % rama], capture_output=True, text=True)
    print('== avisos en %s' % rama)
    if r.returncode != 0:
        print('  no pude leer docs/avisos.md de esa rama (¿no está bajada?)')
        continue
    hay = 0
    for linea in r.stdout.splitlines():
        s = linea.strip()
        if not s.startswith(('-', '*')):
            continue
        partes = [p.strip() for p in s.lstrip('-* ').split(' · ')]
        if len(partes) < 4 or not partes[2].lower().startswith('para:'):
            if 'para:' in s.lower():
                print('  RARO (no se entiende; leelo a mano): ' + s[:100])
            continue
        cod = partes[0].strip('*').upper()
        cerrado = partes[-1].lower().rstrip('.') in ('cerrado', 'cerrada')
        para = partes[2][5:].strip()
        texto = ' · '.join(partes[3:-1] if cerrado else partes[3:])
        palabras = set(re.split(r'[^a-z]+', sin_tildes(para.lower())))
        if cerrado or cod in vistos or not (palabras & {'tablero', 'todos'}):
            continue
        aparte = ''
        if '(' in para or palabras & {'menos', 'sin', 'excepto', 'salvo', 'no'}:
            aparte = '  [excluye a alguien: leelo a mano]'
        hay += 1
        print('  - %s · %s · para: %s · %s%s' % (cod, partes[1], para, texto[:200] + ('…' if len(texto) > 200 else ''), aparte))
    if not hay:
        print('  ninguno sin atender')
    total += hay
print('Total sin atender: %d' % total)
PY
}

cmd_base() {
  local carpeta="$1"
  [ -d "$carpeta" ] || { echo "Falta la carpeta con lo leído (la de out_dir): noche.sh base CARPETA"; exit 2; }
  necesita_python base
  python3 - "$carpeta" "$BASE" <<'PY'
import datetime, glob, json, os, re, sys

carpeta, destino = sys.argv[1], sys.argv[2]
salida = {}
for col in ('meta', 'tarjetas', 'respuestas'):
    salida[col] = {}
    for f in sorted(glob.glob(os.path.join(carpeta, col, '*.json'))):
        try:
            salida[col][os.path.basename(f)[:-5]] = json.load(open(f, encoding='utf-8'))
        except ValueError as e:
            print('FALLA: %s no es JSON (%s)' % (f, e))
            sys.exit(1)
for k in ('tablero', 'camino', 'chats'):
    if k not in salida['meta']:
        print('AVISO: falta meta/%s en lo que leíste' % k)
if not salida['tarjetas']:
    print('AVISO: no hay ninguna tarjeta en lo que leíste; ¿la lectura falló? No toco base.json.')
    sys.exit(1)

# Lo que escribe una persona puede nombrar un modelo (hablan de modelos); «revisar» no deja subir ningún id ni nombre,
# y base.json es una copia que no se edita a mano: se cambian aquí, en todos los textos, por [modelo].
ids_modelo = re.compile(r'claude-[a-z0-9]+-[0-9][a-z0-9.-]*')
nombres_modelo = re.compile(r'(?i)\b(opus|sonnet|haiku|fable)\b')   # la misma lista de nombre de modelo que usa «revisar»
cambiados = 0

def limpiar(v):
    global cambiados
    if isinstance(v, str):
        v, n1 = ids_modelo.subn('[modelo]', v)
        v, n2 = nombres_modelo.subn('[modelo]', v)
        cambiados += n1 + n2
        return v
    if isinstance(v, dict):
        return {k: limpiar(x) for k, x in v.items()}
    if isinstance(v, list):
        return [limpiar(x) for x in v]
    return v

salida = limpiar(salida)
if cambiados:
    print('base.json: %d nombres de modelo cambiados por [modelo] (la regla no deja subirlos)' % cambiados)

texto = json.dumps(salida, ensure_ascii=False, indent=2, sort_keys=True) + '\n'
json.loads(texto)
antes = open(destino, encoding='utf-8').read() if os.path.exists(destino) else None
if antes == texto:
    print('base.json: sin cambios')
else:
    open(destino, 'w', encoding='utf-8').write(texto)
    print('base.json: puesto al día (copia de lo que había en el kanban antes de escribir)')

cols = {}
for t in salida['tarjetas'].values():
    c = t.get('columna', '?') if isinstance(t, dict) else '?'
    cols[c] = cols.get(c, 0) + 1
print('tarjetas: %d (%s); respuestas: %d' % (len(salida['tarjetas']), ', '.join('%s %d' % kv for kv in sorted(cols.items())), len(salida['respuestas'])))

ahora = datetime.datetime.now(datetime.timezone.utc)
sin_leer = []
for id_, r in sorted(salida['respuestas'].items()):
    t = salida['tarjetas'].get(id_)
    if not isinstance(r, dict) or not isinstance(t, dict) or t.get('columna') != 'te-toca':
        continue
    try:
        f = datetime.datetime.fromisoformat(str(r.get('fecha', '')).replace('Z', '+00:00'))
    except ValueError:
        continue
    if f.tzinfo is None:
        f = f.replace(tzinfo=datetime.timezone.utc)
    if (ahora - f).total_seconds() > 24 * 3600:
        sin_leer.append('  - %s · chat %s · contestada %s · letra %s' % (id_, t.get('chat', '?'), r.get('fecha'), r.get('letra') or '(solo nota)'))
print('respuestas sin leer (tarjeta todavía en te-toca, contestada hace más de 24 h): %d' % len(sin_leer))
print('\n'.join(sin_leer))
PY
}

cmd_camino() {
  local carpeta="$1"
  [ -f "$carpeta/meta/camino.json" ] || { echo "Falta $carpeta/meta/camino.json: leé meta con out_dir primero. noche.sh camino CARPETA"; exit 2; }
  necesita_python camino
  python3 - "$carpeta" "$(visto "$APP")" <<'PY'
import json, os, re, subprocess, sys

carpeta, visto_app = sys.argv[1], sys.argv[2]
salida = os.path.join(carpeta, 'escribir-camino.json')
if os.path.exists(salida):
    os.remove(salida)

def git(*a):
    r = subprocess.run(['git'] + list(a), capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None

def num(v):
    m = re.match(r'v(\d+)\.(\d+)', str(v))
    return (int(m.group(1)), int(m.group(2))) if m else None

camino = json.load(open(os.path.join(carpeta, 'meta', 'camino.json'), encoding='utf-8'))
vs = camino.get('versiones')
if not isinstance(vs, list) or not vs:
    print('FALLA: meta/camino no trae la lista «versiones». No escribas el camino.')
    sys.exit(1)

sw = git('show', 'origin/beta-prueba:app/sw.js')
m = re.search(r'homecoming-v(\d+)\.(\d+)[.0-9]*', sw or '')
if not m:
    print('FALLA: no pude leer la versión publicada en beta-prueba (¿corriste «git»?). No cambies el camino.')
    sys.exit(1)
publicada = (int(m.group(1)), int(m.group(2)))
print('publicada en beta-prueba: %s  ->  cuenta como v%d.%d' % (m.group(0), publicada[0], publicada[1]))

protos = set()
for ref in (git('for-each-ref', '--format=%(refname:short)', 'refs/remotes/origin/proto/') or '').split():
    mm = re.match(r'origin/proto/v(\d)(\d\d)$', ref)
    if mm:
        protos.add((int(mm.group(1)), int(mm.group(2))))
print('ramas proto/v7NN: ' + (' '.join('v%d.%d' % p for p in sorted(protos)) or 'ninguna'))

rango = ['%s..origin/claude/dreamy-faraday-wt46rh' % visto_app] if visto_app and git('cat-file', '-e', visto_app + '^{commit}') is not None else ['-n', '30', 'origin/claude/dreamy-faraday-wt46rh']
evid = {}
log = git('log', '--format=@@%h %s', '--name-only', *rango) or ''
for bloque in log.split('@@')[1:]:
    lineas = bloque.strip().splitlines()
    if not lineas:
        continue
    toca_app = any(l.startswith('app/') for l in lineas[1:])
    for mm in re.finditer(r'v(\d+)\.(\d+)', lineas[0]):
        if toca_app:
            evid[(int(mm.group(1)), int(mm.group(2)))] = lineas[0][:70]
print('commits nuevos de App que nombran una versión y tocan app/: ' + (', '.join('v%d.%d (%s)' % (k + (v.split(' ')[0],)) for k, v in sorted(evid.items())) or 'ninguno'))

cambios = []
nuevas = []
for x in vs:
    y = dict(x)
    n, est = num(x.get('v')), x.get('estado')
    if n is not None and est != 'hecha':
        if n <= publicada:
            y['estado'] = 'hecha'
        elif est == 'falta' and (n in protos or n in evid):
            y['estado'] = 'en-curso'
    if y['estado'] != est:
        cambios.append('  %s: %s -> %s' % (x.get('v'), est, y['estado']))
    nuevas.append(y)

if not cambios:
    print('camino: SIN CAMBIOS. No escribas meta/camino.')
else:
    json.dump({'versiones': nuevas}, open(salida, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('camino: CAMBIA. La lista completa quedó en %s (usala con file_path en el batch):' % salida)
    print('\n'.join(cambios))
PY
}

cmd_ultima() {
  [ -s "$ESTADO" ] || { echo "Falta correr «git» antes (no sé qué ramas miré)."; exit 1; }
  necesita_python ultima
  python3 - "$ESTADO" "$ULT" "$(cr '+%Y-%m-%d %H:%M')" <<'PY'
import sys

estado, ult, ahora = sys.argv[1:4]
nuevo, orden, remoto, protos_ok = {}, [], set(), False
for l in open(estado, encoding='utf-8'):
    l = l.strip()
    if l == '#protos-ok':
        protos_ok = True
    elif l.startswith('#remoto '):
        remoto.add(l.split(None, 1)[1])
    elif l and not l.startswith('#'):
        r, h = l.split()[:2]
        nuevo[r] = h
        orden.append(r)
if not nuevo:
    print('No miré ninguna rama (todas las bajadas fallaron): no toco ULTIMA.txt. Anotalo en el diario.')
    sys.exit(1)
viejo = []
try:
    for l in open(ult, encoding='utf-8'):
        p = l.split()
        if len(p) >= 2 and not l.startswith('#'):
            viejo.append((p[0], p[1]))
except OSError:
    pass
salida, usados = [], set()
for r, h in viejo:
    if r in nuevo:
        salida.append((r, nuevo[r]))
        usados.add(r)
    elif r.startswith('proto/') and protos_ok and r not in remoto:
        # origin la lista y esta no está: ya no existe (no es que la bajada falló)
        print('quito %s: origin ya no la lista' % r)
    else:
        print('dejo %s como estaba (%s): esta noche no la miré' % (r, h))
        salida.append((r, h))
for r in orden:
    if r not in usados:
        salida.append((r, nuevo[r]))
        print('agrego %s' % r)
with open(ult, 'w', encoding='utf-8') as f:
    f.write('# Último commit visto de cada rama (lo pone al día cada noche). %s\n' % ahora)
    for r, h in salida:
        f.write('%s %s\n' % (r, h))
print('ULTIMA.txt al día: %d ramas' % len(salida))
PY
}

cmd_revisar() {
  necesita_python revisar
  python3 - "$(hoy_cr)" "$BASE" "$ULT" <<'PY'
import json, os, re, subprocess, sys

hoy, base, ult = sys.argv[1:4]
fallas, avisos = [], []
diario = 'docs/tablero/diario/%s.md' % hoy
if not os.path.isfile(diario):
    fallas.append('falta el diario de hoy: %s' % diario)
else:
    n = len(open(diario, encoding='utf-8').read().splitlines())
    if n == 0:
        fallas.append('el diario de hoy está vacío')
    elif n > 30:
        fallas.append('el diario tiene %d líneas; el tope es 30' % n)
    # la noche siguiente archiva esta sesión con el id de esta línea (noche.sh anterior)
    ses = [l for l in open(diario, encoding='utf-8').read().splitlines() if l.startswith('Sesión:')]
    if not ses:
        fallas.append('al diario le falta la línea «Sesión: session_…» (o «Sesión: desconocida» si no hay get_session)')
    elif not re.match(r'^Sesión: *(session_[A-Za-z0-9_-]+|desconocida) *$', ses[0]):
        fallas.append('la línea «Sesión:» del diario está mal escrita: %s' % ses[0][:60])
if os.path.exists(base):
    try:
        json.load(open(base, encoding='utf-8'))
    except ValueError as e:
        fallas.append('base.json no es JSON válido (%s)' % e)
for i, l in enumerate(open(ult, encoding='utf-8').read().splitlines(), 1):
    if l.strip() and not l.startswith('#') and not re.match(r'^\S+ [0-9a-f]{7,40}$', l):
        fallas.append('ULTIMA.txt línea %d no es «rama commit»: %s' % (i, l[:60]))
# lo que nunca debe llegar al repo: la línea de arte en base64 y los ids de modelos (los trae get_session)
# y los nombres de los modelos, en cualquier mayúscula (la regla es no escribir ni el id ni el nombre: «el rápido», «el grande»)
prohibidos = [(r'const WEBP=', 'la línea const WEBP='), (r'claude-[a-z0-9]+-[0-9]', 'un id de modelo'),
              (r'(?i)\b(opus|sonnet|haiku|fable)\b', 'un nombre de modelo')]
for ruta in [diario, base, ult]:
    if os.path.isfile(ruta):
        txt = open(ruta, encoding='utf-8').read()
        for pat, que in prohibidos:
            if re.search(pat, txt):
                fallas.append('%s trae %s' % (ruta, que))
st = subprocess.run(['git', 'status', '--porcelain'], capture_output=True, text=True).stdout.splitlines()
for l in st:
    ruta = l[3:].strip().strip('"')
    if ruta.lower().endswith('.xlsx'):
        fallas.append('hay un .xlsx en el árbol: %s' % ruta)
    if not (ruta.startswith(('docs/tablero/diario', 'docs/tablero/kanban/lectura')) or ruta in (ult, base)):
        avisos.append(l)
for a in avisos[:10]:
    print('AVISO, cambio fuera de lo que sube la noche (diario, ULTIMA.txt y base.json): no lo agregues al commit: ' + a)
if fallas:
    for f in fallas:
        print('FALLA: ' + f)
    sys.exit(1)
print('revisar: todo bien')
PY
}

cmd_anterior() {
  local hoy g b f="" l re_id='^Sesión: *(session_[A-Za-z0-9_-]+) *$' re_des='^Sesión: *desconocida *$'
  hoy=$(hoy_cr)
  for g in docs/tablero/diario/*.md; do
    [ -f "$g" ] || continue
    b=${g##*/}
    [[ $b =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}\.md$ ]] || continue
    [[ $b < "$hoy.md" ]] || continue
    if [ -z "$f" ] || [[ $b > $f ]]; then f=$b; fi
  done
  if [ -z "$f" ]; then
    echo "diario_anterior=ninguno"
    echo "sesion_anterior=ninguna   (no hay diario de una noche anterior: no archivés nada)"
    return 0
  fi
  echo "diario_anterior=docs/tablero/diario/$f"
  l=$(grep -m1 '^Sesión:' "docs/tablero/diario/$f" 2>/dev/null | tr -d '\r')
  if [[ $l =~ $re_id ]]; then
    echo "sesion_anterior=${BASH_REMATCH[1]}"
    echo "(Falta comprobar con get_session de ese id: el título empieza por «Homecoming · Tablero · noche », no está en working y no es la tuya. Si algo no calza, no archivés nada y anotalo.)"
  elif [[ $l =~ $re_des ]]; then
    echo "sesion_anterior=ninguna   (ese diario dice «Sesión: desconocida»: no archivés nada y anotalo)"
  else
    echo "sesion_anterior=ninguna   (ese diario no trae una línea «Sesión: session_…» bien escrita: no archivés nada y anotalo)"
  fi
}

cmd_chats() {
  local carpeta="$1"; shift
  [ -f "$carpeta/meta/chats.json" ] || { echo "Falta $carpeta/meta/chats.json: leé meta con out_dir primero. noche.sh chats CARPETA [N \"título nuevo\"]..."; exit 2; }
  necesita_python chats
  python3 - "$carpeta" "$@" <<'PY'
import json, os, sys

carpeta, args = sys.argv[1], sys.argv[2:]
salida = os.path.join(carpeta, 'escribir-chats.json')
if os.path.exists(salida):
    os.remove(salida)
chats = json.load(open(os.path.join(carpeta, 'meta', 'chats.json'), encoding='utf-8')).get('chats')
if not isinstance(chats, list) or not chats or not all(isinstance(c, dict) and isinstance(c.get('titulo'), str) for c in chats):
    print('FALLA: meta/chats no trae la lista «chats» con un titulo en cada uno. No escribas los chats.')
    sys.exit(1)
if len(chats) != 3:
    print('AVISO: meta/chats trae %d chats y el encargo dice tres (Tablero, App, Diseño). Anotalo en el diario.' % len(chats))
print('chats, en el orden que están:')
for i, c in enumerate(chats, 1):
    print('  %d. %s' % (i, c['titulo']))
if len(args) % 2:
    print('FALLA: cada cambio lleva el número y el título nuevo: noche.sh chats CARPETA N "título nuevo"')
    sys.exit(2)
cambios = []
for k in range(0, len(args), 2):
    n, nuevo = args[k], args[k + 1].strip()
    if not n.isdigit() or not 1 <= int(n) <= len(chats):
        print('FALLA: el número %s no es de ningún chat (1 a %d).' % (n, len(chats)))
        sys.exit(2)
    if not nuevo.startswith('Homecoming · ') or nuevo.lower().startswith('homecoming · tablero · noche') or len(nuevo) > 120:
        print('FALLA: «%s» no es el título de uno de los chats de Homecoming (empieza por «Homecoming · », no es la noche).' % nuevo[:60])
        sys.exit(2)
    if chats[int(n) - 1]['titulo'] != nuevo:
        cambios.append('  %s: %s -> %s' % (n, chats[int(n) - 1]['titulo'], nuevo))
        chats[int(n) - 1]['titulo'] = nuevo
if not cambios:
    print('chats: SIN CAMBIOS. No escribas meta/chats.')
else:
    json.dump({'chats': chats}, open(salida, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('chats: CAMBIA. La lista completa quedó en %s (usala con file_path en el batch):' % salida)
    print('\n'.join(cambios))
PY
}

case "${1:-git}" in
  inicio)  cmd_inicio ;;
  git)     cmd_git ;;
  avisos)  cmd_avisos ;;
  anterior) cmd_anterior ;;
  base)    cmd_base "${2:-}" ;;
  camino)  cmd_camino "${2:-}" ;;
  chats)   shift; cmd_chats "${1:-}" "${@:2}" ;;
  ultima)  cmd_ultima ;;
  revisar) cmd_revisar ;;
  *) sed -n '2,13p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'; exit 2 ;;
esac
