#!/bin/bash
# Arma la página «Reacomodo de Revisar mi plan»: texto de revisar.json, imágenes hechas con imagenes.sh (herramientas/paneles.py) desde ../reacomodo-revisar/capturas/
# y un video (video/plan-primero.mp4; lo graba grabar.js). BORRADOR=1 deja pasar la línea de la revisión sin llenar. Uso: bash armar.sh
S=/tmp/claude-0/-home-user/ed6fd163-376d-57e1-9393-593cb13c290f/scratchpad
P=/mnt/project-files/diseno/v8-piloto/tanda5/pagina-revisar
cd $P/ && python3 $P/herramientas/pagina3.py $P/revisar.json && python3 - <<'PY'
import base64,os
P='/mnt/project-files/diseno/v8-piloto/tanda5/pagina-revisar/'
p=P+'reacomodo-de-revisar-mi-plan.html'; s=open(p).read()
a="family=Bricolage+Grotesque:opsz,wght@12..96,700&family=Plus+Jakarta+Sans:wght@400..700"; assert s.count(a)==1; s=s.replace(a,"family=Plus+Jakarta+Sans:wght@400..700")
b="--num:'Bricolage Grotesque','Plus Jakarta Sans',"; assert s.count(b)==1; s=s.replace(b,"--num:'Plus Jakarta Sans',")
for o,al in [('plan-primero','«El plan primero»: en Deudas, un toque en «Revisar mi plan paso a paso»; se abre el resumen «Así arrancás»; se desliza hasta «Ahorro al mes» y se vuelve arriba; un toque en «Cambiar» del ahorro abre su pregunta; se escribe 80,000 y «Volver a tu plan» vuelve al resumen, donde «Ahorro al mes» ya dice ₡80,000 y el botón de abajo dice «Guardar cambios»; un toque en «Tarjeta» abre sus datos; se baja hasta sus botones, «Volver a tu plan» y «Cancelar»; «Cancelar» vuelve al resumen; un toque en «‹ Atrás» abre la pregunta «¿Salir sin guardar?» y «Seguir aquí» la cierra')]:
    m='[[video:%s]]'%o; assert s.count(m)==1,m
    af='data:image/jpeg;base64,'+base64.b64encode(open(P+o+'.jpg','rb').read()).decode()
    s=s.replace(m,'</p><video class="vid" src="video/%s.mp4" poster="%s" muted loop playsinline controls preload="metadata" aria-label="Video de %s"></video><p>'%(o,af,al))
s=s.replace('<p></p>','')
assert '[[' not in s.split('<main>')[1], 'queda un marcador sin llenar'
assert os.environ.get('BORRADOR') or 'REVISION' not in s, 'falta la línea de la revisión'
assert os.environ.get('BORRADOR') or 'MEDIR' not in s, 'falta llenar una medida'
i=s.find('</style>'); assert i>0
s=s[:i]+'a{color:inherit;text-decoration:underline;text-underline-offset:2px}\n.vid{display:block;width:100%;max-width:330px;height:auto;aspect-ratio:440/1012;margin:4px auto 0;border-radius:16px;background:#252B3A}\n'+s[i:]
js='''<script>(function(){var q=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;var vs=[].slice.call(document.querySelectorAll('video.vid'));if(q||!('IntersectionObserver' in window))return;
var io=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting){var r=v.play();if(r&&r.catch)r.catch(function(){});}else v.pause();});},{threshold:.5});vs.forEach(function(v){io.observe(v);});})();</script>'''
j=s.rfind('</main>'); assert j>0; s=s[:j]+js+s[j:]
assert 'Bricolage' not in s.split('<main>')[0]
open(p,'w').write(s)
PY
node $S/arte/pag/ver3.js $P/reacomodo-de-revisar-mi-plan.html | tr '\n' ' '; node $S/hsh/ver-pag.js $P/reacomodo-de-revisar-mi-plan.html
