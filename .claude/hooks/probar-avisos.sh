#!/bin/bash
# Prueba de avisos.sh con un remoto de mentira (no toca el repo real ni la red).
# Uso: bash .claude/hooks/probar-avisos.sh [ruta-del-hook]   (sin argumento prueba el hook del repo)
# Sale con 0 si todo pasa. Con MUTANTES=1 también comprueba que la prueba atrapa tres hooks rotos.
set -u
AQUI="$(cd "$(dirname "$0")" && pwd)"
HOOK="${1:-$AQUI/avisos.sh}"
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
fallas=0
ok()  { echo "PASA  $1"; }
mal() { echo "FALLA $1"; fallas=$((fallas+1)); }

git init -q --bare "$T/origen.git"
git init -q "$T/semilla"; cd "$T/semilla"
git config user.email p@p; git config user.name p
git commit -q --allow-empty -m base
rama() { git checkout -q -B "$1" "$(git rev-list --max-parents=0 HEAD)"; mkdir -p docs; printf '%s\n' "$2" > docs/avisos.md; git add docs; git commit -q -m "$1"; git push -q "$T/origen.git" "$1"; }
rama claude/tablero "# Avisos
- T001 · 2026-10-12 · para: App · Primero para App.
- T002 · 2026-10-12 · para: Diseño · Solo para Diseño.
- T003 · 2026-10-12 · para: Todos · Para todos.
- T004 · 2026-10-12 · para: App · Ya no vale. · cerrado
- T005 · 2026-10-12 · para: App y Diseño · Para los dos, con · un punto en medio."
rama claude/investigacion-finerd "- D001 · 2026-10-12 · para: Tablero · De Diseño a Tablero."
rama claude/dreamy-faraday-wt46rh "- A001 · 2026-10-12 · para: Tablero · De App a Tablero."

git clone -q "$T/origen.git" "$T/app" 2>/dev/null; cd "$T/app"
git config user.email p@p; git config user.name p
git checkout -q claude/dreamy-faraday-wt46rh
correr() { printf '{"hook_event_name":"%s"}' "${2:-SessionStart}" | CLAUDE_PROJECT_DIR="$PWD" AVISOS_RAMA="$1" bash "$HOOK"; }

s=$(correr claude/dreamy-faraday-wt46rh); rc=$?
[ $rc -eq 0 ] && ok "1 sale con 0" || mal "1 sale con $rc"
grep -q 'T001' <<<"$s" && ok "2 App ve lo que es para App" || mal "2 App no ve T001"
grep -q 'T002' <<<"$s" && mal "3 App ve lo que es solo para Diseño" || ok "3 App no ve lo de Diseño"
grep -q 'T003' <<<"$s" && ok "4 App ve lo de Todos" || mal "4 App no ve T003"
grep -q 'T004' <<<"$s" && mal "5 App ve un aviso cerrado" || ok "5 lo cerrado no sale"
grep -q 'T005.*con · un punto en medio' <<<"$s" && ok "6 «para: App y Diseño» y texto con «·» enteros" || mal "6 T005 falta o sale cortado"
grep -q 'A001' <<<"$s" && mal "7 App ve sus propios avisos" || ok "7 los avisos propios no salen"
grep -q '(3 sin marcar)' <<<"$s" && ok "8 cuenta 3 (T001, T003 y T005)" || mal "8 la cuenta no es 3: $(head -1 <<<"$s")"

printf 'T001\n  T003\n' > docs/avisos-vistos.txt
s=$(correr claude/dreamy-faraday-wt46rh)
grep -qE 'T001|T003' <<<"$s" && mal "9 lo visto sigue saliendo" || ok "9 lo visto deja de salir (también con espacios)"
grep -q 'T005' <<<"$s" && ok "10 lo no visto sigue" || mal "10 T005 desapareció"

printf 'T005\n' > docs/avisos-vistos.txt; git add docs/avisos-vistos.txt; git commit -q -m visto; rm docs/avisos-vistos.txt
s=$(correr claude/dreamy-faraday-wt46rh)
grep -q 'T005' <<<"$s" && mal "11 lo visto en un commit de la rama sigue saliendo" || ok "11 lo visto en un commit también cuenta"

