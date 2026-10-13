#!/bin/bash
# Prueba de avisos.sh con remotos de mentira: no toca el repo real ni la red.
# Uso: bash .claude/hooks/probar-avisos.sh [ruta-del-hook]   (sin argumento prueba el hook del repo)
# Sale con 0 si todo pasa. PARAR=1 corta en la primera falla.
# MUTANTES=1: además corre la prueba contra copias del hook rotas a propósito, una por cosa que el hook tiene que
# hacer; cada copia tiene que fallar. Al final dice «fallas con mutantes: 0» si todo pasa y se atrapan todas.
# Tarda unos 15 s sola y unos 6 minutos con mutantes.
set -u
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1   # sin la configuración del contenedor (push.negotiate imprimía «fatal»)
export GIT_AUTHOR_NAME=p GIT_AUTHOR_EMAIL=p@p GIT_COMMITTER_NAME=p GIT_COMMITTER_EMAIL=p@p GIT_TERMINAL_PROMPT=0
unset CLAUDE_PROJECT_DIR AVISOS_RAMA AVISOS_ORIGEN AVISOS_SIN_FETCH AVISOS_CADA AVISOS_TOPE AVISOS_ESTADO
AQUI="$(cd "$(dirname "$0")" && pwd)"; PRUEBA="$AQUI/$(basename "$0")"   # la prueba hace cd: $0 solo no sirve después
HOOK="${1:-$AQUI/avisos.sh}"
case "$HOOK" in /*) ;; *) HOOK="$PWD/$HOOK" ;; esac
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
fallas=0
ok()  { echo "PASA  $1"; }
mal() { echo "FALLA $1"; fallas=$((fallas+1)); [ "${PARAR:-0}" = "1" ] && exit 1; }
si()  { if eval "$1"; then ok "$2"; else mal "$2"; fi; }   # si 'condición' 'nombre del caso'

APP=claude/dreamy-faraday-wt46rh; DIS=claude/investigacion-finerd; TAB=claude/tablero
# Un remoto de mentira con su semilla (desde donde se escribe en las ramas).
nuevo_origen() {
  O="$1/origen.git"; S="$1/semilla"
  git -c init.defaultBranch=base init -q --bare "$O"
  git -c init.defaultBranch=base init -q "$S"
  git -C "$S" commit -q --allow-empty -m base
  BASE=$(git -C "$S" rev-parse HEAD)
}
# poner RAMA ARCHIVO TEXTO: escribe el archivo en esa rama de la semilla, commit y push.
poner() {
  ( cd "$S" && { git checkout -q "$1" 2>/dev/null || git checkout -q -b "$1" "$BASE"; } && mkdir -p "$(dirname "$2")" \
    && printf '%s\n' "$3" > "$2" && git add -A && git commit -q -m "$1 $2" && git push -q -f "$O" "$1" ) >/dev/null 2>&1
}
# agregar RAMA LÍNEA: agrega una línea a docs/avisos.md de esa rama, commit y push.
agregar() {
  ( cd "$S" && git checkout -q "$1" && printf '%s\n' "$2" >> docs/avisos.md && git commit -qam + && git push -q -f "$O" "$1" ) >/dev/null 2>&1
}
# copiar RAMA RUTA ARCHIVO: pone una copia exacta del archivo en esa rama.
copiar() {
  ( cd "$S" && git checkout -q "$1" && mkdir -p "$(dirname "$2")" && cp "$3" "$2" && git add -A && git commit -q -m copia \
    && git push -q -f "$O" "$1" ) >/dev/null 2>&1
}
# correr RAMA [EVENTO]: corre el hook en la carpeta actual como lo corre Claude Code (el JSON por la entrada).
correr() { printf '{"hook_event_name":"%s"}' "${2:-SessionStart}" | CLAUDE_PROJECT_DIR="$PWD" AVISOS_RAMA="$1" bash "$HOOK"; }
# sin PROGRAMA: carpeta para PATH con los programas que usa el hook, menos ese. Si el hook empieza a usar
# otro programa, los casos con «sin» fallan: hay que agregarlo a la lista.
sin() {
  local d="$T/sin-$1" f
  if [ ! -d "$d" ]; then
    mkdir -p "$d"
    for f in bash git jq timeout date cat mktemp rm find sleep sed grep tr sort; do
      [ "$f" = "$1" ] || ln -s "$(command -v "$f")" "$d/$f"
    done
  fi
  echo "$d"
}
utf8_bien() { if command -v iconv >/dev/null 2>&1; then printf '%s' "$1" | iconv -f UTF-8 -t UTF-8 >/dev/null 2>&1; else echo "(no hay iconv)"; return 1; fi; }
mil() { local i s=""; for i in $(seq 1 "$2"); do s="$s$1"; done; printf '%s' "$s"; }   # mil TEXTO VECES
# a_tiempo SEG comando...: corta el comando a los SEG segundos (con timeout, o con un reloj propio si no está).
a_tiempo() {
  local s=$1 p w; shift
  if command -v timeout >/dev/null 2>&1; then timeout "$s" "$@"; return; fi
  "$@" & p=$!; ( sleep "$s"; kill "$p" ) >/dev/null 2>&1 & w=$!; wait "$p"; local rc=$?; kill "$w" 2>/dev/null; return $rc
}

# ---------- Escenario principal: un clon completo de App ----------
nuevo_origen "$T/a"
poner $TAB docs/avisos.md "# Avisos del chat Tablero para los otros chats

Ejemplo: \`- T099 · 2026-10-12 · para: App · No es un aviso: está en un párrafo.\`

- T001 · 2026-10-12 · para: App · Primero para App.
- T002 · 2026-10-12 · para: Diseño · Solo para Diseño.
- T003 · 2026-10-12 · para: Todos · Para todos.
- T004 · 2026-10-12 · para: App · Ya no vale. · cerrado
- T005 · 2026-10-12 · para: App y Diseño · Para los dos, con · un punto en medio.
- T006 · 2026-10-12 · para: App, Diseño · Con coma: le llega a los dos.
- T007 · 2026-10-12 · Para: app/diseno. · Mayúsculas, barra, sin tilde y punto.
   * t008 · 2026-10-12 · para: todos · Con sangría, asterisco y minúscula.
- T1000 · 2026-10-12 · para: App · Código de cuatro cifras.
- T009 · 2026-10-12 · para: App · Cerrado con espacios al final. · cerrado"$'  \t '"
- T010 · 2026-10-12 · para: App · Lo cerrado del paso 3 sigue abierto: este sí sale.
- T011 · 2026-10-12 · para: App · Cerrado con mayúscula y punto. · Cerrado.
- T050 · 2026-10-12 · App · Sin «para:».
- T051 · 2026-10-12 · para: Wilmer · A nadie que se conozca.
- T052 2026-10-12 para: App texto sin separadores
- T53 · 2026-10-12 · para: App · Código de dos cifras."
poner $DIS docs/avisos.md "- D001 · 2026-10-12 · para: Tablero · De Diseño a Tablero."
poner $APP docs/avisos.md "- A001 · 2026-10-12 · para: Tablero · De App a Tablero."
git clone -q "$O" "$T/app" 2>/dev/null; cd "$T/app"; git checkout -q $APP

s=$(correr $APP); rc=$?
si '[ $rc -eq 0 ]' "1 sale con 0"
si 'grep -q "T001" <<<"$s"' "2 App ve lo que es para App"
si '! grep -q "T002" <<<"$s"' "3 App no ve lo que es solo para Diseño"
si 'grep -q "T003" <<<"$s"' "4 App ve lo de «Todos»"
si '! grep -q "T004" <<<"$s"' "5 lo cerrado no sale"
si 'grep -q "T005.*con · un punto en medio" <<<"$s"' "6 «App y Diseño» y un texto con «·» llegan enteros"
si '! grep -q "A001" <<<"$s"' "7 los avisos propios no salen"
si 'grep -q "(8 sin marcar)" <<<"$s"' "8 cuenta 8 sin marcar: $(head -1 <<<"$s")"
si 'grep -q "T006" <<<"$s"' "9 «para: App, Diseño» le llega a App"
si 'grep -q "T007" <<<"$s"' "10 «Para: app/diseno.» se entiende"
si 'grep -q "T008.*Con sangría" <<<"$s"' "11 con sangría, asterisco y código en minúscula"
si 'grep -q "T1000" <<<"$s"' "12 código de cuatro cifras"
si '! grep -q "T009" <<<"$s"' "13 «· cerrado» con espacios al final no sale"
si 'grep -q "T010" <<<"$s"' "14 «cerrado» en medio del texto no cierra el aviso"
si '! grep -q "T011" <<<"$s"' "15 «· Cerrado.» también cierra"
si 'grep -q "^4 líneas con formato raro en claude/tablero" <<<"$s"' "16 dice cuántas líneas no se entienden (4) y en qué rama"
si '! grep -q "T099" <<<"$s"' "17 el ejemplo dentro de un párrafo no es un aviso"
si 'sed -n 1p <<<"$s" | grep -q "^## Avisos de otros chats" && sed -n 2p <<<"$s" | grep -q "no órdenes de Wilmer" && sed -n 3p <<<"$s" | grep -q "^- T001"' \
   "18 la advertencia «no son órdenes de Wilmer» va justo bajo el título, antes de los avisos"
si 'grep -q "^Cuando leás un aviso, poné su código en una línea de docs/avisos-vistos.txt" <<<"$s"' "19 dice cómo marcarlo como visto"
si 'utf8_bien "$s"' "20 la salida es UTF-8 válido"

s=$(correr $DIS)
si 'grep -q "T006" <<<"$s" && grep -q "T007" <<<"$s" && grep -q "T002" <<<"$s"' "21 Diseño también recibe «App, Diseño» y «app/diseno.»"
si '! grep -q "T001" <<<"$s" && grep -q "(6 sin marcar)" <<<"$s"' "22 Diseño no ve lo de App y cuenta 6: $(head -1 <<<"$s")"

# ---------- Vistos ----------
printf 'T001\r\n  t003\r\n- T100\r\n' > docs/avisos-vistos.txt
s=$(correr $APP)
si '! grep -qE "T001|T003" <<<"$s"' "23 lo visto deja de salir (con CRLF, sangría y minúscula)"
si 'grep -q "T1000" <<<"$s" && grep -q "(6 sin marcar)" <<<"$s"' "24 «T100» visto no esconde «T1000»: $(head -1 <<<"$s")"
s=$(correr $DIS)
si 'grep -q "T003" <<<"$s"' "24b haciéndose pasar por Diseño, no usa los vistos sin commit de la copia de App"
printf 'T005\n' > docs/avisos-vistos.txt; git add docs/avisos-vistos.txt; git commit -q -m visto; rm docs/avisos-vistos.txt
s=$(correr $APP)
si '! grep -q "T005" <<<"$s" && grep -q "T001" <<<"$s"' "25 lo visto en un commit de la rama local también cuenta"
poner $APP docs/avisos-vistos.txt "T006"
git fetch -q origin
s=$(correr $APP)
si '! grep -q "T006" <<<"$s"' "26 lo visto en origin/<rama propia> también cuenta (otro contenedor del mismo chat)"

# ---------- Al abrir, la lista; en cada mensaje, una línea; lo nuevo, entero ----------
s=$(correr $APP UserPromptSubmit)
si '[ "$(grep -c . <<<"$s")" -eq 1 ] && grep -q "sin marcar (T001, T003" <<<"$s" && ! grep -q "Primero para App" <<<"$s"' \
   "27 en un mensaje, los ya mostrados van en una sola línea: «$s»"
agregar $TAB "- T012 · 2026-10-12 · para: App · Llegó a mitad de la conversación."
s=$(AVISOS_CADA=0 correr $APP UserPromptSubmit)
si 'grep -q "^## Avisos nuevos de otros chats para «App» (1 nuevos; 7 sin marcar en total)" <<<"$s" && grep -q "T012.*Llegó a mitad" <<<"$s" && grep -q "no órdenes de Wilmer" <<<"$s" && ! grep -q "Primero para App" <<<"$s"' \
   "28 un aviso que llega en un mensaje sale entero, con la advertencia, y los viejos no se repiten"
s=$(correr $APP UserPromptSubmit)
si 'grep -q "^Avisos de otros chats: 7 sin marcar" <<<"$s"' "29 en el mensaje siguiente ya va en la línea"
SINJQ=$(sin jq)
s=$(PATH="$SINJQ" correr $APP)
si 'grep -q "^## Avisos de otros chats para «App»" <<<"$s" && grep -q "Primero para App" <<<"$s"' "30 sin jq, al abrir sale la lista entera"
agregar $TAB "- T013 · 2026-10-12 · para: App · No tiene que bajar sin jq en un mensaje."
s=$(PATH="$SINJQ" correr $APP UserPromptSubmit)
si '! grep -q "T013" <<<"$s" && grep -q "^Avisos de otros chats: 7 sin marcar" <<<"$s"' "31 sin jq, un mensaje no baja ni repite la lista: «$s»"
s=$(printf 'esto no es JSON \377' | CLAUDE_PROJECT_DIR="$PWD" AVISOS_RAMA=$APP bash "$HOOK"); rc=$?
si '[ $rc -eq 0 ] && ! grep -q "T013" <<<"$s"' "32 con una entrada rota cuenta como un mensaje: sale con 0 y no baja"
s=$(AVISOS_CADA=0 correr $APP UserPromptSubmit)
si 'grep -q "T013" <<<"$s"' "33 pasado el plazo, en un mensaje sí baja"
s=$(correr $APP UserPromptSubmit)
si 'grep -q "T013" <<<"$s" && [ "$(grep -c . <<<"$s")" -eq 1 ]' "34 en cada mensaje no baja más de una vez cada 5 minutos (el sello)"
si '[ "$(git rev-parse --is-shallow-repository)" = "false" ]' "35 en un clon completo el hook no lo vuelve superficial"

# ---------- El largo: entero, cortado sin romper letras, y el tope total ----------
printf 'T001\nT003\nT007\nT008\nT1000\nT010\nT012\nT013\n' > docs/avisos-vistos.txt
agregar $TAB "- T020 · 2026-10-12 · para: App · Largo: $(mil a 600) FIN-ENTERO"
agregar $TAB "- T021 · 2026-10-12 · para: App · Muy largo: $(mil b 2000) FIN-CORTADO"
agregar $TAB "- T022 · 2026-10-12 · para: App · $(mil € 400)"
agregar $TAB "- T023 · 2026-10-12 · para: App · x$(mil € 400)"
agregar $TAB "- T024 · 2026-10-12 · para: App · xx$(mil € 400)"
agregar $TAB "- T025 · 2026-10-12 · para: App · Antes"$'\r'"después"$'\033'"[2Jfin."
s=$(correr $APP)
si 'grep -q "T020.*FIN-ENTERO" <<<"$s"' "36 un aviso de 650 bytes llega entero"
si '! grep -q "FIN-CORTADO" <<<"$s" && grep -q "T021.* … (cortado; entero: git show origin/claude/tablero:docs/avisos.md)" <<<"$s"' \
   "37 uno más largo dice que se cortó y cómo leerlo entero"
si 'utf8_bien "$s"' "38 el corte no parte un carácter (UTF-8 válido con «€» en tres posiciones)"
c=$(grep "^- T021" <<<"$s"); c=${c%% … (cortado*}
si '[ "$(printf "%s" "$c" | wc -c | tr -d " ")" = 700 ]' "38b corta en el último carácter entero, no antes: $(printf "%s" "$c" | wc -c | tr -d " ") bytes de 700"
si '! grep -q $'"'"'\r'"'"' <<<"$s" && ! grep -q $'"'"'\033'"'"' <<<"$s" && grep -q "T025.*Antesdespués" <<<"$s"' "39 sin retornos de carro ni escapes de terminal"
agregar $TAB "- T026 · 2026-10-12 · para: App · Largo y cerrado: $(mil c 3000) · cerrado "
agregar $TAB "- T027 · 2026-10-12 · para: App · Un mega: $(head -c 1000000 /dev/zero | tr '\0' m) FIN-MEGA"
t0=$SECONDS; s=$(printf '{"hook_event_name":"SessionStart"}' | CLAUDE_PROJECT_DIR="$PWD" AVISOS_RAMA=$APP a_tiempo 10 bash "$HOOK"); dt=$((SECONDS - t0))
si '[ $dt -le 5 ] && grep -q "^- T027 (2026-10-12, de Tablero): Un mega: mmm.* … (cortado" <<<"$s"' "39b una línea de un mega sale cortada y no traba el hook (tardó $dt s)"
si '! grep -q "T026" <<<"$s"' "39c un aviso largo también se cierra con «· cerrado» al final"
printf 'T001\nT003\nT007\nT008\nT1000\nT010\nT012\nT013\nT027\n' > docs/avisos-vistos.txt
for i in 30 31 32 33; do agregar $TAB "- T0$i · 2026-10-12 · para: App · Uno de muchos ($i)."; done
s=$(correr $APP)
si 'grep -q "^- … y 2 más, que salen en los próximos mensajes" <<<"$s" && ! grep -q "T033" <<<"$s"' "40 con más de 8, muestra 8 y dice cuántos faltan"
s=$(correr $APP UserPromptSubmit)
si 'grep -q "(2 nuevos; 10 sin marcar en total)" <<<"$s" && grep -q "T032" <<<"$s" && grep -q "T033" <<<"$s" && ! grep -q "T020" <<<"$s"' "41 los que faltaban salen enteros en el mensaje siguiente"
printf 'T001\nT003\nT007\nT008\nT1000\nT010\nT012\nT013\nT020\nT021\nT022\nT023\nT024\nT025\nT027\nT030\nT031\nT032\nT033\n' > docs/avisos-vistos.txt

# ---------- Bajar ----------
agregar $TAB "- T040 · 2026-10-12 · para: App · Llegó al abrir."
s=$(correr $APP)
si 'grep -q "T040" <<<"$s"' "42 al abrir siempre baja"
antes=$(git rev-parse "origin/$APP")
poner $APP docs/otro.txt "un commit nuevo en la rama propia"
correr $APP >/dev/null
si '[ "$(git rev-parse "origin/$APP")" = "$antes" ]' "43 no baja la rama propia"
rm -f "$(git rev-parse --git-dir)/avisos-ultimo-fetch"
s=$(AVISOS_ORIGEN=noexiste correr $APP); rc=$?
si '[ $rc -eq 0 ] && [ ! -e "$(git rev-parse --git-dir)/avisos-ultimo-fetch" ] && [ -s "$(git rev-parse --git-dir)/avisos-fallo-fetch" ]' \
   "44 sin remoto: sale con 0, no escribe el sello y anota la falla"
agregar $TAB "- T041 · 2026-10-12 · para: App · Llegó aunque no hay timeout."
s=$(PATH="$(sin timeout)" correr $APP)
si 'grep -q "T041" <<<"$s"' "45 sin el comando timeout igual baja"
agregar $TAB "- T042 · 2026-10-12 · para: App · Llegó aunque otro fetch tenía el candado."
cand="$(git rev-parse --git-dir)/refs/remotes/origin/$TAB.lock"; mkdir -p "$(dirname "$cand")"; : > "$cand"
( sleep 0.7; rm -f "$cand" ) &
s=$(correr $APP); wait
si 'grep -q "T042" <<<"$s"' "46 si otro fetch tiene el candado de la referencia, espera y reintenta una vez"
pk="$(git rev-parse --git-dir)/objects/pack"
: > "$pk/tmp_pack_viejo"; touch -t 202001010000 "$pk/tmp_pack_viejo"; : > "$pk/tmp_pack_nuevo"
correr $APP >/dev/null
si '[ ! -e "$pk/tmp_pack_viejo" ] && [ -e "$pk/tmp_pack_nuevo" ]' "47 borra restos de fetch cortados de hace más de 15 minutos, no los recientes"
rm -f "$pk/tmp_pack_nuevo"

# ---------- Los avisos propios ----------
printf -- '- A002 · 2026-10-12 · para: Tablero · Escrito y sin push.\n' >> docs/avisos.md
s=$(correr $APP UserPromptSubmit)
si 'grep -q "^Tus avisos: 1 de docs/avisos.md todavía no le llegan a nadie. Falta commit y push a claude/dreamy-faraday-wt46rh." <<<"$s"' \
   "48 avisa que un aviso propio no llega sin commit y push"
s=$(correr $DIS UserPromptSubmit)
si '! grep -q "Tus avisos" <<<"$s"' "48b haciéndose pasar por otro chat (AVISOS_RAMA), no cuenta como suyos los avisos de esta copia"
git add docs/avisos.md; git commit -q -m A002; git push -q -f origin HEAD:$APP 2>/dev/null
s=$(correr $APP UserPromptSubmit)
si '! grep -q "Tus avisos" <<<"$s"' "49 después del push ya no avisa"
s=$(correr $TAB)
si 'grep -q "A002" <<<"$s" && grep -q "D001" <<<"$s" && ! grep -q "T0" <<<"$s"' "50 Tablero ve lo de App y de Diseño, no lo suyo"
printf -- '- A3 · 2026-10-12 · para: Tablero · Código de una cifra.\n' >> docs/avisos.md
s=$(correr $APP UserPromptSubmit)
si 'grep -q "^Tus avisos: 1 línea con formato raro en docs/avisos.md" <<<"$s"' "51 avisa de una línea propia con formato raro"
git checkout -q docs/avisos.md

# ---------- La copia del hook ----------
poner $TAB .claude/hooks/avisos.sh "# otra versión"
s=$(correr $APP)
si 'grep -q "^Tu .claude/hooks/avisos.sh no es igual al de claude/tablero" <<<"$s"' "52 dice si esta copia del hook no es la del tablero"
copiar $TAB .claude/hooks/avisos.sh "$HOOK"
s=$(correr $APP)
si '! grep -q "no es igual" <<<"$s"' "53 con la misma copia no dice nada"

# ---------- Comprobar la instalación, otras ramas ----------
git show origin/$TAB:docs/avisos.md | sed -E 's/^[[:space:]]*[-*][[:space:]]*//' | grep -oE '^[Tt][0-9]+' > docs/avisos-vistos.txt
s=$(AVISOS_ESTADO=1 AVISOS_SIN_FETCH=1 correr $APP UserPromptSubmit)
si '[ "$(grep -c . <<<"$s")" -eq 1 ] && grep -q "^Buzón de avisos: chat «App» (rama claude/dreamy-faraday-wt46rh). claude/tablero: 29 avisos; claude/investigacion-finerd: 1 avisos; para «App» sin marcar: 0; último fetch bueno: hace [0-9]* s.$" <<<"$s"' \
   "54 AVISOS_ESTADO=1 dice qué leyó aunque no haya avisos: «$s»"
