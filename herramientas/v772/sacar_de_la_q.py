# v7.72 · Saca de codigo-q-con-cielo.txt (extraer_codigo.py de Diseño sobre la Q con cielo da45823b) el CSS, la escena y las funciones bz* para la app: escribe bienvenida.css y bienvenida.js. Ver LEEME.md.
import sys, re
src = open(sys.argv[1], encoding='utf-8').read().split('\n')
out = sys.argv[2]
css = src[8:119]  # líneas 9-119 (sin el comentario de apertura de la Q, líneas 7-8, ni el cierre, 120)
fuera = ('.bz-brillo{', '.bz-ventanas{', '@keyframes bzCalor', '@keyframes bzDeriva', '@keyframes bzKB', '/* Q · 17 · Ken Burns')
keep = [l for l in css if not l.startswith(fuera)]
assert len(css) - len(keep) == 6, len(css) - len(keep)
rm = '@media (prefers-reduced-motion:reduce){.bz-camara,.bz-perro,.bz-brillo,.bz-cuadro,'
i = [k for k, l in enumerate(keep) if l.startswith(rm)]; assert len(i) == 1
l = keep[i[0]]; assert l.count('.bz-ventanas{opacity:.2}') == 1
keep[i[0]] = l.replace('.bz-perro,.bz-brillo,', '.bz-perro,', 1).replace('.bz-ventanas{opacity:.2}', '', 1)
assert not any('bz-brillo' in l or 'bz-ventanas' in l or 'bzCalor' in l or 'bzDeriva' in l or 'bzKB' in l for l in keep)
# arreglo propio de la app: body.compacta (v7.63, P15) le pone padding-top:14px a main con la misma fuerza y más abajo
m = 'body.onb-barrio main{padding:0;background:var(--calle);display:flex;flex-direction:column}'
assert keep.count(m) == 1
keep.insert(keep.index(m) + 1, 'body.compacta.onb-barrio main{padding:0} /* v7.72 · la app (v7.63, P15) le pone padding-top:14px a main con body.compacta, con la misma fuerza y más abajo: sin esto queda una franja entre la cabecera y la escena */')
# arreglo propio de la app (revisión visual, 20 oct): con bz-apretado, el halo de «Empezar» (box-shadow de 12 px del color de la calle) pintaba la orilla de arriba de «Ver con datos de ejemplo», que está a 8 px
h = '.bz-apretado .bz-texto [data-action=onb-next]{position:sticky;bottom:12px;z-index:1;box-shadow:0 0 0 12px var(--calle)}'
assert keep.count(h) == 1
keep.insert(keep.index(h) + 1, '.bz-apretado .bz-texto [data-action=onb-next]~*{position:relative;z-index:2} /* v7.72 · lo que va después de «Empezar» queda encima de su halo: el halo sigue tapando el texto que pasa por detrás cuando va pegado abajo */')
# Diseño, 20 oct (PARA-APP §5e, rama de Diseño bb51916): no hay labio PNG; a .bz-espejo se le recorta el labio con clip-path (abajo, en la escena).
lab = '.bz-labio{opacity:0}@keyframes bzLabio{0%,2.416%{opacity:0}2.583%,5.806%{opacity:1}5.973%,100%{opacity:0}}.bz-fin .bz-labio{animation:bzLabio 60s linear 4s infinite}'
assert keep.count(lab) == 1
keep.remove(lab)
comp = [k for k, l in enumerate(keep) if l.startswith('.bz-carro img,.bz-salpica img,.bz-labio{')]
assert len(comp) == 1
keep[comp[0]] = keep[comp[0]].replace('.bz-carro img,.bz-salpica img,.bz-labio{', '.bz-carro img,.bz-salpica img{', 1)
assert not any('bz-labio' in l or 'bzLabio' in l for l in keep)
cab = ('/* v7.72 · BIENVENIDA VIVA (inicio) · la calle de la Q con cielo (Diseño, docs/investigacion/2026-10-17/bienvenida-app/PARA-APP.md; Q con cielo da45823b, ARRIBA=techo). Wilmer, tanda única (17 oct): 1A la beta abre con la calle,\n'
       '   2A luces del dibujo que se encienden, 3A porche sin mecedora, 4A, 5A el zaguate que respira, 6B nubes y pájaros, 7A; «Cielo si cabe»; VIVA-17 (17 al 20 oct): cámara quieta, nubes, colita, carro que cae en el hueco, pájaro una vez por minuto.\n'
       '   Color nuevo: solo --calle (el de la calle del arte). El arte es de Weave (regla 8): el código lo coloca y lo anima, no pinta nada. Solo se animan transform y opacity. Spec 6n. */')
