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
js = src[140:173]  # comentario, bzYa … bzArranca (líneas 141-173)
assert js[0].startswith('/* Q · BARRIO (13b)') and js[-1].startswith('  Promise.all'), (js[0][:30], js[-1][:30])
jcab = ('/* v7.72 · BIENVENIDA VIVA (inicio) · las funciones de la calle, de la Q con cielo (da45823b). bzEscena: las capas (arte de Weave en app/stk/barrio-*, colocado en % de la escena: piezas-app.json de Diseño).\n'
        '   Spec 6n. Lo de abajo es la Q tal cual: */')
open(out + '/bienvenida.js', 'w', encoding='utf-8').write(jcab + '\nfunction bzEscena(){return `' + esc + '`;}\n' + '\n'.join(js) + '\n/* v7.72 · BIENVENIDA VIVA (fin) */\n')
print('css', len(keep), 'líneas; escena', len(esc), 'caracteres; js', len(js), 'líneas')
