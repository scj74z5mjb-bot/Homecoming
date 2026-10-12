#!/bin/bash
# Carga la memoria del proyecto en el contexto de Claude al empezar una sesión y después de cada compactado (hook SessionStart).
# Límite documentado: la salida de un hook se corta a 10,000 caracteres; si se pasa, Claude solo recibe 2,000 de vista previa
# (code.claude.com/docs/en/hooks). Por eso este script imprime poco y pide leer enteros ESTADO y DECISIONES con Read.
# Hasta el 10 oct imprimía ESTADO + BITÁCORA enteros (270 KB) y casi nada llegaba.
# HOMECOMING_MEMORIA=no no carga nada.
R="${CLAUDE_PROJECT_DIR:-$(git rev-parse --show-toplevel 2>/dev/null || pwd)}"
MODO="${HOMECOMING_MEMORIA:-completo}"
[ "$MODO" = "no" ] && exit 0
in=$(cat 2>/dev/null || true)
fuente=$(printf '%s' "$in" | jq -r '.source // "?"' 2>/dev/null || echo "?")
cd "$R" 2>/dev/null || exit 0
{
echo "# Memoria de Homecoming (hook SessionStart: $fuente)"
if [ -f docs/MEMORIA-CORTA.md ]; then cat docs/MEMORIA-CORTA.md; else echo "(Falta docs/MEMORIA-CORTA.md: leé docs/ESTADO.md con Read.)"; fi
echo
# Solo si es el libro de decisiones (tabla con «| Código |»). En la rama de la app docs/DECISIONES.md es un registro viejo de arte, sin tabla: contarlo daría «0 abiertas» y engaña.
if [ -f docs/DECISIONES.md ] && grep -q '^| Código |' docs/DECISIONES.md 2>/dev/null; then
  ab=$(awk -F' [|] ' '/^[|] / && $3 ~ /^abierta/' docs/DECISIONES.md 2>/dev/null | wc -l)
  pa=$(awk -F' [|] ' '/^[|] / && $3 ~ /^en pausa/' docs/DECISIONES.md 2>/dev/null | wc -l)
  echo "Libro de decisiones: ${ab:-0} abiertas y ${pa:-0} en pausa (leelo entero)."
fi
yo=$(git rev-parse --abbrev-ref HEAD 2>/dev/null)
if [ -f .claude/ramas-de-memoria.txt ]; then
  while read -r otra; do
    [ -z "$otra" ] && continue; [ "$otra" = "$yo" ] && continue
    # Refspec explícito: en un clon de una sola rama, «git fetch origin <rama>» no crea origin/<rama>.
    # En un clon superficial (el de la nube) se trae solo la punta: el fetch entero pasaba de 8 s y el timeout lo mataba.
    prof=""; [ "$(git rev-parse --is-shallow-repository 2>/dev/null)" = "true" ] && prof="--depth=1"
    timeout 12 git fetch -q $prof origin "+refs/heads/$otra:refs/remotes/origin/$otra" 2>/dev/null
    ult=$(git log -1 --format='%h %cd %s' --date=short "origin/$otra" 2>/dev/null | cut -c1-160)
    echo "Otra rama ($otra): último commit ${ult:-desconocido}. Su memoria: git show origin/$otra:docs/ESTADO.md (y docs/DECISIONES.md si existe)."
  done < .claude/ramas-de-memoria.txt
fi
} | head -c 9500
exit 0