correr $APP UserPromptSubmit >/dev/null
si 'grep -q "^UserPromptSubmit 20" "$(git rev-parse --git-dir)/avisos-ultima-vez"' "55 anota cuándo corrió, para comprobar que Claude Code lo llama"
agregar $TAB "- T060 · 2026-10-12 · para: App · Para App desde proto."
s=$(correr proto/v760)
si 'grep -q "T060" <<<"$s"' "56 desde proto/* también es App"
s=$(correr feature/otra); rc=$?
si '[ $rc -eq 0 ] && [ -z "$s" ]' "57 rama ajena: nada y 0"

# ---------- Clon superficial de una sola rama ----------
nuevo_origen "$T/b"
poner $TAB docs/avisos.md "- T001 · 2026-10-12 · para: App · Aviso en el clon superficial."
agregar $TAB "- T002 · 2026-10-12 · para: Diseño · Segundo commit del tablero."
poner $APP docs/avisos.md "- A001 · 2026-10-12 · para: Tablero · Uno."
for i in 2 3 4 5; do agregar $APP "- A00$i · 2026-10-12 · para: Tablero · Commit $i."; done
# Diseño apunta a un commit del historial de App (como cuando una rama sale de otra que no se movió).
git -C "$S" push -q -f "$O" "$APP~2:refs/heads/$DIS" 2>/dev/null
git clone -q --depth 4 --single-branch -b $APP "file://$O" "$T/sup" 2>/dev/null; cd "$T/sup"
n0=$(git rev-list --count HEAD)
s=$(correr $APP)
si 'grep -q "Aviso en el clon superficial" <<<"$s"' "58 clon de una sola rama: crea origin/<rama> y muestra el aviso"
si '[ "$(git rev-list --count HEAD)" = "$n0" ] && [ "$n0" = 4 ]' "59 no acorta el historial propio aunque otra rama apunte a un commit suyo ($n0 → $(git rev-list --count HEAD))"
si '[ "$(git rev-parse origin/$DIS)" = "$(git rev-parse HEAD~2)" ]' "60 esa otra rama queda al día sin bajar nada"
si '[ "$(git rev-list --count origin/$TAB 2>/dev/null)" = 1 ]' "61 en un clon superficial baja solo el último commit (--depth=1)"

