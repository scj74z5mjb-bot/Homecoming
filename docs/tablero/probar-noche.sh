#!/bin/bash
# Prueba de docs/tablero/noche.sh y de lo que NOCHE.md manda correr, contra un origin local de mentira:
# no toca el repo real, la red ni el kanban.
# Uso: bash docs/tablero/probar-noche.sh [noche.sh [NOCHE.md [.gitignore]]]   (sin argumentos prueba los del repo)
# Sale con 0 si todo pasa. PARAR=1 corta en la primera falla. VERBOSO=1 muestra lo que imprime noche.sh en cada orden. Tarda unos 6 s.
# Para ver que los casos pueden fallar, corrélo con los archivos de una versión anterior:
#   git show <commit>:docs/tablero/noche.sh > /tmp/viejo.sh
#   git show <commit>:docs/tablero/NOCHE.md > /tmp/NOCHE-vieja.md
#   git show <commit>:docs/tablero/kanban/.gitignore > /tmp/gitignore-viejo
#   bash docs/tablero/probar-noche.sh /tmp/viejo.sh /tmp/NOCHE-vieja.md /tmp/gitignore-viejo
# Nada de lo que depende del Routine real se prueba aquí (herramientas de chats, ArtifactData, el push a GitHub).
set -u
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1
export GIT_AUTHOR_NAME=p GIT_AUTHOR_EMAIL=p@p GIT_COMMITTER_NAME=p GIT_COMMITTER_EMAIL=p@p GIT_TERMINAL_PROMPT=0
unset FALLAR_FETCH TZDIR
AQUI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; ESTE="$AQUI/$(basename "${BASH_SOURCE[0]}")"
ruta() { case "$1" in /*) echo "$1" ;; *) echo "$PWD/$1" ;; esac; }
SH=$(ruta "${1:-$AQUI/noche.sh}"); MD=$(ruta "${2:-$AQUI/NOCHE.md}"); GI=$(ruta "${3:-$AQUI/kanban/.gitignore}")
for f in "$SH" "$MD" "$GI"; do [ -f "$f" ] || { echo "No existe $f"; exit 2; }; done
command -v python3 >/dev/null 2>&1 || { echo "Falta python3"; exit 2; }
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
fallas=0; pasan=0; SAL=""; RC=0
ok()  { echo "PASA  $1"; pasan=$((pasan+1)); }
mal() {
  echo "FALLA $1"; fallas=$((fallas+1))
  [ -n "$SAL" ] && printf '%s\n' "$SAL" | head -8 | sed 's/^/        | /'
  [ "${PARAR:-0}" = "1" ] && exit 1
  return 0
}
si()  { if eval "$1"; then ok "$2"; else mal "$2"; fi; }   # si 'condición' 'nombre del caso'
caso() { echo; echo "== $1"; }

APP=claude/dreamy-faraday-wt46rh; DIS=claude/investigacion-finerd; TAB=claude/tablero; BETA=beta-prueba
HOY=$(TZ=CST6 date +%Y-%m-%d)
# Los nombres de los modelos no se escriben en ningún archivo (ni en este): se arman al correr.
M1="Son""net"; M2="OP""US"; M3="hai""ku"; M4="Fa""ble"
PAT="op""us|son""net|hai""ku|fa""ble"

# git de mentira: hace fallar «git fetch» de las ramas que diga FALLAR_FETCH (o de todas con TODAS) y «git ls-remote» si hay FALLAR_LS;
# lo demás pasa al git de verdad
SHIM="$T/shim"; mkdir -p "$SHIM"; GIT_REAL=$(command -v git); export GIT_REAL
cat > "$SHIM/git" <<'EOF'
#!/bin/bash
if [ "${1:-}" = ls-remote ] && [ -n "${FALLAR_LS:-}" ]; then
  echo "fatal: no se pudo listar origin (falla de mentira de la prueba)" >&2
  exit 128
fi
if [ "${1:-}" = fetch ] && [ -n "${FALLAR_FETCH:-}" ]; then
  ult="${*: -1}"
  if [ "$FALLAR_FETCH" = TODAS ] || [[ " $FALLAR_FETCH " == *" $ult "* ]]; then
    echo "fatal: no se pudo bajar $ult (falla de mentira de la prueba)" >&2
    exit 128
  fi
fi
exec "$GIT_REAL" "$@"
EOF
chmod +x "$SHIM/git"

# entorno NOMBRE: un origin local con las ramas de Homecoming (App, Diseño, Tablero, beta-prueba, proto/*), una semilla desde
# donde se escribe en ellas y un clon superficial de una sola rama, como el que trae una sesión nueva (deja CLON, SEM y ORIG).
entorno() {
  local d="$T/$1"
  SEM="$d/semilla"; ORIG="$d/origin.git"; CLON="$d/clon"
  mkdir -p "$d"
  git -c init.defaultBranch=main init -q "$SEM"
  (
    cd "$SEM" || exit 1
    echo Homecoming > README.md; git add -A; git commit -qm "main"
    git checkout -q -b "$BETA"
    mkdir app; echo "const CACHE='homecoming-v7.59.1';" > app/sw.js; git add -A; git commit -qm "v7.59.1"
    git rev-parse --short HEAD > "$d/visto-beta"
    git checkout -q -b "$APP"
    echo uno > app/index.html; git add -A; git commit -qm "v7.59.1: base"
    git rev-parse --short HEAD > "$d/visto-app"
    echo dos > app/index.html; git add -A; git commit -qm "v7.60: arreglo del anillo"
    git checkout -q -b proto/v760
    echo tres > app/index.html; git add -A; git commit -qm "v7.60: cerrada"
    git rev-parse --short HEAD > "$d/visto-v760"
    git checkout -q -b "$DIS" main
    mkdir -p docs/investigacion; echo a > docs/investigacion/a.md; git add -A; git commit -qm "maqueta"
    git rev-parse --short HEAD > "$d/visto-dis"
    echo b > docs/investigacion/b.md; git add -A; git commit -qm "maqueta 2"
    git checkout -q -b proto/t-ui main
    echo ui > ui.txt; git add -A; git commit -qm "ui"
    git rev-parse --short HEAD > "$d/visto-tui"
    git checkout -q -b "$TAB" main
    mkdir -p docs/tablero; echo base > docs/tablero/chats.md; git add -A; git commit -qm "tablero"
    git rev-parse --short HEAD > "$d/visto-tab"
    mkdir -p docs/tablero/kanban docs/tablero/diario
    cp "$SH" docs/tablero/noche.sh; cp "$MD" docs/tablero/NOCHE.md; cp "$GI" docs/tablero/kanban/.gitignore
    printf '# Noche vieja\nSesión: session_01ANTIGUAprueba\n' > docs/tablero/diario/2020-01-01.md
    printf '# Noche de ayer\nSesión: session_01NOCHEanteriorPrueba\n' > docs/tablero/diario/2020-01-02.md
    {
      echo "# Último commit visto de cada rama (prueba)"
      echo "$APP $(cat "$d/visto-app")"
      echo "$DIS $(cat "$d/visto-dis")"
      echo "$TAB $(cat "$d/visto-tab")"
      echo "$BETA $(cat "$d/visto-beta")"
      echo "proto/v760 $(cat "$d/visto-v760")"
      echo "proto/t-ui $(cat "$d/visto-tui")"
      echo "proto/viejo 1111111"
    } > docs/tablero/ULTIMA.txt
    git add -A; git commit -qm "noche"
  ) >/dev/null 2>&1
  git clone -q --bare "$SEM" "$ORIG" >/dev/null 2>&1
  git clone -q --depth=1 --single-branch --branch "$TAB" "file://$ORIG" "$CLON" >/dev/null 2>&1
  [ -d "$CLON/.git" ] && [ -f "$CLON/docs/tablero/noche.sh" ] || { echo "No pude armar el entorno «$1»."; exit 2; }
  L="$CLON/docs/tablero/kanban/lectura"
}
# empujar RAMA...: sube esas ramas de la semilla al origin
empujar() { git -C "$SEM" push -q -f "$ORIG" "$@" >/dev/null 2>&1; }
# correr ORDEN...: corre noche.sh en el clon como lo corre la noche; deja la salida en SAL y el código en RC
correr() {
  SAL=$(cd "$CLON" && bash docs/tablero/noche.sh "$@" 2>&1); RC=$?
  if [ "${VERBOSO:-0}" = "1" ]; then echo "    \$ noche.sh ${*/$T/…}   (rc=$RC)"; printf '%s\n' "$SAL" | cut -c1-200 | sed 's/^/    | /'; fi
}
tiene() { printf '%s\n' "$SAL" | grep -qE -- "$1"; }
pj() { python3 -c "import json,sys; d=json.load(open(sys.argv[1])); print($2)" "$1"; }   # pj ARCHIVO 'expresión sobre d'

