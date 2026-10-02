#!/bin/bash
# Candado: publicar en un enlace que Wilmer ya usa (lista en .claude/enlaces-de-wilmer.txt) le pide permiso a él.
# Nació el 2026-10-02: la v3 del prototipo se publicó directo en su enlace y no cargaba; después la v4 y la v5 también, sin enlace de prueba.
# Leer o listar no pide nada; publicar sin url (artefacto nuevo, por ejemplo uno de prueba) tampoco.
R="${CLAUDE_PROJECT_DIR:-$(git rev-parse --show-toplevel 2>/dev/null || pwd)}"
in=$(cat)
accion=$(printf '%s' "$in" | jq -r '.tool_input.action // "publish"')
url=$(printf '%s' "$in" | jq -r '.tool_input.url // empty')
[ "$accion" = "publish" ] || exit 0
[ -n "$url" ] || exit 0
grep -qxF "$url" "$R/.claude/enlaces-de-wilmer.txt" 2>/dev/null || exit 0
jq -n --arg r "Este enlace lo usa Wilmer ($url). Regla 12: lo arriesgado va primero a un enlace de prueba aparte. Publicar aquí solo con su permiso." \
  '{hookSpecificOutput:{hookEventName:"PreToolUse",permissionDecision:"ask",permissionDecisionReason:$r}}'
