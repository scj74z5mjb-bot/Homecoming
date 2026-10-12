#!/bin/bash
# Rehace index.html.patch (de la O cerrada, maq-O/index.sinwebp.html, md5 910c0c51, a maq-P/index.sinwebp.html) y lo comprueba. Nunca imprime la línea WEBP.
S=${SP:?define SP: la carpeta que contiene maq-O y maq-P}
D=${D:?define D: la carpeta donde queda index.html.patch}
mkdir -p $D
cd $S
echo "md5 de la base (O cerrada): $(md5sum < maq-O/index.sinwebp.html | cut -c1-8)"
diff -u --label a/index.html --label b/index.html maq-O/index.sinwebp.html maq-P/index.sinwebp.html > $D/index.html.patch
echo "bloques: $(grep -c '^@@' $D/index.html.patch)  tamaño: $(wc -c < $D/index.html.patch)"
rm -rf $S/pt-p && mkdir -p $S/pt-p && cp maq-O/index.sinwebp.html $S/pt-p/index.html
(cd $S/pt-p && patch --dry-run -p1 -i $D/index.html.patch index.html | tail -2 && patch -s -i $D/index.html.patch index.html)
cmp $S/pt-p/index.html maq-P/index.sinwebp.html && echo "cmp sinwebp: igual  md5 $(md5sum < $S/pt-p/index.html | cut -c1-8)"
cp maq-O/app/index.html $S/pt-p/full.html
(cd $S/pt-p && patch -s -i $D/index.html.patch full.html -o full2.html >/dev/null 2>&1; true)
cmp $S/pt-p/full2.html maq-P/app/index.html && echo "cmp con WEBP (la O armada + el parche = la P armada): igual"
echo "WEBP md5 P: $(grep '^const WEBP=' maq-P/app/index.html | md5sum | cut -c1-8)  O: $(grep '^const WEBP=' maq-O/app/index.html | md5sum | cut -c1-8)"
echo "(?<: parche $(grep -c '(?<' $D/index.html.patch)  copia $(grep -c '(?<' maq-P/index.sinwebp.html)  ·  líneas WEBP en el parche: $(grep -c 'const WEBP=' $D/index.html.patch)"
python3 - <<'PY'
import re
def root(p):
    s=open(p,encoding='utf-8').read(); css=s[s.index('<style>'):s.index('</style>')]
    b=[(m.group(1).strip(),m.group(2)) for m in re.finditer(r'(:root[^{}*/]*)\{([^}]*)\}',css)]
    defs=sorted(re.findall(r'(--[\w-]+)\s*:',css))
    return b,defs
a,da=root('maq-O/index.sinwebp.html'); b,db=root('maq-P/index.sinwebp.html')
print('bloques :root de O y de P iguales:',a==b,'(',len(a),') | variables definidas en el CSS: O',len(da),'P',len(db),'| iguales:',da==db)
PY
