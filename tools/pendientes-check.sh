#!/usr/bin/env bash
# Revisa docs/PENDIENTES.md. Imprime OK o la lista de fallas y sale con 1.
# Uso: bash tools/pendientes-check.sh [archivo]
set -u
f="${1:-$(dirname "$0")/../docs/PENDIENTES.md}"
[ -f "$f" ] || { echo "FALLA: no existe $f"; exit 1; }

awk -F'|' '
function trim(s) { gsub(/^[ \t]+|[ \t]+$/, "", s); return s }
function falla(m) { print "FALLA línea " NR ": " m; n++ }
# Un commit: una palabra de 7 a 40 letras hexadecimales con al menos una letra.
function tiene_commit(s,   w, i, k) {
  k = split(s, w, /[^0-9A-Za-z]+/)
  for (i = 1; i <= k; i++)
    if (w[i] ~ /^[0-9a-f]+$/ && length(w[i]) >= 7 && length(w[i]) <= 40 && w[i] ~ /[a-f]/) return 1
  return 0
}
# Solo las filas de las tablas cuyo primer campo es un id (P001, K001…).
/^\|/ {
  id = trim($2)
  if (id !~ /^[A-Z][0-9][0-9][0-9]$/) {
    # Una fila que parece de la tabla pero con un id mal escrito.
    if (id != "Id" && id !~ /^-+$/ && id != "") falla("id raro «" id "»")
    next
  }
  filas++
  if (NF != 9) { falla(id ": tiene " NF-2 " columnas y deben ser 7"); next }
  pedido = trim($3); hora = trim($4); fuente = trim($5)
  dueno = trim($6); estado = trim($7); evid = trim($8)
  if (id in visto) falla(id ": id repetido (también en la línea " visto[id] ")")
  visto[id] = NR
  if (pedido == "" || pedido == "—") falla(id ": sin pedido")
  if (hora !~ /^20[0-9][0-9]-[01][0-9]-[0-3][0-9]/) falla(id ": la hora no empieza con AAAA-MM-DD")
  if (fuente == "" || fuente == "—" || fuente == "?") falla(id ": sin fuente")
  if (dueno == "") falla(id ": sin dueño")
  k = split(dueno, ds, / \+ /)
  for (i = 1; i <= k; i++)
    if (ds[i] !~ /^(App|Diseño|Tablero|Wil|Directora)$/) falla(id ": dueño desconocido «" ds[i] "»")
  if (estado !~ /^(abierto|en curso|hecho|después|descartado|sin comprobar)$/) falla(id ": estado desconocido «" estado "»")
  if (estado == "hecho" && !tiene_commit(evid) && evid !~ /(^|[^A-Za-z])[ADT][0-9][0-9][0-9]([^0-9]|$)|cmsg_/)
    falla(id ": «hecho» sin evidencia (commit, aviso A/D/T o cmsg_)")
  if ((estado == "después" || estado == "descartado") && evid !~ /«[^»]+»/)
    falla(id ": «" estado "» sin las palabras de Wil entre «»")
  if (evid == "" || evid == "—") falla(id ": sin evidencia ni qué sigue")
}
END {
  if (filas == 0) { print "FALLA: ninguna fila con id"; n++ }
  if (n) { print n " falla(s)"; exit 1 }
  print "OK"
}' "$f"
