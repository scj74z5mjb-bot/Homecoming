# Arreglo propuesto para C1 (el campo «¿A dónde va lo que sobra?» guarda la sugerida vieja al cambiar la deuda). No es un commit.
# Uso: python arreglo_campo.py <ruta a app/index.html>  (cambia el archivo en su lugar; cada texto aparece una sola vez)
import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
CAMBIOS = [
    # al rehacer las opciones, la de antes se queda solo si la eligió la persona
    ("if(R.some(x=>x.id===cur))sel.value=cur;}", "if(sel.dataset.mine&&R.some(x=>x.id===cur))sel.value=cur;}"),
    # la persona elige en el campo: se marca
    ("$('xRest').addEventListener('change',upd);upd();}", "$('xRest').addEventListener('change',e=>{e.target.dataset.mine='1';upd();});upd();}"),
]
for viejo, nuevo in CAMBIOS:
    assert s.count(viejo) == 1, viejo
    s = s.replace(viejo, nuevo)
open(p, 'w', encoding='utf-8').write(s)
print('listo')
