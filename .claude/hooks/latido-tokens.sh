#!/usr/bin/env bash
# Latido de tokens (UserPromptSubmit). No llama a ningún modelo: solo lee el final
# del archivo de la conversación, saca el tamaño del contexto del último mensaje del
# asistente que trae "usage" y, si el chat ya pesa demasiado, avisa en una línea.
# Nunca rompe nada: ante cualquier falla sale callado con código 0.

# ---- Umbrales (cambialos acá) -------------------------------------------------
AMARILLO=${LATIDO_AMARILLO:-250000}      # desde acá: aviso amarillo
ROJO=${LATIDO_ROJO:-500000}              # desde acá: aviso rojo
CADA_AMARILLO=${LATIDO_CADA_AMARILLO:-20} # el amarillo sale como mucho cada N mensajes
CADA_ROJO=${LATIDO_CADA_ROJO:-5}          # el rojo sale como mucho cada N mensajes
# Dónde se guarda cuántos mensajes van y cuándo fue el último aviso (fuera del repo)
ESTADO_DIR=${LATIDO_ESTADO_DIR:-$HOME/.claude/latido-tokens}
# -------------------------------------------------------------------------------

command -v jq >/dev/null 2>&1 || exit 0

entrada=$(cat 2>/dev/null) || exit 0
transcript=$(printf '%s' "$entrada" | jq -r '.transcript_path // empty' 2>/dev/null)
sesion=$(printf '%s' "$entrada" | jq -r '.session_id // empty' 2>/dev/null)
[ -n "$transcript" ] && [ -r "$transcript" ] || exit 0
[ -n "$sesion" ] || sesion=$(basename "$transcript" .jsonl)
sesion=${sesion//[^A-Za-z0-9_-]/_}

# Tamaño del contexto = input + cache_read + cache_creation del último mensaje del
# asistente con usage (ignora subagentes y mensajes sintéticos sin tokens).
FILTRO='fromjson?
  | select(.type=="assistant" and .isSidechain!=true and (.message.usage|type)=="object")
  | .message.usage
  | ((.input_tokens//0) + (.cache_read_input_tokens//0) + (.cache_creation_input_tokens//0))
  | select(. > 0)'
tokens=""
for n in 300 3000; do
  tokens=$(tail -n "$n" "$transcript" 2>/dev/null | jq -R -r "$FILTRO" 2>/dev/null | tail -n 1)
  [ -n "$tokens" ] && break
done

# Cuenta de mensajes (cuesta una escritura mínima, aun cuando no avisa)
mkdir -p "$ESTADO_DIR" 2>/dev/null || exit 0
estado="$ESTADO_DIR/$sesion"
n_msg=0; ult_a=-1000000; ult_r=-1000000
if [ -r "$estado" ]; then
  read -r n_msg ult_a ult_r < "$estado" 2>/dev/null
fi
case "$n_msg" in ''|*[!0-9-]*) n_msg=0 ;; esac
case "$ult_a" in ''|*[!0-9-]*) ult_a=-1000000 ;; esac
case "$ult_r" in ''|*[!0-9-]*) ult_r=-1000000 ;; esac
n_msg=$((n_msg + 1))

guardar() { printf '%s %s %s\n' "$n_msg" "$ult_a" "$ult_r" > "$estado" 2>/dev/null; }

case "$tokens" in ''|*[!0-9]*) guardar; exit 0 ;; esac
if [ "$tokens" -lt "$AMARILLO" ]; then guardar; exit 0; fi

miles=$(( (tokens + 500) / 1000 ))
aviso=""
if [ "$tokens" -gt "$ROJO" ]; then
  if [ $((n_msg - ult_r)) -ge "$CADA_ROJO" ]; then
    ult_r=$n_msg
    aviso="Este chat pesa ${miles} mil tokens. Cerralo en el próximo punto natural y abrí uno nuevo con docs/ARRANQUE-CHAT-NUEVO.md."
  fi
else
  if [ $((n_msg - ult_a)) -ge "$CADA_AMARILLO" ]; then
    ult_a=$n_msg
    aviso="Este chat ya pesa unos ${miles} mil tokens: cada mensaje los vuelve a leer. Al terminar esta tarea conviene cerrar (ESTADO, libro y commit) y abrir uno nuevo."
  fi
fi
guardar
[ -n "$aviso" ] || exit 0

# systemMessage: lo ve Wilmer. additionalContext: lo ve el modelo (una línea).
jq -n --arg a "$aviso" '{
  systemMessage: $a,
  hookSpecificOutput: {
    hookEventName: "UserPromptSubmit",
    additionalContext: ("Aviso del latido de tokens. Wilmer no ve el aviso del sistema en el celular: decíselo en una línea al inicio de tu respuesta. Si el aviso es rojo, al terminar la tarea en curso seguí «Pase automático» de docs/ARRANQUE-CHAT-NUEVO.md. Aviso: " + $a)
  }
}' 2>/dev/null
exit 0
