#!/usr/bin/env bash
# Prueba del latido de tokens. Usa transcripts falsos en una carpeta temporal y un
# estado aparte: no toca nada del repo ni del estado real.
# Uso: .claude/hooks/probar-latido.sh        (sale con código 1 si algo falla)
# Para ver la prueba fallar: LATIDO_AMARILLO=290000 .claude/hooks/probar-latido.sh
#   (el script lee los umbrales del entorno, así que el caso de 280 mil deja de avisar)

AQUI=$(cd "$(dirname "$0")" && pwd)
LATIDO="$AQUI/latido-tokens.sh"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
export LATIDO_ESTADO_DIR="$TMP/estado"
fallas=0; pruebas=0

ok()   { pruebas=$((pruebas+1)); printf '  ok     %s\n' "$1"; }
mal()  { pruebas=$((pruebas+1)); fallas=$((fallas+1)); printf '  FALLA  %s\n         %s\n' "$1" "$2"; }

# Transcript falso: una línea de usuario, una de asistente con los tokens dados.
# $1 archivo, $2 input, $3 cache_read, $4 cache_creation
hacer() {
  {
    echo '{"type":"user","message":{"role":"user","content":"hola"}}'
    echo '{"type":"queue-operation","operation":"enqueue"}'
    printf '{"type":"assistant","isSidechain":false,"message":{"role":"assistant","usage":{"input_tokens":%s,"cache_read_input_tokens":%s,"cache_creation_input_tokens":%s,"output_tokens":50}}}\n' "$2" "$3" "$4"
    echo '{"type":"system","subtype":"x"}'
  } > "$1"
}
# Corre el latido una vez. $1 archivo, $2 sesión
correr() { printf '{"session_id":"%s","transcript_path":"%s"}' "$2" "$1" | "$LATIDO"; }

# ¿Callado? (sin salida y código 0)
callado() { # $1 nombre, $2 archivo, $3 sesión
  local s; s=$(correr "$2" "$3"); local c=$?
  if [ $c -eq 0 ] && [ -z "$s" ]; then ok "$1"; else mal "$1" "esperaba callado, salió código $c y: $s"; fi
}
# ¿Avisa con ese texto? (JSON válido, systemMessage con el texto, una sola línea corta)
avisa() { # $1 nombre, $2 archivo, $3 sesión, $4 texto que debe contener
  local s c; s=$(correr "$2" "$3"); c=$?
  local msg; msg=$(printf '%s' "$s" | jq -r '.systemMessage // empty' 2>/dev/null)
  local ctx; ctx=$(printf '%s' "$s" | jq -r '.hookSpecificOutput.additionalContext // empty' 2>/dev/null)
  local ev; ev=$(printf '%s' "$s" | jq -r '.hookSpecificOutput.hookEventName // empty' 2>/dev/null)
  if [ $c -ne 0 ]; then mal "$1" "código $c"
  elif [ -z "$msg" ]; then mal "$1" "esperaba aviso con «$4» y salió callado o sin JSON válido: $s"
  elif [ "$ev" != "UserPromptSubmit" ] || [ -z "$ctx" ]; then mal "$1" "falta hookEventName o additionalContext: $s"
  elif [ "${#msg}" -gt 300 ]; then mal "$1" "aviso demasiado largo (${#msg})"
  elif ! printf '%s' "$msg" | grep -qF -- "$4"; then mal "$1" "el aviso no dice «$4»: $msg"
  else ok "$1"; fi
}

echo "Latido de tokens: pruebas"

# 1. Menos de 250 mil: callado
hacer "$TMP/t100.jsonl" 2 90000 10000
callado "100 mil tokens: callado" "$TMP/t100.jsonl" s100

