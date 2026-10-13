#!/usr/bin/env bash
# Latido de tokens. Dos eventos, un solo script (los dos leen el tamaño igual):
#  - UserPromptSubmit: en cada mensaje de Wilmer avisa en una línea si el chat pesa mucho.
#  - Stop (desde el 12 oct): pasados 300 mil, cuando Claude va a terminar su respuesta, lo
#    obliga a seguir con el «Pase automático» de docs/ARRANQUE-CHAT-NUEVO.md (abrir el chat
#    nuevo). Un hook no puede abrir el chat: solo Claude puede (create_session).
# No llama a ningún modelo: lee el final del archivo de la conversación y saca el tamaño del
# contexto del último mensaje del asistente que trae "usage".
# Nunca rompe nada: ante cualquier falla sale callado con código 0.
# Marca de «ya traspasado»: $ESTADO_DIR/<sesión>.traspasado (la escribe Claude al abrir el
# chat nuevo; adentro va el id del chat nuevo). Con la marca, el hook deja de pedir el pase.

# ---- Umbrales (cambialos acá) -------------------------------------------------
AMARILLO=${LATIDO_AMARILLO:-250000}      # desde acá: aviso amarillo
ROJO=${LATIDO_ROJO:-300000}              # desde acá: aviso rojo
CADA_AMARILLO=${LATIDO_CADA_AMARILLO:-20} # el amarillo sale como mucho cada N mensajes
CADA_ROJO=${LATIDO_CADA_ROJO:-1}          # el rojo sale como mucho cada N mensajes (1 = en todos)
# Dónde se guarda cuántos mensajes van y cuándo fue el último aviso (fuera del repo)
ESTADO_DIR=${LATIDO_ESTADO_DIR:-$HOME/.claude/latido-tokens}
# -------------------------------------------------------------------------------

command -v jq >/dev/null 2>&1 || exit 0

entrada=$(cat 2>/dev/null) || exit 0
transcript=$(printf '%s' "$entrada" | jq -r '.transcript_path // empty' 2>/dev/null)
sesion=$(printf '%s' "$entrada" | jq -r '.session_id // empty' 2>/dev/null)
evento=$(printf '%s' "$entrada" | jq -r '.hook_event_name // "UserPromptSubmit"' 2>/dev/null)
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

miles_de() { echo $(( ($1 + 500) / 1000 )); }
marca="$ESTADO_DIR/$sesion.traspasado"
# ¿Ya se traspasó? Vale la marca, o un comando de Claude (Bash) en la conversación que la nombre.
# Lo segundo cubre el reinicio del contenedor (que puede borrar ~/.claude) y una escritura negada.
marcado() {
  [ -e "$marca" ] && return 0
  grep -F -- "$sesion.traspasado" "$transcript" 2>/dev/null | jq -R -s -e --arg s "$sesion.traspasado" \
    'split("\n") | map(fromjson? | select(.type=="assistant") | .message.content[]? | select(.type=="tool_use" and .name=="Bash") | (.input.command // "") | select(contains($s))) | length > 0' >/dev/null 2>&1
}

