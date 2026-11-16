"""raiz_v8_maqueta.py · saca los tokens de :root de la maqueta «final» de la v8 aprobada (PASE-V8 fila 1, «Vidrio completo, con crema»,
Wil 12 nov 05:08:51Z) y los guarda en raiz_v8_maqueta.json, para que q24.py compare la app contra la maqueta y no contra sí misma.

Lee los .css de la maqueta en el orden de carga de PASE-V8 («Orden de carga de la maqueta "final"», el mismo de armar10.js); si un token
se repite con la misma condición y el mismo selector, gana el último. La clave es «condición selector --token» sin espacios (así se compara
con lo que lee el navegador, que pone o quita espacios). Solo hay que correrlo otra vez si cambia la maqueta aprobada.

Uso (desde pruebas/):  python v764/raiz_v8_maqueta.py [carpeta de la maqueta]   (por defecto /mnt/project-files/diseno/v8-piloto)
"""
import json, os, re, sys

ORDEN = ['corredor.css', 'vidrio.css', 'vidrio-accesos.css', 'vidrio-espacios.css', 'vidrio-ayuda.css', 'vidrio-hojas.css',
         'vidrio-hoja-fondo.css', 'vidrio-encabezado-390.css', 'vidrio-anillo.css', 'vidrio-anillo-centro.css', 'vidrio-fila-resaltada.css']


def clave(cond, sel, prop):
    return re.sub(r'\s+', '', cond + sel + prop)


def reglas(s, cond, out):
    """Recorre el texto de una hoja de estilos (sin comentarios): reglas con :root y sus tokens; entra en @media."""
    i = 0
    while True:
        a = s.find('{', i)
        if a < 0:
            return
        pre = s[i:a].strip()
        dep, j = 1, a + 1
        while dep:
            if s[j] == '{':
                dep += 1
            elif s[j] == '}':
                dep -= 1
            j += 1
        cuerpo = s[a + 1:j - 1]
        if pre.startswith('@media'):
            reglas(cuerpo, (cond + ' & ' if cond else '') + '@media ' + pre[len('@media'):].strip(), out)
        elif not pre.startswith('@') and ':root' in pre:
            for k, v in re.findall(r'(--[\w-]+)\s*:\s*([^;]+);?', cuerpo):
                out[clave(cond, pre, k)] = v.strip()
        i = j


def main():
    d = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/diseno/v8-piloto'
    out = {}
    for f in ORDEN:
        s = re.sub(r'/\*.*?\*/', '', open(os.path.join(d, f), encoding='utf-8').read(), flags=re.S)
        reglas(s, '', out)
    dest = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'raiz_v8_maqueta.json')
    json.dump({'fuente': 'maqueta «final» de la v8 (PASE-V8 fila 1, Wil 12 nov 05:08:51Z), ' + ', '.join(ORDEN) + ', en ese orden',
               'tokens': out}, open(dest, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(out), 'tokens en', dest)


if __name__ == '__main__':
    main()