camino_json() {   # la lista del 12 oct: v7.60 en-curso, v7.73 flexible, el resto falta (15 versiones)
  python3 - "$1" <<'PY'
import json, sys
vs = []
for n in range(60, 75):
    est = 'en-curso' if n == 60 else ('flexible' if n == 73 else 'falta')
    vs.append({'v': 'v7.%d' % n, 'nombre': 'Versión %d' % n, 'estado': est})
json.dump({'versiones': vs}, open(sys.argv[1], 'w'), ensure_ascii=False)
PY
}
estados_camino() {   # los estados de v7.60, 7.61, 7.62, 7.63 y 7.73 en lo que dejó «camino»
  pj "$L/escribir-camino.json" "' '.join(x['estado'] for x in d['versiones'] if x['v'] in ('v7.60','v7.61','v7.62','v7.63','v7.73'))"
}
poner_lectura() {   # lo que ArtifactData deja en out_dir
  mkdir -p "$L/meta" "$L/tarjetas"
  echo '{"fecha":"2026-10-12T20:00:00Z","choque":""}' > "$L/meta/tablero.json"
  camino_json "$L/meta/camino.json"
  cat > "$L/meta/chats.json" <<'EOF'
{"chats":[{"titulo":"Homecoming · Tablero (empezá aquí)","para":"El tablero y el mapa"},{"titulo":"Homecoming · app · desde el 12 oct (noche)","para":"La app"},{"titulo":"Homecoming · diseño · desde el 12 oct (noche)","para":"Maquetas"}]}
EOF
  echo '{"columna":"te-toca","chat":"App","titulo":"Una pregunta"}' > "$L/tarjetas/t001.json"
}
diario_de() { mkdir -p "$CLON/docs/tablero/diario"; printf '%s\n' "$@" > "$CLON/docs/tablero/diario/$HOY.md"; }
buen_diario() { diario_de "# Noche $HOY" "App: v7.60 en su rama." "Diseño: una maqueta." "Esta sesión: claude/tablero; el rápido; xhigh." "Sesión: session_01PRUEBAprueba"; }
estado_de_ultima() { sed 's/^# .*//' "$CLON/docs/tablero/ULTIMA.txt" | sort; }   # sin el encabezado, que lleva la hora

