#!/bin/bash
# Espejo del repo de Homecoming: un respaldo que no depende de GitHub ni de ninguna computadora de trabajo.
#
# Uso (en tu Mac o en cualquier compu con git):
#   bash herramientas/espejo.sh                 # guarda en ~/Respaldos/Homecoming
#   bash herramientas/espejo.sh /Volumes/Disco   # guarda en otra carpeta (por ejemplo un disco externo)
#
# Qué hace, cada vez que lo corrés:
#   1. espejo/      Una copia completa del repo (todas las ramas y etiquetas). La primera vez se clona; después solo baja lo nuevo.
#                   Nunca borra ramas, aunque se borren en GitHub.
#   2. rescate      Si una rama de GitHub cambió su historia hacia atrás (un force push), la versión anterior queda guardada
#                   como etiqueta rescate/AAAA-MM-DD_HHMM/<rama> antes de actualizar. Así ningún commit se pierde.
#   3. paquetes/    Un archivo homecoming-AAAA-MM-DD_HHMM.bundle con TODO el repo. Es una foto fija: nunca se modifica.
#                   Se restaura con:  git clone homecoming-AAAA-MM-DD_HHMM.bundle Homecoming
#
# Cada paquete pesa ~100 MB (2026-10). No se borran solos; si querés guardar solo los últimos N: GUARDAR=N bash herramientas/espejo.sh
# Funciona con el bash viejo de macOS (3.2). Usa tu acceso normal de git a GitHub (el mismo con el que clonás).
set -euo pipefail

ORIGEN="${ORIGEN:-https://github.com/scj74z5mjb-bot/Homecoming.git}"
DEST="${1:-$HOME/Respaldos/Homecoming}"
GUARDAR="${GUARDAR:-0}"   # 0 = guardar todos los paquetes
HORA="$(date +%Y-%m-%d_%H%M)"
ESPEJO="$DEST/espejo"
PAQ="$DEST/paquetes"
mkdir -p "$DEST" "$PAQ"

if [ ! -d "$ESPEJO" ]; then
  echo "Primera vez: clonando el espejo completo en $ESPEJO"
  git clone --mirror "$ORIGEN" "$ESPEJO"
else
  # foto de las ramas antes de bajar lo nuevo
  ANTES="$(mktemp)"
  git -C "$ESPEJO" for-each-ref --format='%(objectname) %(refname)' refs/heads > "$ANTES"
  # sin --prune: lo que se borra en GitHub sigue aquí
  git -C "$ESPEJO" fetch --no-prune origin '+refs/heads/*:refs/heads/*' '+refs/tags/*:refs/tags/*'
  rescates=0
  while read -r viejo ref; do
    nuevo="$(git -C "$ESPEJO" rev-parse -q --verify "$ref" || true)"
    [ -z "$nuevo" ] && continue
    [ "$nuevo" = "$viejo" ] && continue
    # si lo viejo ya no está dentro de lo nuevo, alguien reescribió la historia: se guarda lo viejo
    if ! git -C "$ESPEJO" merge-base --is-ancestor "$viejo" "$nuevo"; then
      rama="${ref#refs/heads/}"
      git -C "$ESPEJO" tag "rescate/$HORA/$rama" "$viejo"
      echo "OJO: la rama $rama cambió su historia hacia atrás. La versión anterior quedó en la etiqueta rescate/$HORA/$rama"
      rescates=$((rescates+1))
    fi
  done < "$ANTES"
  rm -f "$ANTES"
  [ "$rescates" -eq 0 ] && echo "Espejo al día. Ninguna rama reescrita."
fi

# paquete fijo con todo
git -C "$ESPEJO" bundle create "$PAQ/homecoming-$HORA.bundle" --all
git bundle verify "$PAQ/homecoming-$HORA.bundle" >/dev/null 2>&1 || git -C "$ESPEJO" bundle verify "$PAQ/homecoming-$HORA.bundle" >/dev/null
echo "Paquete: $PAQ/homecoming-$HORA.bundle ($(du -h "$PAQ/homecoming-$HORA.bundle" | cut -f1))"

if [ "$GUARDAR" -gt 0 ]; then
  ls -1t "$PAQ"/homecoming-*.bundle | tail -n +$((GUARDAR+1)) | while read -r viejo; do rm -f "$viejo"; echo "Borrado por GUARDAR=$GUARDAR: $viejo"; done
fi
echo "Ramas en el espejo: $(git -C "$ESPEJO" for-each-ref refs/heads | wc -l | tr -d ' ')  ·  Paquetes guardados: $(ls -1 "$PAQ"/homecoming-*.bundle | wc -l | tr -d ' ')"