s=$(correr proto/v760)
grep -q 'T001' <<<"$s" && ok "12 desde proto/* también es App" || mal "12 proto/* no recibe avisos"

s=$(correr claude/tablero)
grep -q 'A001' <<<"$s" && grep -q 'D001' <<<"$s" && ok "13 Tablero ve lo de App y de Diseño" || mal "13 a Tablero le falta A001 o D001"
grep -q 'T00' <<<"$s" && mal "14 Tablero ve sus propios avisos" || ok "14 Tablero no ve los suyos"

s=$(correr feature/otra); rc=$?
[ $rc -eq 0 ] && [ -z "$s" ] && ok "15 rama ajena: nada y 0" || mal "15 rama ajena: rc=$rc, salida=«$s»"

cd "$T/semilla"; git checkout -q claude/investigacion-finerd
for i in $(seq 2 12); do printf -- '- D%03d · 2026-10-12 · para: App · Aviso número %s.\n' "$i" "$i" >> docs/avisos.md; done
git commit -qam muchos; git push -q "$T/origen.git" claude/investigacion-finerd; cd "$T/app"
s=$(correr claude/dreamy-faraday-wt46rh)
grep -q '(13 sin marcar)' <<<"$s" && ok "16 los 11 avisos nuevos llegan al abrir (fetch real)" || mal "16 el fetch no los trajo: $(head -1 <<<"$s")"
grep -q 'y [0-9]* más' <<<"$s" && ok "17 con muchos, corta y dice cuántos faltan" || mal "17 no corta la lista"
[ "$(printf '%s' "$s" | wc -c)" -le 4000 ] && ok "18 la salida no pasa de 4000 caracteres" || mal "18 salida de $(printf '%s' "$s" | wc -c)"

cd "$T/semilla"; printf -- '- D013 · 2026-10-12 · para: App · Llegó después.\n' >> docs/avisos.md
git commit -qam otro; git push -q "$T/origen.git" claude/investigacion-finerd; cd "$T/app"
s=$(correr claude/dreamy-faraday-wt46rh UserPromptSubmit)
grep -q '(13 sin marcar)' <<<"$s" && ok "19 en cada mensaje no baja más de una vez cada 5 minutos" || mal "19 bajó antes de 5 minutos o cambió la cuenta: $(head -1 <<<"$s")"
s=$(printf '{"hook_event_name":"UserPromptSubmit"}' | CLAUDE_PROJECT_DIR="$PWD" AVISOS_RAMA=claude/dreamy-faraday-wt46rh AVISOS_CADA=0 bash "$HOOK")
grep -q '(14 sin marcar)' <<<"$s" && ok "20 pasado el plazo, en un mensaje sí baja" || mal "20 no bajó D013: $(head -1 <<<"$s")"

s=$(printf '{"hook_event_name":"SessionStart"}' | CLAUDE_PROJECT_DIR="$PWD" AVISOS_RAMA=claude/dreamy-faraday-wt46rh AVISOS_ORIGEN=noexiste bash "$HOOK"); rc=$?
[ $rc -eq 0 ] && ok "21 sin remoto: sale con 0" || mal "21 sin remoto: rc=$rc"

echo "fallas: $fallas"
if [ "${MUTANTES:-0}" = "1" ] && [ "$#" -eq 0 ]; then
  echo "== mutantes (cada uno tiene que fallar)"
  m=0
  for mut in 's/printf .%s.n. "\$vistos" | grep -qx "\$cod" \&\& continue/true/' \
             's/\*" \$yo "\*|\*" Todos "\*) ;;/*) ;;/' \
             's/\*" · cerrado") continue ;;/*" · nunca") continue ;;/'; do
    sed "$mut" "$HOOK" > "$T/mutante.sh"
    if cmp -s "$HOOK" "$T/mutante.sh"; then echo "MUTANTE SIN CAMBIO: $mut"; m=$((m+1)); continue; fi
    if MUTANTES=0 bash "$0" "$T/mutante.sh" >/dev/null 2>&1; then echo "MUTANTE VIVO: $mut"; m=$((m+1)); else echo "mutante atrapado: $mut"; fi
  done
  fallas=$((fallas + m))
  echo "fallas con mutantes: $fallas"
fi
[ $fallas -eq 0 ]