# 2. 280 mil: amarillo (bajo el rojo de 300 mil); el siguiente mensaje, callado
hacer "$TMP/t280.jsonl" 2 275000 4998
avisa "280 mil tokens: aviso amarillo" "$TMP/t280.jsonl" s280 "unos 280 mil"
callado "280 mil, mensaje 2: no se repite" "$TMP/t280.jsonl" s280

# 2b. El amarillo vuelve exactamente al mensaje 21 (cada 20), no antes
repite_ok=1
for i in $(seq 3 20); do
  s=$(correr "$TMP/t280.jsonl" s280); [ -z "$s" ] || { repite_ok=0; mal "amarillo repetido antes de tiempo (mensaje $i)" "$s"; break; }
done
[ $repite_ok -eq 1 ] && ok "amarillo: callado en los mensajes 3 a 20"
avisa "amarillo vuelve en el mensaje 21" "$TMP/t280.jsonl" s280 "280 mil"

# 3. 700 mil: rojo; desde 12 oct sale en cada mensaje (CADA_ROJO=1) hasta que el chat se traspasa
hacer "$TMP/t700.jsonl" 2 690000 10000
avisa "700 mil tokens: aviso rojo" "$TMP/t700.jsonl" s700 "ARRANQUE-CHAT-NUEVO.md"
avisa "rojo, mensaje 2: vuelve a avisar" "$TMP/t700.jsonl" s700 "700 mil"
avisa "rojo, mensaje 3: vuelve a avisar" "$TMP/t700.jsonl" s700 "700 mil"
# 3b. La perilla CADA_ROJO sigue funcionando (con 5: callado 4 mensajes, vuelve al sexto)
export LATIDO_CADA_ROJO=5
r_ok=1
avisa "CADA_ROJO=5: aviso en el mensaje 1" "$TMP/t700.jsonl" s700b "700 mil"
for i in 2 3 4 5; do
  s=$(correr "$TMP/t700.jsonl" s700b); [ -z "$s" ] || { r_ok=0; mal "CADA_ROJO=5: repetido antes de tiempo (mensaje $i)" "$s"; break; }
done
[ $r_ok -eq 1 ] && ok "CADA_ROJO=5: callado en los mensajes 2 a 5"
avisa "CADA_ROJO=5: vuelve en el mensaje 6" "$TMP/t700.jsonl" s700b "700 mil"
unset LATIDO_CADA_ROJO

# 4. Bordes
hacer "$TMP/b1.jsonl" 2 249000 997;  callado "249,999 tokens: callado" "$TMP/b1.jsonl" b1
hacer "$TMP/b2.jsonl" 2 249000 998;  avisa "250,000 tokens: amarillo" "$TMP/b2.jsonl" b2 "250 mil"
hacer "$TMP/b3.jsonl" 2 299000 998;  avisa "300,000 tokens: todavía amarillo" "$TMP/b3.jsonl" b3 "cerrar (ESTADO"
hacer "$TMP/b4.jsonl" 2 299000 999;  avisa "300,001 tokens: rojo" "$TMP/b4.jsonl" b4 "ARRANQUE-CHAT-NUEVO.md"

# 5. Cuenta input + cache_read + cache_creation (no solo uno)
hacer "$TMP/suma.jsonl" 90000 90000 90000
avisa "suma los tres campos (270 mil)" "$TMP/suma.jsonl" suma "unos 270 mil"

# 6. Gana el ÚLTIMO mensaje del asistente: antes 700 mil, ahora 100 mil
{ hacer "$TMP/viejo.jsonl" 2 690000 10000
  printf '{"type":"assistant","isSidechain":false,"message":{"usage":{"input_tokens":2,"cache_read_input_tokens":99998,"cache_creation_input_tokens":0}}}\n'; } > "$TMP/ultimo.jsonl"
callado "gana el último mensaje (antes 700 mil, ahora 100 mil)" "$TMP/ultimo.jsonl" ultimo