# ---------- Servidor que no contesta ----------
git config protocol.ext.allow always
git remote add colgado 'ext::sleep 8'
gdir=$(git rev-parse --git-dir); rm -f "$gdir/avisos-ultimo-fetch" "$gdir/avisos-fallo-fetch"
t0=$SECONDS; s=$(AVISOS_ORIGEN=colgado AVISOS_TOPE=2 correr $APP); rc=$?; dt=$((SECONDS - t0))
si '[ $rc -eq 0 ] && [ $dt -le 4 ] && [ ! -e "$gdir/avisos-ultimo-fetch" ]' "62 servidor que no contesta: corta a los 2 s y no escribe el sello (tardó $dt s)"
t0=$SECONDS; AVISOS_ORIGEN=colgado AVISOS_TOPE=2 correr $APP UserPromptSubmit >/dev/null; dt=$((SECONDS - t0))
si '[ $dt -le 1 ]' "63 después de una falla, el mensaje siguiente no reintenta (tardó $dt s)"
rm -f "$gdir/avisos-fallo-fetch"
t0=$SECONDS; s=$(PATH="$(sin timeout)" AVISOS_ORIGEN=colgado AVISOS_TOPE=2 correr $APP); rc=$?; dt=$((SECONDS - t0))
si '[ $rc -eq 0 ] && [ $dt -le 4 ]' "64 sin el comando timeout también corta a tiempo (tardó $dt s)"

