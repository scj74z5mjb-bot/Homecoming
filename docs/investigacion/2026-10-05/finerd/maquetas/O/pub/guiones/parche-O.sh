#!/bin/bash
# Rehace index.html.patch (de maq-v757/index.sinwebp.html a maq-O/index.sinwebp.html) y lo comprueba. Nunca imprime la línea WEBP.
S=${SP:?define SP: la carpeta que contiene maq-O y maq-v757}
D=${D:?define D: la carpeta donde queda index.html.patch}
mkdir -p $D
cd $S
grep -v '^const WEBP=' maq-O/app/index.html > maq-O/index.sinwebp.html
diff -u --label a/index.html --label b/index.html maq-v757/index.sinwebp.html maq-O/index.sinwebp.html > $D/index.html.patch
echo "bloques: $(grep -c '^@@' $D/index.html.patch)  tamaño: $(wc -c < $D/index.html.patch)"
rm -rf $S/pt-o && mkdir -p $S/pt-o && cp maq-v757/index.sinwebp.html $S/pt-o/index.html
(cd $S/pt-o && patch --dry-run -p1 -i $D/index.html.patch index.html | tail -2 && patch -s -i $D/index.html.patch index.html)
cmp $S/pt-o/index.html maq-O/index.sinwebp.html && echo "cmp sinwebp: igual  md5 $(md5sum < $S/pt-o/index.html | cut -c1-8)"
cp maq-v757/app/index.html $S/pt-o/full.html
(cd $S/pt-o && patch -s -i $D/index.html.patch full.html -o full2.html >/dev/null 2>&1; true)
cmp $S/pt-o/full2.html maq-O/app/index.html && echo "cmp con WEBP: igual"
echo "WEBP md5 O: $(grep '^const WEBP=' maq-O/app/index.html | md5sum | cut -c1-8)  v757: $(grep '^const WEBP=' maq-v757/app/index.html | md5sum | cut -c1-8)"
echo "(?<: parche $(grep -c '(?<' $D/index.html.patch)  copia $(grep -c '(?<' maq-O/index.sinwebp.html)"
python3 - <<'PY'
import re
def root(p):
    s=open(p,encoding='utf-8').read(); css=s[s.index('<style>'):s.index('</style>')]
    b=[(m.group(1).strip(),m.group(2)) for m in re.finditer(r'(:root[^{]*)\{([^}]*)\}',css) if '/*' not in m.group(1) and '\n' not in m.group(1)]
    defs=sorted(re.findall(r'(--[\w-]+)\s*:',css))
    return b[:7],defs
a,da=root('maq-v757/index.sinwebp.html'); b,db=root('maq-O/index.sinwebp.html')
print('los 7 bloques :root de v757 y de O son iguales:',a==b,'| variables definidas en el CSS: v757',len(da),'O',len(db),'| iguales:',da==db)
PY
