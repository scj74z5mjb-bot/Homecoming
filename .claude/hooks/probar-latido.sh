#!/usr/bin/env bash
# Prueba del latido de tokens. Usa transcripts falsos en una carpeta temporal y un
# estado aparte: no toca nada del repo ni del estado real.
# Uso: .claude/hooks/probar-latido.sh        (sale con código 1 si algo falla)
# Para ver la prueba fallar: LATIDO_AMARILLO=400000 .claude/hooks/probar-latido.sh
#   (el script lee los umbrales del entorno, así que el caso de 300 mil deja de avisar)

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

# 2. 300 mil: amarillo; el siguiente mensaje, callado
hacer "$TMP/t300.jsonl" 2 295000 5000
avisa "300 mil tokens: aviso amarillo" "$TMP/t300.jsonl" s300 "unos 300 mil tokens"
callado "300 mil, mensaje 2: no se repite" "$TMP/t300.jsonl" s300

# 2b. El amarillo vuelve exactamente al mensaje 21 (cada 20), no antes
repite_ok=1
for i in $(seq 3 20); do
  s=$(correr "$TMP/t300.jsonl" s300); [ -z "$s" ] || { repite_ok=0; mal "amarillo repetido antes de tiempo (mensaje $i)" "$s"; break; }
done
[ $repite_ok -eq 1 ] && ok "amarillo: callado en los mensajes 3 a 20"
avisa "amarillo vuelve en el mensaje 21" "$TMP/t300.jsonl" s300 "300 mil"

# 3. 700 mil: rojo; callado 4 mensajes; vuelve al sexto
hacer "$TMP/t700.jsonl" 2 690000 10000
avisa "700 mil tokens: aviso rojo" "$TMP/t700.jsonl" s700 "ARRANQUE-CHAT-NUEVO.md"
r_ok=1
for i in 2 3 4 5; do
  s=$(correr "$TMP/t700.jsonl" s700); [ -z "$s" ] || { r_ok=0; mal "rojo repetido antes de tiempo (mensaje $i)" "$s"; break; }
done
[ $r_ok -eq 1 ] && ok "rojo: callado en los mensajes 2 a 5"
avisa "rojo vuelve en el mensaje 6 (cada 5)" "$TMP/t700.jsonl" s700 "700 mil"

# 4. Bordes
hacer "$TMP/b1.jsonl" 2 249000 997;  callado "249,999 tokens: callado" "$TMP/b1.jsonl" b1
hacer "$TMP/b2.jsonl" 2 249000 998;  avisa "250,000 tokens: amarillo" "$TMP/b2.jsonl" b2 "250 mil"
hacer "$TMP/b3.jsonl" 2 499000 998;  avisa "500,000 tokens: todavía amarillo" "$TMP/b3.jsonl" b3 "cerrar (ESTADO"
hacer "$TMP/b4.jsonl" 2 499000 999;  avisa "500,001 tokens: rojo" "$TMP/b4.jsonl" b4 "ARRANQUE-CHAT-NUEVO.md"

# 5. Cuenta input + cache_read + cache_creation (no solo uno)
hacer "$TMP/suma.jsonl" 100000 100000 100000
avisa "suma los tres campos (300 mil)" "$TMP/suma.jsonl" suma "unos 300 mil"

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

# 9. Velocidad: bajo 1 segundo con un transcript de unos 60 MB
{ for i in $(seq 1 3000); do printf '{"type":"user","message":{"content":"%s"}}\n' "$(head -c 20000 /dev/zero | tr '\0' 'x')"; done
  printf '{"type":"assistant","message":{"usage":{"input_tokens":2,"cache_read_input_tokens":300000,"cache_creation_input_tokens":0}}}\n'; } > "$TMP/grande.jsonl"
inicio=$(date +%s%N)
s=$(correr "$TMP/grande.jsonl" grande)
fin=$(date +%s%N); ms=$(( (fin - inicio) / 1000000 ))
if [ "$ms" -lt 1000 ] && printf '%s' "$s" | grep -q "300 mil"; then ok "transcript de $(du -m "$TMP/grande.jsonl" | cut -f1) MB: ${ms} ms y avisa"; else mal "velocidad o aviso con transcript grande" "${ms} ms: $s"; fi

echo
if [ $fallas -eq 0 ]; then echo "Todas pasan ($pruebas)."; exit 0; else echo "$fallas de $pruebas FALLAN."; exit 1; fi