caso "0. El script"
si 'bash -n "$SH"' "noche.sh no tiene errores de sintaxis"
SAL=""

caso "1. El camino de hoy: la noche completa, en el orden de NOCHE.md"
entorno hoy
correr inicio
si '[ $RC -eq 0 ] && tiene "^titulo=Homecoming · Tablero · noche [0-9]+ [a-z]{3}$" && tiene "^iso_utc=[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9:]{8}Z" && tiene "^lectura=.*/docs/tablero/kanban/lectura"' "inicio: título con la fecha de Costa Rica, iso_utc y la carpeta de lectura"
poner_lectura
correr git
si '[ $RC -eq 0 ] && ! tiene "NO BAJÓ" && tiene "^== $APP  1 commits nuevos" && tiene "^== proto/v760  sin commits nuevos"' "git: baja las ramas desde un clon de una sola rama y cuenta los commits nuevos"
correr avisos
si '[ $RC -eq 0 ] && tiene "Total sin atender"' "avisos corre"
correr base "$L"
si '[ $RC -eq 0 ] && [ -s "$CLON/docs/tablero/kanban/base.json" ] && tiene "tarjetas: 1"' "base: arma base.json con lo leído"
correr camino "$L"
si '[ $RC -eq 0 ] && tiene "camino: SIN CAMBIOS" && [ ! -e "$L/escribir-camino.json" ]' "camino: SIN CAMBIOS con los datos de hoy (publicada v7.59.1, v7.60 en curso)"
correr chats "$L"
si '[ $RC -eq 0 ] && tiene "chats: SIN CAMBIOS" && [ ! -e "$L/escribir-chats.json" ]' "chats: SIN CAMBIOS si no cambió ningún título"
correr anterior
si '[ $RC -eq 0 ] && tiene "^sesion_anterior=session_01NOCHEanteriorPrueba$"' "anterior: lee el id del último diario que no es de hoy"
buen_diario
correr ultima
si '[ $RC -eq 0 ] && tiene "ULTIMA.txt al día" && grep -q "^$APP " "$CLON/docs/tablero/ULTIMA.txt"' "ultima: pone al día ULTIMA.txt"
correr revisar
si '[ $RC -eq 0 ] && tiene "revisar: todo bien"' "revisar: todo bien con un diario bueno"