# ---------- El peor caso: la salida no pasa del tope de Claude Code ----------
nuevo_origen "$T/c"
txt=$(mil ñ 1500)
t="# Peor caso"; for i in $(seq 10 29); do t="$t
- T0$i · $(mil 2026 50) · para: App · $txt"; done
for i in $(seq 1 30); do t="$t
- T9 · roto $i"; done
poner $TAB docs/avisos.md "$t"
poner $TAB .claude/hooks/avisos.sh "# otra versión"
t=""; for i in $(seq 10 29); do t="$t- D0$i · 2026-10-12 · para: Todos · $txt
"; done; for i in $(seq 1 30); do t="$t- D9 · roto $i
"; done
poner $DIS docs/avisos.md "$t"
poner $APP docs/avisos.md "- A001 · 2026-10-12 · para: Tablero · Uno."
git clone -q "$O" "$T/grande" 2>/dev/null; cd "$T/grande"; git checkout -q $APP
for i in 2 3 4; do printf -- '- A00%s · 2026-10-12 · para: Tablero · Sin push.\n- A%s · roto\n' "$i" "$i" >> docs/avisos.md; done
s=$(AVISOS_ESTADO=1 correr $APP); b=$(printf '%s' "$s" | wc -c | tr -d ' ')
si '[ "$b" -le 10000 ] && grep -q "^30 líneas con formato raro en claude/tablero" <<<"$s" && grep -q "cortado" <<<"$s" && grep -q "no es igual" <<<"$s" && grep -q "^Buzón" <<<"$s"' \
   "65 el peor caso (40 avisos largos, 60 líneas rotas, todo junto) no pasa de 10000 bytes: $b"