# 7. Un subagente (isSidechain) con muchos tokens no cuenta
{ hacer "$TMP/lado.jsonl" 2 90000 10000
  printf '{"type":"assistant","isSidechain":true,"message":{"usage":{"input_tokens":2,"cache_read_input_tokens":900000,"cache_creation_input_tokens":0}}}\n'; } > "$TMP/lado2.jsonl"
callado "ignora mensajes de subagentes" "$TMP/lado2.jsonl" lado

# 8. Fallas: sin archivo, vacío, basura, sin usage, sin transcript_path, entrada vacía
callado "sin archivo: callado" "$TMP/no-existe.jsonl" noex
: > "$TMP/vacio.jsonl";               callado "archivo vacío: callado" "$TMP/vacio.jsonl" vacio
printf 'esto no es json\n{rota\n' > "$TMP/basura.jsonl"; callado "líneas rotas: callado" "$TMP/basura.jsonl" basura
printf '{"type":"assistant","message":{"role":"assistant"}}\n' > "$TMP/sinusage.jsonl"; callado "sin campo usage: callado" "$TMP/sinusage.jsonl" sinusage
printf '{"type":"assistant","message":{"usage":{"output_tokens":5}}}\n' > "$TMP/solo-out.jsonl"; callado "usage sin campos de entrada: callado" "$TMP/solo-out.jsonl" soloout
s=$(printf '{"session_id":"x"}' | "$LATIDO"); c=$?
[ $c -eq 0 ] && [ -z "$s" ] && ok "sin transcript_path: callado" || mal "sin transcript_path" "código $c: $s"
s=$(printf '' | "$LATIDO"); c=$?
[ $c -eq 0 ] && [ -z "$s" ] && ok "entrada vacía: callado" || mal "entrada vacía" "código $c: $s"
s=$(printf 'no json' | "$LATIDO"); c=$?
[ $c -eq 0 ] && [ -z "$s" ] && ok "entrada que no es JSON: callado" || mal "entrada no JSON" "código $c: $s"

# 10. Pase automático (hook Stop): pasados 300 mil, al terminar la respuesta obliga a abrir el chat nuevo
# $1 archivo, $2 sesión, $3 stop_hook_active (true/false), $4 background_tasks (JSON, opcional)
parar() {
  printf '{"session_id":"%s","transcript_path":"%s","hook_event_name":"Stop","stop_hook_active":%s,"background_tasks":%s}' \
    "$2" "$1" "$3" "${4:-[]}" | "$LATIDO"
}
# ¿Bloquea? (JSON con decision=block y un reason que contiene todos los textos dados)
bloquea() { # $1 nombre, $2 archivo, $3 sesión, $4 stop_hook_active, resto: textos que debe tener el reason
  local nombre=$1 arch=$2 ses=$3 act=$4; shift 4
  local s c; s=$(parar "$arch" "$ses" "$act"); c=$?
  local dec; dec=$(printf '%s' "$s" | jq -r '.decision // empty' 2>/dev/null)
  local rz;  rz=$(printf '%s' "$s" | jq -r '.reason // empty' 2>/dev/null)
  if [ $c -ne 0 ]; then mal "$nombre" "código $c"; return; fi
  if [ "$dec" != "block" ] || [ -z "$rz" ]; then mal "$nombre" "esperaba decision=block con reason y salió: $s"; return; fi
  local t; for t in "$@"; do
    printf '%s' "$rz" | grep -qF -- "$t" || { mal "$nombre" "el reason no dice «$t»: $rz"; return; }
  done
  ok "$nombre"
}
# ¿Deja parar? (sin salida y código 0)
deja() { # $1 nombre, $2 archivo, $3 sesión, $4 stop_hook_active, $5 background_tasks (opcional)
  local s c; s=$(parar "$2" "$3" "$4" "$5"); c=$?
  if [ $c -eq 0 ] && [ -z "$s" ]; then ok "$1"; else mal "$1" "esperaba que dejara parar y salió código $c: $s"; fi
}