caso "2. Una versión con rama proto/v761 pasa a en curso"
entorno v761
git -C "$SEM" checkout -q -b proto/v761 "$APP" >/dev/null 2>&1
echo cuatro > "$SEM/app/index.html"; git -C "$SEM" add -A >/dev/null; git -C "$SEM" commit -qm "v7.61: empieza" >/dev/null
git -C "$SEM" checkout -q "$APP" >/dev/null 2>&1
echo cinco > "$SEM/app/index.html"; git -C "$SEM" add -A >/dev/null; git -C "$SEM" commit -qm "v7.62: otra más" >/dev/null
echo notas > "$SEM/docs-notas.md"; git -C "$SEM" add -A >/dev/null; git -C "$SEM" commit -qm "v7.63: solo notas, sin tocar app/" >/dev/null
empujar proto/v761 "$APP"
poner_lectura
correr git
correr camino "$L"
si '[ $RC -eq 0 ] && tiene "ramas proto/v7NN: .*v7.61" && tiene "camino: CAMBIA" && tiene "v7.61: falta -> en-curso"' "camino: v7.61 pasa de falta a en-curso"
si '[ -f "$L/escribir-camino.json" ] && [ "$(pj "$L/escribir-camino.json" "len(d[\"versiones\"])")" = 15 ]' "camino: deja la lista completa (15 versiones) para el batch"
si '[ "$(estados_camino)" = "en-curso en-curso en-curso falta flexible" ]' "camino: v7.60, v7.61 y v7.62 en curso, v7.63 (solo notas) sigue falta, v7.73 flexible"
SAL=""

caso "3. revisar"
entorno rev
mkdir -p "$CLON/docs/tablero/diario"
buen_diario
correr revisar
si '[ $RC -eq 0 ] && tiene "todo bien"' "un diario bueno pasa"
for n in "$M1" "$M2" "$M3" "$M4"; do
  diario_de "# Noche" "El modelo es $n 5.5, esfuerzo xhigh." "Sesión: session_01PRUEBAprueba"
  correr revisar
  si '[ $RC -ne 0 ] && tiene "nombre de modelo"' "revisar falla con un nombre de modelo en el diario ($n)"
done
diario_de "# Noche" "El modelo es $(printf '%s' "$M1" | tr '[:upper:]' '[:lower:]') en minúsculas." "Sesión: session_01PRUEBAprueba"
correr revisar
si '[ $RC -ne 0 ] && tiene "nombre de modelo"' "revisar falla con el nombre en minúsculas"
diario_de "# Noche" "Lo opuesto es fabuloso, y los ${M3}s de Wilmer también." "Sesión: session_01PRUEBAprueba"
correr revisar
si '[ $RC -eq 0 ] && tiene "todo bien"' "revisar no se asusta con palabras que solo se parecen (opuesto, fabuloso)"
diario_de "# Noche" "Modelo claude-x-1 visto." "Sesión: session_01PRUEBAprueba"
correr revisar
si '[ $RC -ne 0 ] && tiene "id de modelo"' "revisar sigue atrapando el id de un modelo"
diario_de "# Noche" "const WEBP=abc" "Sesión: session_01PRUEBAprueba"
correr revisar
si '[ $RC -ne 0 ] && tiene "const WEBP="' "revisar sigue atrapando const WEBP="
{ for i in $(seq 1 30); do echo "línea $i"; done; echo "Sesión: session_01PRUEBAprueba"; } > "$CLON/docs/tablero/diario/$HOY.md"
correr revisar
si '[ $RC -ne 0 ] && tiene "31 líneas"' "revisar falla con un diario de 31 líneas"
{ for i in $(seq 1 29); do echo "línea $i"; done; echo "Sesión: session_01PRUEBAprueba"; } > "$CLON/docs/tablero/diario/$HOY.md"
correr revisar
si '[ $RC -eq 0 ]' "revisar pasa con un diario de 30 líneas"
diario_de "# Noche" "Sin la línea de la sesión."
correr revisar
si '[ $RC -ne 0 ] && tiene "Sesión"' "revisar falla si al diario le falta la línea «Sesión:»"
diario_de "# Noche" "Sesión: session_01x; rm -rf ~"
correr revisar
si '[ $RC -ne 0 ] && tiene "Sesión"' "revisar falla si la línea «Sesión:» está mal escrita"
diario_de "# Noche" "Sesión: desconocida"
correr revisar
si '[ $RC -eq 0 ] && tiene "todo bien"' "«Sesión: desconocida» es una línea válida"
rm -f "$CLON/docs/tablero/diario/$HOY.md"
correr revisar
si '[ $RC -ne 0 ] && tiene "falta el diario"' "revisar falla si no hay diario de hoy"

