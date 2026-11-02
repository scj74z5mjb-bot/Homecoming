#!/bin/bash
# mutantes.sh · hace una COPIA de la app con un error a propósito en la hoja del PRO y la deja en /tmp/claude-0/v788s/mut/<nombre>/app
# (la app del repo no se toca). El guion se pega antes de </body> de la copia: un MutationObserver que, cuando se abre la hoja del PRO
# (#sheet[data-n=pro]), cambia el ejemplo como lo haría el error. No lee ni cambia shPro: solo el DOM que sale (las clases salen de mirar el DOM).
# Uso: mutantes.sh <nombre> '<js que usa c (el contenedor de las cajitas), k (las dos cajitas) y sh (la hoja)>'   (BASE=carpeta-app, por defecto ../../app)
# Después: CHROME=... python pro_ej.py /tmp/claude-0/v788s/mut/<nombre>/app. Los de LEEME.md están escritos ahí.
N=$1; JS=$2
BASE=${BASE:-$(cd "$(dirname "$0")/../../app" && pwd)}
D=/tmp/claude-0/v788s/mut/$N
rm -rf "$D"; mkdir -p "$D"; cp -r "$BASE" "$D/app"
python3 - "$D/app/index.html" "$JS" <<'PY'
import sys
p, js = sys.argv[1], sys.argv[2]
envoltura = ("(function(){const f=()=>{const sh=document.getElementById('sheet');if(!sh||sh.getAttribute('data-n')!=='pro')return;"
             "const c=sh.querySelector('.pro-ex');if(!c||c.dataset.mut)return;c.dataset.mut='1';const k=[...c.querySelectorAll('.cajita')];"
             + js + "};new MutationObserver(f).observe(document.documentElement,{subtree:true,childList:true,attributes:true,attributeFilter:['data-n','class']})})();")
t = open(p, encoding='utf-8').read()
i = t.rfind('</body>')
open(p, 'w', encoding='utf-8').write(t[:i] + '<script>' + envoltura + '</script>\n' + t[i:])
PY
echo "$D/app"