MARCA() { echo "$LATIDO_ESTADO_DIR/$1.traspasado"; }

bloquea "Stop con 700 mil: bloquea y manda el Pase automático" "$TMP/t700.jsonl" p1 false \
  "Pase automático" "ARRANQUE-CHAT-NUEVO.md" "create_session" "700 mil" "handoff" "auditoría" "lo pesado y complejo" "listo para copiar" "$(MARCA p1)"
deja "Stop con 700 mil y stop_hook_active=true: deja parar (sin bucle)" "$TMP/t700.jsonl" p2 true
deja "Stop con 100 mil: deja parar" "$TMP/t100.jsonl" p3 false
deja "Stop con 280 mil (amarillo): deja parar" "$TMP/t280.jsonl" p4 false
deja "Stop con 300,000 exactos: deja parar" "$TMP/b3.jsonl" p5 false
bloquea "Stop con 300,001: bloquea" "$TMP/b4.jsonl" p6 false "Pase automático"
deja "Stop con un workflow o tarea en segundo plano corriendo: no corta, deja parar" "$TMP/t700.jsonl" p7 false '[{"id":"t1","type":"workflow","status":"running"}]'
deja "Stop con una tarea en segundo plano de cualquier estado (pending): deja parar" "$TMP/t700.jsonl" p7b false '[{"id":"t1","status":"pending"}]'
deja "Stop con una tarea en segundo plano sin estado: deja parar" "$TMP/t700.jsonl" p7c false '[{"id":"t1"}]'
bloquea "Stop con lista de tareas en segundo plano vacía: bloquea" "$TMP/t700.jsonl" p8 false "Pase automático"
deja "Stop sin archivo de conversación: deja parar" "$TMP/no-existe.jsonl" p9 false
deja "Stop con archivo roto: deja parar" "$TMP/basura.jsonl" p10 false

# 10b. Stop no cuenta mensajes (solo los cuenta el aviso de cada mensaje de Wilmer)
correr "$TMP/t280.jsonl" p11 >/dev/null     # mensaje 1 (amarillo)
n_antes=$(cut -d' ' -f1 "$LATIDO_ESTADO_DIR/p11")
parar "$TMP/t280.jsonl" p11 false >/dev/null; parar "$TMP/t280.jsonl" p11 false >/dev/null
n_despues=$(cut -d' ' -f1 "$LATIDO_ESTADO_DIR/p11")
[ "$n_antes" = "$n_despues" ] && ok "Stop no suma al conteo de mensajes ($n_antes = $n_despues)" || mal "Stop suma al conteo" "antes $n_antes, después $n_despues"

# 10c. Con la marca de «ya traspasado»: Stop calla y cada mensaje recuerda seguir en el chat nuevo
echo "session_NUEVA123" > "$(MARCA q1)"
deja "Stop con el chat ya traspasado: deja parar" "$TMP/t700.jsonl" q1 false
s=$(correr "$TMP/t700.jsonl" q1); c=$?
msg=$(printf '%s' "$s" | jq -r '.systemMessage // empty' 2>/dev/null); ctx=$(printf '%s' "$s" | jq -r '.hookSpecificOutput.additionalContext // empty' 2>/dev/null)
if [ $c -eq 0 ] && printf '%s' "$msg" | grep -qF "session_NUEVA123" && printf '%s' "$ctx" | grep -qF "No sigas trabajando" && ! printf '%s' "$ctx" | grep -qF "Pase automático de"; then
  ok "chat traspasado: cada mensaje manda a Wilmer al chat nuevo (y no pide otro pase)"
else mal "aviso de chat traspasado" "código $c, msg=$msg ctx=$ctx"; fi
# La marca de otra sesión no silencia a esta
echo "otra" > "$(MARCA q2)"
bloquea "la marca de otra sesión no silencia a esta" "$TMP/t700.jsonl" q3 false "Pase automático"
# Por debajo de 300 mil la marca no cambia nada (el aviso amarillo sigue siendo el amarillo)
echo "x" > "$(MARCA q4)"
avisa "con marca pero 280 mil: sigue siendo el amarillo" "$TMP/t280.jsonl" q4 "unos 280 mil"