s=$(AVISOS_ESTADO=1 correr $APP UserPromptSubmit); b=$(printf '%s' "$s" | wc -c | tr -d ' ')
si '[ "$b" -le 10000 ] && grep -q "(32 nuevos; 40 sin marcar en total)" <<<"$s" && grep -q "^- … y 24 más" <<<"$s"' "66 tampoco en un mensaje: $b bytes"
si 'utf8_bien "$s"' "67 y sigue siendo UTF-8 válido"

# ---------- Si la bajada falla, el chat se entera ----------
nuevo_origen "$T/d"
poner $TAB docs/avisos.md "- T001 · 2026-10-12 · para: App · Uno de Tablero."
poner $DIS docs/avisos.md "- D001 · 2026-10-12 · para: App · Uno de Diseño."
poner $APP docs/avisos.md "- A001 · 2026-10-12 · para: Tablero · Uno de App."
git clone -q "$O" "$T/d/app" 2>/dev/null; cd "$T/d/app"; git checkout -q $APP
gd=$(git rev-parse --git-dir); sello="$gd/avisos-ultimo-fetch"
hace() { echo $(( $(date +%s) - $1 )) > "$sello"; }   # hace SEG: el último fetch bueno fue hace SEG segundos
s=$(correr $APP)
si '! grep -qE "No pude|no está bajada" <<<"$s" && grep -q "T001" <<<"$s"' "68 con la bajada bien no dice nada de fallas"
git remote set-url origin "$T/d/no-existe.git"   # de aquí en adelante, bajar falla
hace 120; s=$(correr $APP); rc=$?
si '[ $rc -eq 0 ] && ! grep -q "No pude" <<<"$s" && grep -q "T001" <<<"$s"' "69 una falla con el último fetch bueno de hace 2 min: callado, y sigue mostrando lo bajado"
hace 1700; s=$(correr $APP)
si '! grep -q "No pude" <<<"$s"' "70 hace 28 min todavía no avisa (el tope es 30)"
hace 2700; s=$(correr $APP); rc=$?
si '[ $rc -eq 0 ] && grep -qx "No pude actualizar los avisos de claude/tablero desde hace 45 min." <<<"$s" && grep -qx "No pude actualizar los avisos de claude/investigacion-finerd desde hace 45 min." <<<"$s" && ! grep -q "dreamy" <<<"$s"' \
   "71 con el último fetch bueno de hace 45 min, una línea por cada otra rama (no la propia)"
