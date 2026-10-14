#!/bin/bash
# Arma desde cero la carpeta de trabajo de la maqueta Q (SP) y comprueba cada md5 de la base. Nunca imprime la línea const WEBP=.
# Uso: SP=/ruta/de/trabajo REPO=/ruta/del/repo ./preparar_base.sh      (REPO por defecto: /home/user/Homecoming; la carpeta guiones/ de este archivo se copia a SP/guiones)
# Si un md5 no cuadra, se detiene.
set -e
REPO=${REPO:-/home/user/Homecoming}
: "${SP:?falta SP}"
AQUI="$(cd "$(dirname "$0")" && pwd)"
M=$REPO/docs/investigacion/2026-10-05/finerd/maquetas
mkdir -p "$SP" "$SP/pat" "$SP/maq-v757" "$SP/maq-v760"
[ -d "$AQUI/../pub" ] && [ ! -d "$SP/pub" ] && cp -r "$AQUI/../pub" "$SP/pub"   # barra-Q.html, armar_pub.py, comun.py, probar_Q.py y guiones/ con las dos copias que usa q-desbordes
mkdir -p "$SP/imagenes"; for f in "$AQUI"/../imagenes/barrio-*; do [ "$f" -ef "$SP/imagenes/$(basename "$f")" ] || cp "$f" "$SP/imagenes/"; done   # las capas del barrio para la bienvenida de la Q (14 oct, tarde); armar_app.py las pone en maq-Q/app/stk/ (la escena fija de la mañana ya no se usa)
[ "$AQUI" = "$SP/guiones" ] || { mkdir -p "$SP/guiones" && cp "$AQUI"/*.py "$AQUI"/*.sh "$SP/guiones/"; }
md() { md5sum "$1" | cut -c1-8; }
ver() { [ "$(md "$1")" = "$2" ] || { echo "md5 distinto en $1: $(md "$1") y tiene que ser $2"; exit 1; }; echo "ok $2 $1"; }
cd "$REPO"
git fetch origin proto/l-cambiar proto/v760 >/dev/null 2>&1 || true
# 1 · la base: app/ de 10ded26 (v7.57), copia sin WEBP y la línea WEBP aparte (se comprueba solo con md5sum y wc -c)
git archive 10ded26 app | tar -x -C "$SP/maq-v757" --strip-components=1
grep -v '^const WEBP=' "$SP/maq-v757/index.html" > "$SP/v757.sinwebp.html"
grep '^const WEBP=' "$SP/maq-v757/index.html" > "$SP/webp.line.txt"
ver "$SP/v757.sinwebp.html" fab0cd3a
ver "$SP/webp.line.txt" 196524d9
for x in "barrio-escena-dia.webp 590dd4b5" "barrio-escena-noche.webp ad8d8e1c" "barrio-perro-dia.png 99d81a05" "barrio-perro-noche.png d7b55526" "barrio-estrellas-a.png 45e2cc94" "barrio-estrellas-b.png 85c5f277" "barrio-ventanas-brillo.png 14835e01"; do set -- $x; ver "$SP/imagenes/$1" $2; done
# la v7.60 (para comparar «Ya pagué» en q-pf6-mate)
mkdir -p "$SP/maq-v760/app" && git archive origin/proto/v760 app | tar -x -C "$SP/maq-v760/app" --strip-components=1
# 2 · los parches: la O cerrada (de antes de la hoja A), la O con la hoja A, la P y PF
git show 53ad22c^:docs/investigacion/2026-10-05/finerd/maquetas/O/index.html.patch > "$SP/pat/O-cerrada.patch"
cp "$M/O/index.html.patch" "$SP/pat/O-hojaA.patch"; cp "$M/P/index.html.patch" "$SP/pat/P.patch"; cp "$REPO/docs/investigacion/2026-10-12/pro-opciones/index.html.patch" "$SP/pat/PF.patch"
cd "$SP"
for x in "O-cerrada cbee521a O-cerrada" "O-hojaA ffa287ee O-cerrada"; do set -- $x; mkdir -p t-$1; cp v757.sinwebp.html t-$1/index.html; (cd t-$1 && patch -s -p1 < ../pat/$1.patch); ver t-$1/index.html $2; done
mkdir -p t-P t-PF; cp t-O-cerrada/index.html t-P/index.html; (cd t-P && patch -s -p1 < ../pat/P.patch); ver t-P/index.html 1179a92a
cp t-P/index.html t-PF/index.html; (cd t-PF && patch -s -p1 < ../pat/PF.patch); ver t-PF/index.html 8fb70f06
# 3 · la hoja A sobre PF (merge de tres vías, 2 choques que se resuelven a mano en merge_a.py) y lo que eligió Wilmer
python3 guiones/merge_a.py "$SP"
mkdir -p maq-Q && python3 guiones/ed_q.py "$SP"
for p in "PF t-PF" "OA t-O-hojaA" "O t-O-cerrada" "P t-P"; do set -- $p; mkdir -p maq-$1; cp $2/index.html maq-$1/index.sinwebp.html; done
python3 guiones/armar_app.py Q PF OA O P
echo "maq-Q/index.sinwebp.html $(md maq-Q/index.sinwebp.html) · maq-Q/index.html $(md maq-Q/index.html)"