caso "4. git add como lo dice NOCHE.md"
AGREGAR=$(awk '/^git add /{p=1} /^git commit/{p=0} p' "$MD")
si '[ -n "$AGREGAR" ]' "NOCHE.md trae los git add antes del commit"
SAL=""
entorno sinbase
buen_diario
echo "# toqué ULTIMA" >> "$CLON/docs/tablero/ULTIMA.txt"
echo suelto > "$CLON/suelto.txt"; mkdir -p "$L"; echo x > "$L/x.json"
SAL=$(cd "$CLON" && bash -c "$AGREGAR" 2>&1); RC=$?
si '[ $RC -eq 0 ]' "sin base.json (la primera noche) los git add no abortan"
EN_INDICE=$(git -C "$CLON" diff --cached --name-only | LC_ALL=C sort | paste -sd' ' -)
si '[ "$EN_INDICE" = "docs/tablero/ULTIMA.txt docs/tablero/diario/$HOY.md" ]' "sin base.json solo entran el diario y ULTIMA.txt (entró: $EN_INDICE)"
mkdir -p "$CLON/docs/tablero/kanban"; echo '{}' > "$CLON/docs/tablero/kanban/base.json"
SAL=$(cd "$CLON" && bash -c "$AGREGAR" 2>&1); RC=$?
EN_INDICE=$(git -C "$CLON" diff --cached --name-only | LC_ALL=C sort | paste -sd' ' -)
si '[ $RC -eq 0 ] && [ "$EN_INDICE" = "docs/tablero/ULTIMA.txt docs/tablero/diario/$HOY.md docs/tablero/kanban/base.json" ]' "con base.json entra también, y nada más (suelto.txt y lectura/ quedan fuera)"

caso "5. ultima cuando una bajada falla"
entorno ult
FALLAR_FETCH="proto/t-ui" PATH="$SHIM:$PATH" correr git
si 'tiene "NO BAJÓ proto/t-ui"' "(el git de mentira hace fallar la bajada de proto/t-ui)"
ANTES=$(grep '^proto/t-ui ' "$CLON/docs/tablero/ULTIMA.txt")
buen_diario
correr ultima
DESPUES=$(grep '^proto/t-ui ' "$CLON/docs/tablero/ULTIMA.txt")
si '[ -n "$ANTES" ] && [ "$ANTES" = "$DESPUES" ] && ! tiene "quito proto/t-ui"' "ultima no borra proto/t-ui si su bajada falló, ni dice que ya no existe"
si '! grep -q "^proto/viejo " "$CLON/docs/tablero/ULTIMA.txt" && tiene "quito proto/viejo"' "ultima sí quita lo que origin ya no lista (proto/viejo)"
si 'grep -q "^proto/v760 $(cat "$T/ult/visto-v760")" "$CLON/docs/tablero/ULTIMA.txt"' "ultima deja las ramas que sí bajaron"
entorno ult2
FALLAR_FETCH=TODAS PATH="$SHIM:$PATH" correr git
si 'tiene "No pude mirar ninguna rama"' "(todas las bajadas fallan)"
ANTES=$(cat "$CLON/docs/tablero/ULTIMA.txt")
correr ultima
DESPUES=$(cat "$CLON/docs/tablero/ULTIMA.txt")
si '[ "$ANTES" = "$DESPUES" ] && tiene "no toco ULTIMA.txt"' "si fallan todas las bajadas, ultima no toca ULTIMA.txt y lo dice"