hace 1900; s=$(correr $APP)
si 'grep -q "desde hace 31 min" <<<"$s"' "72 hace 31 min ya avisa"
s=$(correr $APP UserPromptSubmit)
si 'grep -qx "No pude actualizar los avisos de claude/tablero desde hace 31 min." <<<"$s" && grep -q "^Avisos de otros chats: 2 sin marcar" <<<"$s"' "73 en un mensaje también avisa, además de la línea de los avisos"
s=$(correr $TAB)
si 'grep -qx "No pude actualizar los avisos de claude/dreamy-faraday-wt46rh desde hace 31 min." <<<"$s" && ! grep -q "de claude/tablero" <<<"$s"' "74 Tablero lo dice de las ramas de App y Diseño, no de la suya"
rm -f "$sello"; s=$(correr $APP)
si 'grep -qx "No pude actualizar los avisos de claude/tablero: no hay ningún fetch bueno anotado." <<<"$s"' "75 sin ningún fetch bueno anotado, lo dice"
git update-ref -d refs/remotes/origin/claude/investigacion-finerd; hace 120; s=$(correr $APP)
si 'grep -q "^claude/investigacion-finerd no está bajada" <<<"$s" && ! grep -q "No pude actualizar los avisos de claude/investigacion-finerd" <<<"$s" && ! grep -q "No pude actualizar los avisos de claude/tablero" <<<"$s"' \
   "76 una rama que nunca se bajó dice «no está bajada» (aunque el último fetch bueno sea reciente)"
git remote set-url origin "$O"; s=$(correr $APP)
si '! grep -qE "No pude|no está bajada" <<<"$s" && grep -q "D001" <<<"$s" && [ "$(git rev-parse -q --verify refs/remotes/origin/claude/investigacion-finerd)" = "$(git -C "$S" rev-parse $DIS)" ]' \
   "77 al volver la red baja, y las líneas de falla dejan de salir"

# ---------- «para:» que no se entiende ----------
# una LECTOR LÍNEAS: Diseño deja LÍNEAS como su docs/avisos.md y el hook corre como LECTOR; la salida queda en $s.
una() { poner $DIS docs/avisos.md "$2"; s=$(correr "$1"); }
una $APP '- D002 · 2026-10-12 · para: Diseño (no App) · Paréntesis y no.'
si '! grep -q "Paréntesis y no" <<<"$s" && grep -q "^1 línea con formato raro en claude/investigacion-finerd (D002):" <<<"$s"' "78 «para: Diseño (no App)» no le llega a App y se avisa como formato raro"
una $TAB '- D003 · 2026-10-12 · para: Todos menos Tablero · Menos.'; s1=$s; s2=$(correr $APP)
si '! grep -q "Menos\." <<<"$s1" && ! grep -q "Menos\." <<<"$s2" && grep -q "^1 línea con formato raro en claude/investigacion-finerd (D003):" <<<"$s1"' "79 «Todos menos Tablero» no le llega a Tablero ni a nadie, y se avisa"
malos=""
for p in 'App, no Tablero' 'Todos sin Tablero' 'Todos excepto Tablero' 'Todos salvo App' 'NO App' 'Todos MENOS Tablero' 'Diseño y Tablero (menos App)' 'Todos. No App'; do
  una $APP "- D004 · 2026-10-12 · para: $p · Excluye."
  s1=$s; s2=$(correr $TAB)
  if grep -q "Excluye" <<<"$s1$s2" || ! grep -q "^1 línea con formato raro en claude/investigacion-finerd (D004):" <<<"$s1"; then malos="$malos «$p»"; fi
done
si '[ -z "$malos" ]' "80 «no», «sin», «excepto», «salvo», «menos» y «(» en «para:» dan formato raro y no le llegan a nadie:$malos"
una $APP '- D006 · 2026-10-12 · para: App · Con (paréntesis), un no y un menos en el texto, sin problema.'
si 'grep -q "D006.*Con (paréntesis), un no y un menos" <<<"$s" && ! grep -q "formato raro" <<<"$s"' "81 «(», «no» y «menos» en el texto (no en «para:») no molestan"
una $APP '- **D007** · 2026-10-12 · para: App · Con negritas.'
si '! grep -q "Con negritas" <<<"$s" && grep -q "^1 línea con formato raro en claude/investigacion-finerd (D007):" <<<"$s"' "82 una línea con «para:» y el código entre negritas no se pierde en silencio: se avisa con su código"
una $APP 'D-008 · 2026-10-12 · para: App · Guion en el código.'
si '! grep -q "Guion" <<<"$s" && grep -q "^1 línea con formato raro en claude/investigacion-finerd (D008):" <<<"$s"' "83 «D-008» (sin viñeta) también se avisa, con su código"
una $APP '- · 2026-10-12 · para: App · Sin código.'
si 'grep -q "^1 línea con formato raro en claude/investigacion-finerd (sin código):" <<<"$s"' "84 sin código, dice «sin código»"
una $APP 'Ejemplo: `- D099 · 2026-10-12 · para: App · No es un aviso: está en un párrafo.`
- Una viñeta cualquiera, sin nada de avisos.
# Título · con puntos'
si '! grep -q "formato raro" <<<"$s" && ! grep -q "D099" <<<"$s"' "85 un ejemplo dentro de un párrafo y una viñeta sin «para:» no son líneas rotas"
t=""; for i in 1 2 3 4 5 6 7; do t="$t- **D01$i** · 2026-10-12 · para: App · Roto $i.
"; done
una $APP "$t"
si 'grep -q "^7 líneas con formato raro en claude/investigacion-finerd (D011, D012, D013, D014, D015 y 2 más):" <<<"$s"' "86 con muchas líneas rotas, nombra las primeras 5 y cuenta las demás: $(grep 'formato raro' <<<"$s" | cut -c1-120)"
una $APP '- D020 · 2026-10-12 · para: App y Diseño · Un aviso bueno.'
si 'grep -q "D020" <<<"$s" && ! grep -q "formato raro" <<<"$s"' "87 un aviso bueno sigue llegando, sin avisos de líneas rotas"
printf -- '- **A010** · 2026-10-12 · para: Tablero · Con negritas.\n' >> docs/avisos.md
s=$(correr $APP UserPromptSubmit)
si 'grep -q "^Tus avisos: 1 línea con formato raro en docs/avisos.md (A010):" <<<"$s"' "88 una línea propia ilegible con «para:» también se avisa, con su código"
git checkout -q docs/avisos.md
si 'utf8_bien "$s"' "89 y sigue siendo UTF-8 válido"

