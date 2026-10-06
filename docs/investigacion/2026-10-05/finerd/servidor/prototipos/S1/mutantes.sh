#!/bin/bash
# Rompe buzon.mjs a propósito de 5 maneras y comprueba que prueba-node.mjs lo nota (una prueba tiene que poder fallar).
cd "$(dirname "$0")"
corre() { # nombre, sed
  d=$(mktemp -d); cp sellado.mjs buzon.mjs prueba-node.mjs muestra.mjs "$d"/; sed -i "$2" "$d/buzon.mjs"
  if cmp -s buzon.mjs "$d/buzon.mjs"; then echo "MUTANTE NO APLICADO: $1"; return; fi
  r=$(node "$d/prueba-node.mjs" 2>&1 | grep -E "^[0-9]+ bien" ); echo "$1 → $r"; rm -rf "$d"; }
corre "guarda el aviso en claro"          "s|{ s: aB64(sobre) }|{ s: new TextDecoder().decode(cuerpo) }|"
corre "no purga los vencidos"            "s|if (horaDe(k) + LIMITES.VIDA <= ahora) await tienda.del(k); else vivas.push(k);|vivas.push(k);|"
corre "sin tope de cantidad"             "s|Math.max(0, vivas.length - LIMITES.AVISOS + 1)|0|"
corre "escribe el cuerpo en el registro" "s|const n = \`\${String(ahora)|console.log(new TextDecoder().decode(cuerpo)); const n = \`\${String(ahora)|"
corre "el token viejo sigue sirviendo"   "s|await tienda.del(\`d/\${reg.data.dep}\`);            // el token viejo deja de servir al instante||"
corre "recoger sin token de recoger"     "s|if (!esRec) return json({ error: 'auth' }, 401);||"
corre "deposita sin buscar el token"      "s|if (!reg \|\| !igual(reg.data.dep, h)) return json({ error: 'auth' }, 401);||"