entorno ult3
FALLAR_LS=1 PATH="$SHIM:$PATH" correr git
si 'tiene "AVISO: no pude listar las ramas proto"' "(ls-remote falla: la noche no sabe qué proto/* existen)"
buen_diario
correr ultima
si '[ $RC -eq 0 ] && grep -q "^proto/viejo " "$CLON/docs/tablero/ULTIMA.txt" && ! tiene "quito"' "si no sabe qué ramas existen, ultima no quita ninguna ni dice que ya no existen"

caso "6. La fecha sin tzdata"
entorno fecha
A=$(TZ=CST6 date +%H:%M)
TZDIR=/nonexistent correr inicio
B=$(TZ=CST6 date +%H:%M)
H=$(printf '%s\n' "$SAL" | sed -n 's/.*hora_cr=\([0-9:]*\).*/\1/p')
si '[ -n "$H" ] && { [ "$H" = "$A" ] || [ "$H" = "$B" ]; }' "con una zona que no existe, la hora de Costa Rica sigue siendo UTC-6 (dio $H; CST6 dice $A)"
correr inicio
H=$(printf '%s\n' "$SAL" | sed -n 's/.*hora_cr=\([0-9:]*\).*/\1/p')
si '[ "$H" = "$A" ] || [ "$H" = "$B" ]' "con tzdata también (dio $H)"

caso "7. Archivar la noche anterior: el id sale del diario"
entorno ant
correr anterior
si '[ $RC -eq 0 ] && tiene "^diario_anterior=docs/tablero/diario/2020-01-02.md$" && tiene "^sesion_anterior=session_01NOCHEanteriorPrueba$"' "toma el diario más nuevo que no es de hoy"
printf '# Noche futura\nSesión: session_01FUTURA\n' > "$CLON/docs/tablero/diario/2099-01-01.md"
buen_diario
correr anterior
si '[ $RC -eq 0 ] && tiene "^sesion_anterior=session_01NOCHEanteriorPrueba$" && ! tiene "FUTURA" && ! tiene "PRUEBAprueba"' "ignora el diario de hoy y los de fechas que vienen"
printf '# Noche\nSesión: desconocida\n' > "$CLON/docs/tablero/diario/2020-01-02.md"
correr anterior
si '[ $RC -eq 0 ] && tiene "^sesion_anterior=ninguna" && ! tiene "session_01"' "«Sesión: desconocida»: no hay nada que archivar"
printf '# Noche\nSesión: session_01x; rm -rf ~\n' > "$CLON/docs/tablero/diario/2020-01-02.md"
correr anterior
si '[ $RC -eq 0 ] && tiene "^sesion_anterior=ninguna" && ! tiene "session_01x"' "una línea «Sesión:» rara no se toma como id"
printf '# Noche\nsin la línea\n' > "$CLON/docs/tablero/diario/2020-01-02.md"
correr anterior
si '[ $RC -eq 0 ] && tiene "^sesion_anterior=ninguna"' "un diario sin la línea: no hay nada que archivar"
rm -f "$CLON"/docs/tablero/diario/2020-*.md
correr anterior
si '[ $RC -eq 0 ] && tiene "^diario_anterior=ninguno"' "sin diarios anteriores (la primera noche) no archiva nada"
caso "7b. NOCHE.md: archivar por el id guardado"
SAL=""
si 'grep -q "noche.sh anterior" "$MD" && grep -q "Sesión: session_" "$MD"' "NOCHE.md manda a leer el id con «anterior» y a escribirlo en el diario"
si 'grep -q "session_ids" "$MD"' "set_session_tags lleva session_ids"
si 'grep -q "sin importar mayúsculas" "$MD"' "la búsqueda de los chats App y Diseño no depende de mayúsculas"

