#!/bin/bash
# Carga la memoria del proyecto en el contexto de Claude al empezar una sesión y después de cada compactado.
# Lo que imprime este script lo lee Claude como contexto (hook SessionStart).
# Acordado con Wilmer el 2026-10-02: docs/ESTADO.md (dónde estamos) + docs/BITACORA.md (historia, decisiones, lecciones), tope 100k tokens entre los dos.
# Modo corto (para sesiones con poca memoria): HOMECOMING_MEMORIA=corto carga solo ESTADO.md. HOMECOMING_MEMORIA=no no carga nada.
R="${CLAUDE_PROJECT_DIR:-$(git rev-parse --show-toplevel 2>/dev/null || pwd)}"
MODO="${HOMECOMING_MEMORIA:-completo}"
[ "$MODO" = "no" ] && exit 0
in=$(cat 2>/dev/null || true)
fuente=$(printf '%s' "$in" | jq -r '.source // "?"' 2>/dev/null || echo "?")
echo "# Memoria del proyecto Homecoming (cargada sola por el hook SessionStart: $fuente; modo $MODO)"
echo "Esto es el estado y la historia escritos y verificados. Mandan sobre cualquier resumen de compactado. Si algo de aquí choca con el repo, el repo manda y ESTADO.md se corrige."
echo
for f in docs/ESTADO.md docs/BITACORA.md; do
  [ "$MODO" = "corto" ] && [ "$f" = "docs/BITACORA.md" ] && { echo "(BITACORA.md no se cargó: modo corto. Leéla con Read si hace falta.)"; continue; }
  if [ -f "$R/$f" ]; then
    echo "=================== $f ==================="
    cat "$R/$f"
    echo
  else
    echo "(Falta $f en $R.)"
  fi
done
exit 0