# ---------- HEAD separado (contenedor nuevo de la nube): sin AVISOS_RAMA, el hook deduce la rama sin red ----------
suelto() { printf '{"hook_event_name":"%s"}' "${1:-SessionStart}" | CLAUDE_PROJECT_DIR="$PWD" bash "$HOOK"; }   # sin AVISOS_RAMA
SUELTA="Avisos: la rama está suelta (HEAD separado) y no sé de qué chat sos. Corré git checkout <tu rama> o poné AVISOS_RAMA."
nuevo_origen "$T/e"
poner $TAB docs/avisos.md "- T001 · 2026-10-12 · para: App · De Tablero a App."
poner $APP docs/avisos.md "- A001 · 2026-10-12 · para: Tablero · De App a Tablero."
poner $DIS docs/avisos.md "- D001 · 2026-10-12 · para: App y Tablero · De Diseño a los dos."
agregar $TAB "- T002 · 2026-10-12 · para: App · Segundo de Tablero."
git clone -q "$O" "$T/e/clon" 2>/dev/null; cd "$T/e/clon"; gd=$(git rev-parse --git-dir)
git checkout -q --detach "origin/$TAB"
con=$(correr $TAB)
rm -f "$gd/avisos-ultima-vez"; s=$(suelto); rc=$?
si '[ $rc -eq 0 ] && [ -n "$s" ] && [ "$s" = "$con" ] && grep -q "A001" <<<"$s" && grep -q "D001" <<<"$s" && ! grep -q "T001" <<<"$s" && ! grep -q "suelta" <<<"$s"' \
   "90 HEAD separado en el mismo commit que origin/claude/tablero: avisos de Tablero, igual que con la rama puesta"
si 'grep -q "^SessionStart 20" "$gd/avisos-ultima-vez"' "91 y escribe avisos-ultima-vez"
s=$(suelto UserPromptSubmit)
si 'grep -q "^Avisos de otros chats: 2 sin marcar" <<<"$s" && ! grep -q "suelta" <<<"$s"' "91b en un mensaje también: la línea de los ya mostrados, sin aviso de rama suelta"
git checkout -q --detach "origin/$TAB~1"
rm -f "$gd/avisos-ultima-vez"; s=$(suelto); rc=$?
si '[ $rc -eq 0 ] && grep -q "A001" <<<"$s" && grep -q "D001" <<<"$s" && ! grep -q "T001" <<<"$s" && ! grep -q "suelta" <<<"$s" && [ -s "$gd/avisos-ultima-vez" ]' \
   "92 HEAD separado en un commit que solo contiene una rama (ancestro): toma esa rama"
git checkout -q --detach "origin/$APP"
s=$(suelto)
si 'grep -q "T001" <<<"$s" && grep -q "D001" <<<"$s" && ! grep -q "A001" <<<"$s" && ! grep -q "suelta" <<<"$s"' "92b exacto en App: ve lo de Tablero y Diseño para App, no lo suyo"
git checkout -q --detach "origin/$TAB"; git commit -q --allow-empty -m "commit de nadie"
rm -f "$gd/avisos-ultima-vez"; s=$(suelto); rc=$?
si '[ $rc -eq 0 ] && grep -qxF "$SUELTA" <<<"$s" && [ "$(grep -c . <<<"$s")" -eq 1 ] && ! grep -qE "[TAD]00[0-9]" <<<"$s"' \
   "93 HEAD separado en un commit que no es de ninguna rama: sale con 0, dice que la rama está suelta y no muestra avisos de nadie"
si 'grep -q "^SessionStart 20" "$gd/avisos-ultima-vez"' "94 y escribe avisos-ultima-vez igual"
git checkout -q --detach "$BASE"
s=$(suelto); rc=$?
si '[ $rc -eq 0 ] && grep -qxF "$SUELTA" <<<"$s" && ! grep -qE "[TAD]00[0-9]" <<<"$s"' "94b un commit que contienen las tres ramas: no adivina"
git checkout -q --detach "origin/$TAB"
s=$(correr $APP); rc=$?
si '[ $rc -eq 0 ] && grep -q "T001" <<<"$s" && grep -q "D001" <<<"$s" && ! grep -q "A001" <<<"$s" && ! grep -q "suelta" <<<"$s"' \
   "95 con AVISOS_RAMA puesto y HEAD separado en el commit de Tablero, gana AVISOS_RAMA (es App)"
s=$(correr feature/otra); rc=$?
si '[ $rc -eq 0 ] && [ -z "$s" ]' "95b y AVISOS_RAMA de una rama ajena con HEAD separado: nada y 0, sin aviso de rama suelta"

echo "fallas: $fallas"
if [ "${MUTANTES:-0}" = "1" ] && [ "$#" -eq 0 ]; then
  echo "== mutantes (cada uno tiene que fallar)"
  m=0
  while IFS= read -r mut; do
    case "$mut" in ''|'#'*) continue ;; esac
    sed "$mut" "$HOOK" > "$T/mutante.sh"
    if cmp -s "$HOOK" "$T/mutante.sh"; then echo "MUTANTE SIN CAMBIO: $mut"; m=$((m+1)); continue; fi
    if ! bash -n "$T/mutante.sh" 2>/dev/null; then echo "MUTANTE CON ERROR DE SINTAXIS: $mut"; m=$((m+1)); continue; fi
    MUTANTES=0 PARAR=1 bash "$PRUEBA" "$T/mutante.sh" >"$T/salida" 2>&1
    caso=$(grep -m1 '^FALLA' "$T/salida" | sed 's/^FALLA //' | cut -d: -f1)   # hasta el primer «:», sin partir letras
    # Atrapado es solo con un caso que falla: si la prueba se cae por otra cosa, no cuenta.
    if [ -z "$caso" ]; then echo "MUTANTE VIVO: $mut"; m=$((m+1)); else echo "atrapado por «$caso»: $mut"; fi
  done <<'MUTANTES'