# 10e. El comando del aviso se ejecuta de verdad, y después todo calla
cmd_de() { jq -r .reason | grep -o 'printf "%s\\n" "<id del chat nuevo>" > .* ; (5)' | sed 's/ ; (5)$//; s/<id del chat nuevo>/session_NUEVO01/'; }
cmd=$(parar "$TMP/t700.jsonl" e1 false | cmd_de)
if [ -n "$cmd" ] && bash -c "$cmd" 2>/dev/null && [ "$(cat "$LATIDO_ESTADO_DIR/e1.traspasado" 2>/dev/null)" = "session_NUEVO01" ]; then
  ok "el comando del aviso crea la marca con el id"
else mal "el comando del aviso" "no creó la marca: cmd=[$cmd]"; fi
deja "después de correr el comando: Stop calla" "$TMP/t700.jsonl" e1 false
s=$(correr "$TMP/t700.jsonl" e1); printf '%s' "$s" | jq -r .systemMessage 2>/dev/null | grep -qF "session_NUEVO01" && ok "después del comando: el mensaje de Wilmer lo manda a session_NUEVO01" || mal "mensaje tras el comando" "$s"
# Con espacios en la carpeta del estado (sin comillas rotas)
(
  export LATIDO_ESTADO_DIR="$TMP/con espacios/estado"
  cmd=$(parar "$TMP/t700.jsonl" e2 false | cmd_de)
  mkdir -p "$LATIDO_ESTADO_DIR"
  if [ -n "$cmd" ] && bash -c "$cmd" 2>/dev/null && [ -e "$LATIDO_ESTADO_DIR/e2.traspasado" ]; then echo "SI"; else echo "NO: $cmd"; fi
) > "$TMP/esp.txt"
grep -q '^SI' "$TMP/esp.txt" && ok "el comando funciona con espacios en la carpeta del estado" || mal "carpeta con espacios" "$(cat "$TMP/esp.txt")"
# Un session_id hostil no ejecuta nada ni se sale de la carpeta
for raro in '$(touch '"$TMP"'/PWNED)";x' '../../etc/passwd' 'ñandú 💥'; do
  s=$(printf '{"session_id":%s,"transcript_path":"%s","hook_event_name":"Stop"}' "$(jq -Rn --arg x "$raro" '$x')" "$TMP/t700.jsonl" | "$LATIDO")
  c=$(printf '%s' "$s" | jq -r .reason | grep -o 'printf "%s\\n" "<id del chat nuevo>" > .* ; (5)' | sed 's/ ; (5)$//')
  [ -n "$c" ] && bash -c "$c" 2>/dev/null
done
[ ! -e "$TMP/PWNED" ] && [ -z "$(find "$TMP" -maxdepth 1 -name 'passwd*' 2>/dev/null)" ] && ok "session_id hostil: no ejecuta nada ni se sale de la carpeta" || mal "session_id hostil" "se creó un archivo fuera de lugar"

# 10f. Si la marca se perdió (reinicio del contenedor) pero Claude sí corrió el comando, el hook lo ve en la conversación
rm -f "$LATIDO_ESTADO_DIR/f1.traspasado"
{ hacer "$TMP/conv-f1.jsonl" 2 690000 10000
  printf '{"type":"assistant","isSidechain":false,"message":{"role":"assistant","content":[{"type":"tool_use","name":"Bash","input":{"command":"printf \\"%%s\\\\n\\" \\"session_Z\\" > %s/f1.traspasado"}}],"usage":{"input_tokens":2,"cache_read_input_tokens":690000,"cache_creation_input_tokens":10000}}}\n' "$LATIDO_ESTADO_DIR"; } > "$TMP/conv-f1b.jsonl"
