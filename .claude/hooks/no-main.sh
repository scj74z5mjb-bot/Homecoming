#!/bin/bash
# Candado: ningún «git push» puede tocar la rama main (Netlify la publica). Las otras ramas sí se pueden subir.
# Decisión de Wilmer, 2026-10-02: «no tengo problema siempre y cuando no afecte la rama principal».
in=$(cat)
cmd=$(printf '%s' "$in" | jq -r '.tool_input.command // empty')
cwd=$(printf '%s' "$in" | jq -r '.cwd // empty')
# Solo cuentan los pedazos del comando que SON un push: se parte en && || ; | y saltos de línea,
# y se miran los pedazos que empiezan con git … push. Así un mensaje de commit que dice «main» no cuenta.
segs=$(printf '%s\n' "$cmd" | sed -E 's/(&&|\|\||;|\|)/\n/g' | grep -E '^[[:space:]]*(sudo[[:space:]]+)?git([[:space:]]+-C[[:space:]]+[^[:space:]]+)?[[:space:]]+push([[:space:]]|$)')
[ -z "$segs" ] && exit 0
bad=''
# main nombrada en el push (main, :main, HEAD:main, +main, origin/main, refs/heads/main), o subir todo de una vez
printf '%s\n' "$segs" | grep -Eq '(^|[[:space:]:/+])main([[:space:]]|$)' && bad='nombra main'
printf '%s\n' "$segs" | grep -Eq -- '--(all|mirror)([[:space:]]|$)' && bad='--all o --mirror'
# un push sin rama estando en main
if [ -z "$bad" ] && [ -n "$cwd" ] && [ -d "$cwd" ]; then
  b=$(git -C "$cwd" rev-parse --abbrev-ref HEAD 2>/dev/null)
  [ "$b" = main ] && bad='la copia está en main'
fi
[ -z "$bad" ] && exit 0
jq -n --arg r "Bloqueado por el candado del proyecto: este push podría tocar la rama main ($bad). Wilmer decidió que main no se toca. Subí a otra rama o pedile a Wilmer que lo haga él." \
  '{hookSpecificOutput:{hookEventName:"PreToolUse",permissionDecision:"deny",permissionDecisionReason:$r}}'
