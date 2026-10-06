#!/bin/bash
# Antes de compactar: copia los informes (.md) del scratchpad de la sesión a docs/respaldo-auto/<sesión>/ y los sube a la rama de trabajo.
# Siempre la misma carpeta por sesión: git guarda solo lo que cambió, así el repo no crece con cada compactado.
# Acordado con Wilmer el 2026-10-02: push automático solo a la rama de trabajo, nunca a main.
# Qué copia: solo .md de hasta 1 MB, fuera de las copias del repo que hacen los agentes (pruebas/, docs/, app/, head/, arte/, .claude/) ni páginas de terceros bajadas (_pages/),
# y nunca algo que mencione el Excel privado ni sus apellidos. Los scripts y datos importantes se guardan a mano en docs/investigacion/.
# Qué no copia: capturas, videos, html, txt, json, scripts, xlsx, nada de /root/.claude/uploads.
# Commit solo de docs/respaldo-auto (git commit --only), así no se lleva otros cambios a medio hacer.
# Prueba sin cambiar nada: SECO=1 (solo dice qué copiaría).
set -u
R="${CLAUDE_PROJECT_DIR:-$(git rev-parse --show-toplevel 2>/dev/null || pwd)}"
in=$(cat 2>/dev/null || true)
sid=$(printf '%s' "$in" | jq -r '.session_id // empty' 2>/dev/null)
[ -z "$sid" ] && { echo "respaldo: sin session_id, nada que hacer" >&2; exit 0; }
SP=$(find /tmp -maxdepth 5 -type d -path "*/$sid/scratchpad" 2>/dev/null | head -1)
[ -z "$SP" ] && { echo "respaldo: no encontré el scratchpad de $sid" >&2; exit 0; }
FECHA=$(date +%Y-%m-%d_%H%M)
DEST="$R/docs/respaldo-auto/${sid:0:8}"
n=0; saltados=0
while IFS= read -r -d '' f; do
  rel="${f#$SP/}"
  if grep -qiE 'Cabrera|Barnes|Presupuesto_[A-Za-z-]+\.xlsx' "$f" 2>/dev/null; then saltados=$((saltados+1)); continue; fi
  if [ "${SECO:-0}" = "1" ]; then echo "copiaría: $rel"; else mkdir -p "$DEST/$(dirname "$rel")" && { cmp -s "$f" "$DEST/$rel" || cp "$f" "$DEST/$rel"; }; fi
  n=$((n+1))
done < <(find "$SP" -type f -name '*.md' -size -1024k -not -path '*/pruebas/*' -not -path '*/docs/*' -not -path '*/head/*' \
          -not -path '*/app/*' -not -path '*/arte/*' -not -path '*/.claude/*' -not -path '*/_pages/*' -not -path '*/node_modules/*' -not -path '*/.git/*' \
          -not -path '*/package/*' -not -iname 'LICENSE*' -not -iname 'CHANGELOG*' -not -iname 'EXAMPLES*' \
          -not -name 'CLAUDE.md' -not -name 'README.md' -print0 2>/dev/null)
echo "respaldo: $n archivos ($saltados saltados por privacidad) → docs/respaldo-auto/${sid:0:8}" >&2
[ "${SECO:-0}" = "1" ] && exit 0
[ "$n" -eq 0 ] && exit 0
B=$(git -C "$R" rev-parse --abbrev-ref HEAD 2>/dev/null)
if [ -z "$B" ] || [ "$B" = "HEAD" ] || [ "$B" = "main" ]; then
  echo "respaldo: la rama es «$B»; copié pero no hago commit ni push (main no se toca)" >&2; exit 0
fi
git -C "$R" add -- "docs/respaldo-auto/${sid:0:8}" >/dev/null 2>&1
git -C "$R" commit -q --only -m "Respaldo automático antes de compactar ($FECHA): informes del scratchpad" -- "docs/respaldo-auto/${sid:0:8}" >/dev/null 2>&1 \
  || { echo "respaldo: no hubo commit (¿nada nuevo?)" >&2; exit 0; }
for i in 1 2 3; do git -C "$R" push -q origin "$B" >/dev/null 2>&1 && { echo "respaldo: subido a $B" >&2; exit 0; }; sleep $((i*2)); done
echo "respaldo: commit hecho en $B pero el push falló; queda local" >&2
exit 0