deja "marca perdida pero el comando está en la conversación: Stop calla" "$TMP/conv-f1b.jsonl" f1 false
# La misma ruta nombrada solo por el hook (mensaje de usuario o texto del asistente) NO cuenta como traspaso
{ hacer "$TMP/conv-f2.jsonl" 2 690000 10000
  printf '{"type":"user","message":{"role":"user","content":"Stop hook feedback: ... > %s/f2.traspasado"}}\n' "$LATIDO_ESTADO_DIR"
  printf '{"type":"assistant","isSidechain":false,"message":{"role":"assistant","content":[{"type":"text","text":"voy a marcar %s/f2.traspasado"}],"usage":{"input_tokens":2,"cache_read_input_tokens":690000,"cache_creation_input_tokens":10000}}}\n' "$LATIDO_ESTADO_DIR"; } > "$TMP/conv-f2b.jsonl"
bloquea "la ruta solo en un mensaje de usuario o en texto del asistente no cuenta: bloquea" "$TMP/conv-f2b.jsonl" f2 false "Pase automático"

# 10g. El tope que dice el aviso es el umbral real (en la prueba en vivo decía «500 mil» con el umbral en 1); se prueba con 400 mil, distinto del de fábrica
s=$(LATIDO_ROJO=400000 parar "$TMP/t700.jsonl" g1 false | jq -r .reason)
printf '%s' "$s" | grep -qF "el tope es 400 mil" && ok "el aviso del Stop dice el umbral real" || mal "tope del aviso" "$s"
s=$(LATIDO_ROJO=400000 correr "$TMP/t700.jsonl" g2 | jq -r .systemMessage)
printf '%s' "$s" | grep -qF "pasó de 400 mil" && ok "el aviso de cada mensaje dice el umbral real" || mal "tope del aviso rojo" "$s"

# 10d. El Stop está registrado en la configuración (si no, todo lo anterior no sirve de nada)
CONF="$AQUI/../settings.json"
if jq -e '.hooks.Stop[0].hooks[0].command | test("latido-tokens\\.sh")' "$CONF" >/dev/null 2>&1; then ok "settings.json registra el hook Stop con latido-tokens.sh"; else mal "settings.json sin el hook Stop" "falta .hooks.Stop apuntando a latido-tokens.sh"; fi
if jq -e '.hooks.UserPromptSubmit[0].hooks[0].command | test("latido-tokens\\.sh")' "$CONF" >/dev/null 2>&1; then ok "settings.json sigue registrando UserPromptSubmit"; else mal "settings.json sin UserPromptSubmit" "se perdió el registro"; fi

# 9. Velocidad: bajo 1 segundo con un transcript de unos 60 MB
{ for i in $(seq 1 3000); do printf '{"type":"user","message":{"content":"%s"}}\n' "$(head -c 20000 /dev/zero | tr '\0' 'x')"; done
  printf '{"type":"assistant","message":{"usage":{"input_tokens":2,"cache_read_input_tokens":280000,"cache_creation_input_tokens":0}}}\n'; } > "$TMP/grande.jsonl"
inicio=$(date +%s%N)
s=$(correr "$TMP/grande.jsonl" grande)
fin=$(date +%s%N); ms=$(( (fin - inicio) / 1000000 ))
if [ "$ms" -lt 1000 ] && printf '%s' "$s" | grep -q "280 mil"; then ok "transcript de $(du -m "$TMP/grande.jsonl" | cut -f1) MB: ${ms} ms y avisa"; else mal "velocidad o aviso con transcript grande" "${ms} ms: $s"; fi

echo
if [ $fallas -eq 0 ]; then echo "Todas pasan ($pruebas)."; exit 0; else echo "$fallas de $pruebas FALLAN."; exit 1; fi
