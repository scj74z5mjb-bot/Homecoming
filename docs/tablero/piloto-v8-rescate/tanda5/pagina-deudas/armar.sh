#!/bin/bash
# Arma la página «Reacomodo de Deudas»: texto de deudas.json, imágenes hechas con herramientas/paneles.py desde ../reacomodo-deudas/capturas/ y un video (video/camino-dia.mp4; lo graba grabar.js). BORRADOR=1 deja pasar la línea de la revisión sin llenar.
# Uso: bash armar.sh (dentro de esta carpeta)
S=/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad
python3 herramientas/pagina3.py deudas.json && python3 - <<'P'
import base64,os
p='reacomodo-de-deudas.html'; s=open(p).read()
a="family=Bricolage+Grotesque:opsz,wght@12..96,700&family=Plus+Jakarta+Sans:wght@400..700"; assert s.count(a)==1; s=s.replace(a,"family=Plus+Jakarta+Sans:wght@400..700")
b="--num:'Bricolage Grotesque','Plus Jakarta Sans',"; assert s.count(b)==1; s=s.replace(b,"--num:'Plus Jakarta Sans',")
for o,al in [('camino-dia','«El camino a casa»: de Hoy, un toque en la pestaña Deudas; aparece el bloque «Tu plan», la línea se dibuja de arriba hacia abajo entre las tres deudas y la marca llega al final; después la pantalla baja hasta las acciones')]:
    m='[[video:%s]]'%o; assert s.count(m)==1,m
    af='data:image/jpeg;base64,'+base64.b64encode(open(o+'.jpg','rb').read()).decode()
    s=s.replace(m,'</p><video class="vid" src="video/%s.mp4" poster="%s" muted loop playsinline controls preload="metadata" aria-label="Video de %s"></video><p>'%(o,af,al))
s=s.replace('<p></p>','')
assert '[[' not in s.split('<main>')[1], 'queda un marcador sin llenar'
assert os.environ.get('BORRADOR') or 'REVISION' not in s, 'falta la línea de la revisión'
i=s.find('</style>'); assert i>0
s=s[:i]+'a{color:inherit;text-decoration:underline;text-underline-offset:2px}\n.vid{display:block;width:100%;max-width:330px;height:auto;aspect-ratio:440/1012;margin:4px auto 0;border-radius:16px;background:#252B3A}\n'+s[i:]
js='''<script>(function(){var q=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;var vs=[].slice.call(document.querySelectorAll('video.vid'));if(q||!('IntersectionObserver' in window))return;
var io=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting){var r=v.play();if(r&&r.catch)r.catch(function(){});}else v.pause();});},{threshold:.5});vs.forEach(function(v){io.observe(v);});})();</script>'''
j=s.rfind('</main>'); assert j>0; s=s[:j]+js+s[j:]
assert 'Bricolage' not in s.split('<main>')[0]
open(p,'w').write(s)
P
node $S/arte/pag/ver3.js $PWD/reacomodo-de-deudas.html | tr '\n' ' '; node $S/hsh/ver-pag.js $PWD/reacomodo-de-deudas.html