# ---- Stop: pasados los 300 mil y sin marca, Claude no termina sin abrir el chat nuevo ----
if [ "$evento" = "Stop" ]; then
  case "$tokens" in ''|*[!0-9]*) exit 0 ;; esac
  [ "$tokens" -gt "$ROJO" ] || exit 0
  marcado && exit 0
  # Ya está continuando por un Stop anterior: no insistir (evita el bucle)
  [ "$(printf '%s' "$entrada" | jq -r '.stop_hook_active // false' 2>/dev/null)" = "true" ] && exit 0
  # Cualquier tarea en segundo plano en curso (workflow, agente): no cortarla; se pide el pase cuando termine.
  # La documentación dice que cada entrada de background_tasks es una tarea en curso, así que no se filtra por status.
  corriendo=$(printf '%s' "$entrada" | jq -r '[.background_tasks[]?] | length' 2>/dev/null)
  case "$corriendo" in ''|0) ;; *) exit 0 ;; esac
  mkdir -p "$ESTADO_DIR" 2>/dev/null
  jq -n --arg k "$(miles_de "$tokens")" --arg t "$(miles_de "$ROJO")" --arg m "$(printf '%q' "$marca")" '{
    decision: "block",
    reason: ("Este chat pesa " + $k + " mil tokens (el tope es " + $t + " mil). Hacé ahora el «Pase automático» de docs/ARRANQUE-CHAT-NUEVO.md, sin pedirle permiso a Wilmer: (1) nada a medias; ESTADO, DECISIONES y MEMORIA-CORTA al día; escribí el handoff (paso 2b del ARRANQUE: leé .claude/skills/handoff/SKILL.md con Read, con la auditoría de las decisiones de Wilmer contra el libro); commit y push a la rama de este chat; (2) create_session con model = el nivel «el que construye lo pesado y complejo» (W53 en MEMORIA-CORTA; Wilmer 12 oct), la rama de este chat y el mensaje de arranque con «Lo último» (la ruta del handoff y 3 líneas); (3) get_session para comprobar modelo y rama; (4) marcá el pase con: printf \"%s\\n\" \"<id del chat nuevo>\" > " + $m + " ; (5) avisale a Wilmer en dos líneas: nombre del chat nuevo y que el esfuerzo es high (Wilmer, 12 oct: «pasemos todos los chats a high»). Si create_session falla (por ejemplo, por el tope de 8 chats en cadena), NO marques: decile a Wilmer qué falló y dale en el chat el mensaje de arranque completo, listo para copiar, para que él abra el chat nuevo y lo pegue (Wilmer, 12 oct: «Abrís vos el chat»). Si ya hay un chat sucesor abierto, no abras otro: marcá igual con su id y decíselo."),
    systemMessage: ("El chat pasó de " + $k + " mil tokens: Claude abre el chat nuevo.")
  }' 2>/dev/null
  exit 0
fi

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
aviso=""; ctx=""
if [ "$tokens" -gt "$ROJO" ] && marcado; then
  # Ya se abrió el chat nuevo: en cada mensaje, mandar a Wilmer allá (no pedir otro pase)
  nuevo_id=$(head -n 1 "$marca" 2>/dev/null | tr -d '\000-\037' | cut -c1-100)
  aviso="Este chat ya pasó al chat nuevo (${nuevo_id:-sin id}). Seguí allá."
  ctx="Este chat ya se traspasó al chat nuevo (${nuevo_id:-sin id}). No sigas trabajando acá: decile a Wilmer en una línea que siga en el chat nuevo. No abras otro."
elif [ "$tokens" -gt "$ROJO" ]; then
  if [ $((n_msg - ult_r)) -ge "$CADA_ROJO" ]; then
    ult_r=$n_msg
    aviso="Este chat pesa ${miles} mil tokens (pasó de $(( (ROJO + 500) / 1000 )) mil). Claude lo traspasa solo al chat nuevo (docs/ARRANQUE-CHAT-NUEVO.md)."
    ctx="Aviso rojo del latido: este chat pesa ${miles} mil tokens. Wilmer no ve el aviso del sistema en el celular: decíselo en una línea al inicio de tu respuesta. Respondé lo que pide y al terminar hacé el «Pase automático de docs/ARRANQUE-CHAT-NUEVO.md» sin pedir permiso (si no lo hacés, el sistema te lo va a exigir al terminar). Cuando el chat nuevo exista, marcalo con: printf \"%s\\n\" \"<id del chat nuevo>\" > $(printf '%q' "$marca")."
  fi
else
  if [ $((n_msg - ult_a)) -ge "$CADA_AMARILLO" ]; then
    ult_a=$n_msg
    aviso="Este chat ya pesa unos ${miles} mil tokens: cada mensaje los vuelve a leer. Al terminar esta tarea conviene cerrar (ESTADO, libro y commit) y abrir uno nuevo."
    ctx="Aviso amarillo del latido: este chat pesa ${miles} mil tokens. Wilmer no ve el aviso del sistema en el celular: decíselo en una línea al inicio de tu respuesta. A los $(( (ROJO + 500) / 1000 )) mil el traspaso al chat nuevo es automático."
  fi
fi
guardar
[ -n "$aviso" ] || exit 0

# systemMessage: lo ve Wilmer. additionalContext: lo ve el modelo.
jq -n --arg a "$aviso" --arg c "$ctx" '{
  systemMessage: $a,
  hookSpecificOutput: { hookEventName: "UserPromptSubmit", additionalContext: $c }
}' 2>/dev/null
exit 0