open(out + '/bienvenida.css', 'w', encoding='utf-8').write(cab + '\n' + '\n'.join(keep) + '\n/* v7.72 · BIENVENIDA VIVA (fin) */\n')
# la escena: lo que va entre <section …> y <div class="bz-calle"> en la rama onbStep===0 de la Q
r = src[126]
a = 'bzPon(v,`<section class="onb onb-barrio" data-dir="${onbDir}">'; b = '<div class="bz-calle">'
assert r.count(a) == 1 and r.count(b) == 1
esc = r[r.index(a) + len(a):r.index(b)]
assert '${' not in esc and '`' not in esc
# PARA-APP §5e: sin el <img> del labio, y .bz-espejo con el recorte. P sale de carro.labio.clip de piezas-app.json (pruebas/v772/), espejado como recorte() de carro_anim.py.
import json, os
_lc = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'pruebas', 'v772', 'piezas-app.json'), encoding='utf-8'))['carro']['labio']['clip']
(_xa, _ya), (_xb, _yb) = _lc[:2]; _m = lambda x: round(100 - x, 4)
P = 'polygon(' + ','.join(f'{x}% {y}%' for x, y in [(100, 0), (0, 0), (0, 100), (_m(_xb), 100), (_m(_xb), _yb), (_m(_xa), _ya), (_m(_xa), 100), (100, 100)]) + ')'
assert P == 'polygon(100% 0%,0% 0%,0% 100%,23.7143% 100%,23.7143% 87.5103%,38.7857% 88.8853%,38.7857% 100%,100% 100%)', P   # el de PARA-APP §5e
img = '<img class="bz-labio" src="stk/barrio-carro-labio.png" alt="" style="left:61.2143%;top:87.4641%;width:15.0714%">'
assert esc.count(img) == 1 and esc.count('<div class="bz-espejo">') == 1
esc = esc.replace(img, '', 1).replace('<div class="bz-espejo">', f'<div class="bz-espejo" style="-webkit-clip-path:{P};clip-path:{P}">', 1)
assert 'bz-labio' not in esc and 'barrio-carro-labio' not in esc
js = src[140:173]  # comentario, bzYa … bzArranca (líneas 141-173)
assert js[0].startswith('/* Q · BARRIO (13b)') and js[-1].startswith('  Promise.all'), (js[0][:30], js[-1][:30])
# arreglo propio de la app (revisión visual, 20 oct): en la app la sección entra con softIn (translateY(8px)) y bzMide medía en ese primer cuadro: la escena salía 8 px más corta
# la primera vez y 8 px más alta al volver con «Atrás». bzArriba mide dónde empieza la sección sin contar los transform (de la sección y de #view.view-in).
viejo = 'arriba=s.getBoundingClientRect().top+(window.scrollY||0)'
m = [k for k, l in enumerate(js) if viejo in l]
assert len(m) == 1 and js[m[0]].count(viejo) == 1
js[m[0]] = js[m[0]].replace(viejo, 'arriba=bzArriba(s)', 1)
f = [k for k, l in enumerate(js) if l.startswith('function bzMide(){')]
assert len(f) == 1
# arreglo propio de la app (revisión de la entrega, 20 oct): acercar con dos dedos achica visualViewport.height y la escena se rearmaba (340 px con cielo → 180 px apretada).
# Como la densidad de la v7.63 (P15): con visualViewport.scale distinto de 1 se usa el último alto medido sin zoom.
viejo2 = 'H=vv?vv.height:innerHeight'
assert js[m[0]].count(viejo2) == 1
js[m[0]] = js[m[0]].replace(viejo2, 'H=bzAlto(vv)', 1)
js.insert(f[0], "let bzH=0;function bzAlto(vv){const z=vv&&Math.abs(vv.scale-1)>.01,h=vv?vv.height:innerHeight;if(!z)bzH=h;return z&&bzH?bzH:h;} /* v7.72 · con zoom de dos dedos, el alto de antes del zoom (como densidad(), v7.63 P15) */")
js.insert(f[0], "function bzArriba(s){let y=s.getBoundingClientRect().top+(window.scrollY||0);for(let e=s;e&&e!==document.body;e=e.parentElement){const tr=getComputedStyle(e).transform;if(tr&&tr!=='none')y-=new DOMMatrixReadOnly(tr).m42;}return y;} /* v7.72 · dónde empieza la escena sin contar la entrada (softIn, translateY) */")
jcab = ('/* v7.72 · BIENVENIDA VIVA (inicio) · las funciones de la calle, de la Q con cielo (da45823b). bzEscena: las capas (arte de Weave en app/stk/barrio-*, colocado en % de la escena: piezas-app.json de Diseño).\n'
        '   Spec 6n. Lo de abajo es la Q tal cual: */')
open(out + '/bienvenida.js', 'w', encoding='utf-8').write(jcab + '\nfunction bzEscena(){return `' + esc + '`;}\n' + '\n'.join(js) + '\n/* v7.72 · BIENVENIDA VIVA (fin) */\n')
print('css', len(keep), 'líneas; escena', len(esc), 'caracteres; js', len(js), 'líneas')