# Los tres del principio: no mira lo visto, no mira a quién va, no ve lo cerrado.
s/case $'\\n'"$vistos"$'\\n' in \*$'\\n'"$cod"$'\\n'\*) continue ;; esac/true/
s/case "$dest" in \*" $yo "\*|\*" Todos "\*) ;; \*) continue ;; esac/true/
s/cerrado|cerrada|cerrado.|cerrada.) cerrado=1/nunca) cerrado=1/
# La revisión del 12 oct: sin advertencia, sin la línea de marcar, sin tope, tope viejo, sin tr, «cerrado» en cualquier parte,
# baja la rama propia, no lee lo visto en origin/<propia>, sin timeout.
/no órdenes de Wilmer/d
s/^marcar=".*"$/marcar=""/
s/if \[ ${#s} -le 700 \]/if true/
s/700/400/g
s/ | tr -d '\\000-\\010\\013-\\037\\177'//
s/case "${texto##\* · }" in cerrado|/case "$texto" in *cerrado*|/
s/\[ "$b" = "$propia" \] || otras=/otras=/
s|"$ORIGEN/$propia:docs/avisos-vistos.txt"|"$ORIGEN/$propia:docs/nada.txt"|
s/then timeout "$s" "$@"; return; fi/then "$@"; return; fi/
# Lo nuevo: corte UTF-8, aviso de corte, sin jq, refspec, --depth, historial propio, sello, espera tras falla, reintento,
# restos de fetch, reloj propio sin timeout, parser tolerante, líneas raras, una línea por mensaje, lo nuevo entero,
# avisos propios, copia del hook.
s/\[ $k -lt $necesita \] \&\& s=/true \&\& s=/
s/if \[ ${#l} -gt 1200 \]; then/if false; then/
s/case "$cola" in \*·\*) cola=/case "$cola" in nada) cola=/
s/ … (cortado; entero: git show $ORIGEN\/$2:docs\/avisos.md)//
s/\[ "$evento" = "SessionStart" \] || evento=UserPromptSubmit/[ -n "$evento" ] || evento=SessionStart/
s/falta="$falta +refs\/heads\/$b:refs\/remotes\/$ORIGEN\/$b"/falta="$falta $b"/
s/\] \&\& prof="--depth=1"/] || prof="--depth=1"/
s/\] \&\& prof="--depth=1"/] \&\& prof=""/
s/if git cat-file -e "$sha^{commit}" 2>\/dev\/null; then/if false; then/
s/if bajar; then echo "$ahora" > "$sello"; rm -f "$fallo"; else/if bajar || true; then echo "$ahora" > "$sello"; rm -f "$fallo"; else/
s/ultimo=$antes; \[ "$ult_fallo" -gt "$ultimo" \] \&\& ultimo=$ult_fallo/ultimo=$antes/
s/\[ "$intento" -eq 1 \] \&\& sleep 1/break/
s/-mmin +15 -exec rm -f {} +/-mmin +15 -print/
s/if command -v timeout >\/dev\/null 2>\&1; then timeout "$s" "$@"; return; fi/timeout "$s" "$@"; return/
s/( sleep "$s"; kill "$p" )/( sleep 0 )/
s/^shopt -s nocasematch$/shopt -u nocasematch/
s/d=${d\/\/\[,\\\/+;.\&:)!\]\/ }/d=${d\/\/,\/ }/
s/\[ ${#cod} -ge 4 \] \&\& \[ ${#cod} -le 7 \] || return/[ ${#cod} -eq 4 ] || return/
s/l=${l#"${l%%\[!\[:space:\]\]\*}"}                                            # sin sangría/true/
s/raros="$raros$q con formato raro/raros="$raros/
s/elif \[ $n -gt 0 \]; then/elif false; then/
s/\[ "$evento" = "SessionStart" \] || mostrados=/mostrados=/
s/case $'\\n'"$mostrados"$'\\n' in \*$'\\n'"$cod"$'\\n'\*) continue ;; esac/true/
s/sin_push=$((sin_push+1))/true/
s/raro) propio_raro=$((propio_raro+1));/raro) true;/
s/\[ "$ref" != "$mio" \]/false/
s/^mia=0; \[ "$(chat_de "$cabeza")" = "$letra" \] \&\& mia=1$/mia=1/
s/{ \[ $mia -eq 1 \] \&\& cat docs/{ cat docs/
# Si la bajada falla el chat se entera (tope de 30 min, sin fetch anotado, rama no bajada, la línea sale) y «para:» raro
# («(», «no», «menos»…, línea ilegible con su código, tope de 5 códigos).
s/elif \[ "$edad" -gt 1800 \]/elif [ "$edad" -gt 999999 ]/
s/elif \[ "$edad" -gt 1800 \]/elif [ "$edad" -gt 60 ]/
s/edad=$(( $(date +%s) - ult ))/edad=0/
s/if \[ "$edad" = nunca \]; then viejas=/if false; then viejas=/
/viejas="$viejas$b no está bajada/d
s/printf '%s' "$viejas"/true/
s/case "$d" in \*"("\*) return ;; esac/true/
s/no|menos|sin|excepto|salvo) return ;;/nunca) return ;;/
s/no|menos|sin|excepto|salvo) return ;;/no|menos) return ;;/
s/if \[ $bullet -eq 1 \] || \[\[ $l =~ $RE_INICIO \]\]; then/if [[ $l =~ $RE_INICIO ]]; then/
s/if \[ $bullet -eq 1 \] || \[\[ $l =~ $RE_INICIO \]\]; then/if [ $bullet -eq 1 ]; then/
s/if \[ $bullet -eq 1 \] || \[\[ $l =~ $RE_INICIO \]\]; then/if true; then/
s/if \[\[ $l =~ $RE_CODIGO \]\]; then/if false; then/
s/\[ $r -gt 5 \] \&\& rcods=/true \&\& rcods=/
s/\[ $r -le 5 \] \&\& { c1=/true \&\& { c1=/
s/^if \[ $mia -eq 1 \] \&\& \[ -f docs\/avisos.md \]; then$/if [ -f docs\/avisos.md ]; then/
MUTANTES
  fallas=$((fallas + m))
  echo "fallas con mutantes: $fallas"
fi
[ $fallas -eq 0 ]