caso "8. Los chats de meta/chats se copian de lo leído"
entorno chats
poner_lectura
correr chats "$L" 2 "Homecoming · App · desde el 13 oct"
si '[ $RC -eq 0 ] && tiene "chats: CAMBIA" && [ -f "$L/escribir-chats.json" ]' "chats: un título nuevo deja el archivo para el batch"
si '[ "$(pj "$L/escribir-chats.json" "len(d[\"chats\"])")" = 3 ] && [ "$(pj "$L/escribir-chats.json" "d[\"chats\"][1][\"titulo\"]")" = "Homecoming · App · desde el 13 oct" ]' "tiene los tres chats y el título nuevo en el segundo"
si '[ "$(pj "$L/escribir-chats.json" "d[\"chats\"][0]")" = "$(pj "$L/meta/chats.json" "d[\"chats\"][0]")" ] && [ "$(pj "$L/escribir-chats.json" "d[\"chats\"][2]")" = "$(pj "$L/meta/chats.json" "d[\"chats\"][2]")" ] && [ "$(pj "$L/escribir-chats.json" "d[\"chats\"][1][\"para\"]")" = "La app" ]' "los otros dos y el «para» quedan idénticos a lo leído"
correr chats "$L" 2 "Homecoming · app · desde el 12 oct (noche)"
si '[ $RC -eq 0 ] && tiene "chats: SIN CAMBIOS" && [ ! -e "$L/escribir-chats.json" ]' "el mismo título no cambia nada (y borra el archivo de antes)"
correr chats "$L" 2 "Homecoming · Tablero · noche 12 oct"
si '[ $RC -ne 0 ] && [ ! -e "$L/escribir-chats.json" ]' "no deja poner la noche como un chat"
correr chats "$L" 4 "Homecoming · App"
si '[ $RC -ne 0 ] && [ ! -e "$L/escribir-chats.json" ]' "no deja un número que no es de ningún chat"
correr chats "$L" 2 "Otra cosa"
si '[ $RC -ne 0 ] && [ ! -e "$L/escribir-chats.json" ]' "no deja un título que no es de Homecoming"
caso "8b. NOCHE.md: el batch"
SAL=""
si '! grep -F "doc_id: \"tablero\"" "$MD" | grep -q choque' "el batch de ejemplo no trae el choque fijo en meta/tablero"
si '! grep -q "los tres, completos" "$MD" && grep -q "escribir-chats.json" "$MD"' "NOCHE.md no manda escribir los tres chats a mano"

caso "9. lectura/ no se sube"
entorno ign
mkdir -p "$CLON/docs/tablero/kanban/lectura/meta"; echo '{}' > "$CLON/docs/tablero/kanban/lectura/meta/tablero.json"
SAL=$(git -C "$CLON" status --porcelain 2>&1)
si '! tiene "lectura"' "git status no muestra docs/tablero/kanban/lectura"

caso "9b. base.json no trae nombres ni ids de modelos que escribió una persona"
# Una nota del kanban puede hablar de modelos; «revisar» no deja subirlos, y base.json no se edita a mano: «base» los cambia por [modelo].
entorno bmod
poner_lectura
IDA="clau""de-$(printf '%s' "$M3" | tr '[:upper:]' '[:lower:]')-4-5"; IDB="clau""de-$(printf '%s' "$M1" | tr '[:upper:]' '[:lower:]')-5-5-x"
M4U=$(printf '%s' "$M4" | tr '[:lower:]' '[:upper:]')
mkdir -p "$L/respuestas"
printf '%s\n' "{\"columna\":\"te-toca\",\"chat\":\"App\",\"titulo\":\"Probar $M1 y $M2 hoy\",\"nota\":\"Con $IDA anda; también $M4 sirve, y $M4U.\"}" > "$L/tarjetas/t002.json"
printf '%s\n' "{\"fecha\":\"2026-10-12T21:00:00Z\",\"letra\":\"B\",\"nota\":\"Prefiero $M3 y no $IDB, gracias\",\"extra\":{\"otra\":[\"sin nada\",\"y $M2 aquí\"],\"n\":3}}" > "$L/respuestas/t002.json"
si 'grep -qiE "$PAT" "$L/tarjetas/t002.json" "$L/respuestas/t002.json" && grep -q "claude-[a-z]*-[0-9]" "$L/respuestas/t002.json"' "(la lectura de la prueba sí trae nombres e ids de modelos)"
correr base "$L"
BJ="$CLON/docs/tablero/kanban/base.json"
si '[ $RC -eq 0 ] && tiene "^base.json: 8 nombres de modelo cambiados por \[modelo\] \(la regla no deja subirlos\)$"' "base: avisa cuántos cambió (8: 2 + 3 en la tarjeta, 3 en la respuesta)"
si '! grep -qiE "$PAT" "$BJ" && ! grep -q "claude-[a-z0-9]*-[0-9]" "$BJ" && grep -q "\[modelo\]" "$BJ"' "base.json no trae ningún nombre ni id de modelo y sí trae [modelo]"
si '[ "$(pj "$BJ" "d[\"tarjetas\"][\"t002\"][\"titulo\"]")" = "Probar [modelo] y [modelo] hoy" ] && [ "$(pj "$BJ" "d[\"tarjetas\"][\"t002\"][\"nota\"]")" = "Con [modelo] anda; también [modelo] sirve, y [modelo]." ]' "el resto del texto de la tarjeta queda igual (también con otras mayúsculas)"
si '[ "$(pj "$BJ" "d[\"respuestas\"][\"t002\"][\"nota\"]")" = "Prefiero [modelo] y no [modelo], gracias" ] && [ "$(pj "$BJ" "d[\"respuestas\"][\"t002\"][\"extra\"][\"otra\"][1]")" = "y [modelo] aquí" ] && [ "$(pj "$BJ" "d[\"respuestas\"][\"t002\"][\"extra\"][\"n\"]")" = 3 ] && [ "$(pj "$BJ" "d[\"respuestas\"][\"t002\"][\"letra\"]")" = B ]' "la respuesta también (texto, listas anidadas, y lo que no es texto intacto)"
si '[ "$(pj "$BJ" "d[\"tarjetas\"][\"t001\"][\"titulo\"]")" = "Una pregunta" ]' "una tarjeta sin nombres no cambia"
si '[ "$(pj "$L/tarjetas/t002.json" "d[\"titulo\"]")" = "Probar $M1 y $M2 hoy" ]' "lo leído (lectura/) no se toca: solo la copia"
diario_de "# Noche $HOY" "App: v7.60 en su rama." "Sesión: desconocida"
correr revisar
si '[ $RC -eq 0 ] && tiene "revisar: todo bien"' "revisar dice «todo bien» con el base.json limpio y un diario válido"
correr base "$L"
si '[ $RC -eq 0 ] && tiene "base.json: sin cambios" && tiene "nombres de modelo cambiados"' "base repetida: sin cambios, y el aviso sigue saliendo mientras la lectura traiga nombres"
# sin nombres: base.json queda exactamente como lo armaba «base» antes del arreglo (sin [modelo], sin el aviso)
entorno bsin
poner_lectura
mkdir -p "$L/respuestas"
printf '%s\n' "{\"columna\":\"te-toca\",\"chat\":\"App\",\"titulo\":\"Lo opuesto es fabuloso\",\"nota\":\"Los ${M3}s de Wilmer; claude/tablero y claude-code no son ids; ñandú ¢5 000\"}" > "$L/tarjetas/t002.json"
echo '{"fecha":"2026-10-12T21:00:00Z","letra":"A","nota":"Dale, así"}' > "$L/respuestas/t002.json"
python3 - "$L" "$T/esperado.json" <<'PY'
import glob, json, os, sys
c, d = sys.argv[1:3]
s = {}
for col in ('meta', 'tarjetas', 'respuestas'):
    s[col] = {os.path.basename(f)[:-5]: json.load(open(f, encoding='utf-8')) for f in sorted(glob.glob(os.path.join(c, col, '*.json')))}
open(d, 'w', encoding='utf-8').write(json.dumps(s, ensure_ascii=False, indent=2, sort_keys=True) + '\n')
PY
correr base "$L"
BJ="$CLON/docs/tablero/kanban/base.json"
si '[ $RC -eq 0 ] && ! tiene "nombres de modelo" && cmp -s "$BJ" "$T/esperado.json" && ! grep -q "\[modelo\]" "$BJ"' "una lectura sin nombres de modelo: base.json idéntico a lo de siempre, sin [modelo] ni aviso (palabras parecidas y claude-code quedan)"

caso "10. Sin nombres de modelos"
SAL=$(grep -niE "$PAT" "$MD" "$SH" "$ESTE" "$GI" | grep -v "nombre de modelo")
si '[ -z "$SAL" ]' "ni NOCHE.md, ni noche.sh (salvo la expresión que los busca), ni esta prueba, ni .gitignore nombran un modelo"

echo
echo "$pasan pasan, $fallas fallan"
[ "$fallas" -eq 0 ]
