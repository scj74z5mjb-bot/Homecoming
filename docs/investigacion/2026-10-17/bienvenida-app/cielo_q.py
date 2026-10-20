# La bienvenida de la Q con nubes, yigüirros y las luces de noche (tanda única 1A, 2A, 6B y 7A; «Cielo si cabe»).
# Es la referencia para App en la v7.72: lo que hay que agregar encima de la bienvenida con la calle de la Q.
# Uso: python3 -I cielo_q.py ruta/a/index.html     (la Q publicable o una copia; cambia el archivo en su lugar)
#      después copiar stk/barrio-*.{webp,png} de esta carpeta al stk/ que está al lado de ese index.html.
# Sale con error si un texto no aparece exactamente las veces esperadas. No toca la matemática ni otra pantalla.
# ROMPER=1 arma una copia rota a propósito (para ver fallar a medir.py): el cielo sale con 15 % más de recorte, el yigüirro del techo sale aunque no quepa, no se esconde el que no cabe y las luces no se encienden al entrar.
# ARRIBA=0 arma la versión sin «bz-arriba» (ver PARA-APP §4). ARRIBA=techo: bz-arriba también cuando así cabe el yigüirro del techo (el SE como decía la opción «Cielo si cabe» que eligió Wilmer). Otro valor de ARRIBA sale con error.
# LABIO=png (20 oct): el labio PNG de antes en vez del recorte del carro (sale igual a qc10, da45823b).
import sys, os, json
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
I = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'piezas-app.json'), encoding='utf-8'))
ROMPER = os.environ.get('ROMPER') == '1'

def R(a, b, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit(f'esperaba {n} y hay {c}: {a[:90]}')
    s = s.replace(a, b)

P, C, VU = I['piezas'], I['capas'], I['vuelo']
AMODO = {'0': 0, '1': 1, 'techo': 2}.get(os.environ.get('ARRIBA', '1'));
if AMODO is None: sys.exit('ARRIBA tiene que ser 0, 1 o techo')
ARRIBA = AMODO > 0   # ARRIBA=techo da a:2; ARRIBA=0: sin «bz-arriba» (el acercamiento de 7A siempre recorta arriba, como lo aprobó Wilmer); quita el CSS y el JS juntos
def img(cls, src, d, extra='', cabe=False):
    st = f"left:{d['left']}%;top:{d['top']}%;width:{d['width']}%"
    if d.get('rot'):
        st += f";transform-origin:{d['origen'][0]}% {d['origen'][1]}%;transform:rotate({d['rot']}deg)"
    da = f' data-t="{round(d["top"] / 100, 4)}" data-b="{round(d["bottom"] / 100, 4)}"' if cabe else ''
    return f'<img class="{cls}" src="stk/{src}" alt=""{da} style="{st}{extra}">'
def nubes(m):
    return ''.join(img('bz-pz bz-nube bz-g-cielo', d['src'], d, f";--d:{d['deriva']}%;--dur:{2 * (38 + i * 9)}s") for i, d in enumerate(v for k, v in P.items() if k.startswith('nube-' + m)))
def vuelo(clase, v, cabe=False):
    fr = ''.join(f'<img class="bz-f{k + 1}" src="stk/{c["src"]}" alt="" style="left:{c["left"]}%;width:{c["width"]}%;margin-top:{c["mtop"]}%">' for k, c in enumerate(VU['cuadros']))
    q = v.get('quieto')
    extra = f";--qx:{round(VU['sale'] + q[0] * (VU['llega'] - VU['sale']), 3)}%;--qy:{q[1]}%" if q else ''
    da = f' data-t="{round(v["arriba"] / 100, 4)}" data-b="{round(v["abajo"] / 100, 4)}"' if cabe else ''
    return f'<div class="bz-vuelo {clase}"{da} style="--y:{v["y"]}%;--s:{v["sube"]}%{extra}"><div class="bz-ave" style="width:{v["ancho"]}%">{fr}</div></div>'
cap = lambda k: f"left:{C[k]['left']}%;top:{C[k]['top']}%;width:{C[k]['width']}%"
# la calle sin el charco grande y con el hueco de antes más adelante (VIVA-17, 19 oct; viva-wil/calle_hueco.py): un parche encima del fondo,
# con el desvanecido de abajo ya mezclado; de noche con la luna reflejada en el hueco. Solo si piezas-app.json lo trae.
CALLE = lambda m: (f'<img class="bz-parche" src="stk/{C["calle"][m]}" alt="" style="{cap("calle")}">' if 'calle' in C else '')
DIA_FRENTE = CALLE('dia') + nubes('dia') + f'<img class="bz-frente" src="stk/barrio-frente-dia.webp" alt="" width="{C["frente"]["w"]}" height="{C["frente"]["h"]}">'
NOCHE_FRENTE = (CALLE('noche') + f'<img class="bz-estrellas bz-a bz-arte" src="stk/barrio-estrellas-a.webp" alt="" style="{cap("estrellas-a")}">'
                f'<img class="bz-estrellas bz-b bz-arte" src="stk/barrio-estrellas-b.webp" alt="" style="{cap("estrellas-b")}">'
                + nubes('noche') + f'<img class="bz-frente" src="stk/barrio-frente-noche.webp" alt="" width="{C["frente"]["w"]}" height="{C["frente"]["h"]}">'
                f'<img class="bz-luces" src="stk/barrio-luces-noche.webp" alt="" style="{cap("luces")}">')
DIA_PAJAROS = (''.join(img('bz-pz bz-g-cielo', P[k]['src'], P[k]) for k in P if k.startswith('cable-dia'))
               + img('bz-pz bz-g-techo', P['techo']['src'], P['techo'], cabe=True) + img('bz-pz bz-g-antepecho', P['antepecho']['src'], P['antepecho'], cabe=True)
               + img('bz-pz bz-g-bajo', P['acera']['src'], P['acera'], cabe=True)
               + vuelo('bz-g-cielo', VU['cielo']) + vuelo('bz-g-bajo bz-v-bajo', VU['bajo'], cabe=True))
NOCHE_PAJAROS = ''.join(img('bz-pz bz-g-cielo', P[k]['src'], P[k]) for k in P if k.startswith('cable-noche'))

# el carrito (VIVA-17): solo si piezas-app.json lo trae (con el de antes, la copia sale igual). Va de último en la capa de día, delante de todo;
# de noche no pasa («De noche se ve precioso así como está»). Con reducir movimiento no sale.
if 'carro' in I:
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'viva-wil'))
    from carro_anim import html_css
    # 20 oct: sin labio; al carro se le recorta el labio (clip-path en .bz-espejo) y ahí se ve el fondo mismo, a cualquier alto (LABIO=png: el de antes)
    CARRO_HTML, CARRO_CSS = html_css(I['carro'], '.bz-fin ', 'stk/', recortar=True)
    DIA_PAJAROS += CARRO_HTML
# 1 · las capas, en orden: escena, (estrellas), nubes, frente, (luces), perro, pájaros
R('<img class="bz-fondo" src="stk/barrio-escena-dia.webp" alt="" width="1400" height="1045">',
  '<img class="bz-fondo" src="stk/barrio-escena-dia.webp" alt="" width="1400" height="1045">' + DIA_FRENTE)
R('<img class="bz-perro" src="stk/barrio-perro-dia.png" alt="" width="136" height="111">',
  '<img class="bz-perro" src="stk/barrio-perro-dia.png" alt="" width="136" height="111">' + DIA_PAJAROS)
R('<img class="bz-fondo" src="stk/barrio-escena-noche.webp" alt="" width="1400" height="1045">',
  '<img class="bz-fondo" src="stk/barrio-escena-noche.webp" alt="" width="1400" height="1045">' + NOCHE_FRENTE)
# las luces y las estrellas que pintaba el código (opción C de la pregunta 2) salen: 2A dice que el código no pinta nada
R('<img class="bz-brillo bz-ventanas" src="stk/barrio-ventanas-brillo.png" alt="" width="1400" height="1045"><img class="bz-brillo bz-estrellas bz-a" src="stk/barrio-estrellas-a.png" alt="" width="1400" height="1045"><img class="bz-brillo bz-estrellas bz-b" src="stk/barrio-estrellas-b.png" alt="" width="1400" height="1045">',
  NOCHE_PAJAROS)

# 2 · CSS
import math
# cuadros del aleteo: VU['orden'] dice qué cuadro va en cada paso de VU['cuadro_ms'] (el viejo: 1,2,3,2,1,4,4 a 90 ms, 630 ms la vuelta);
# cada cuadro se ve solo en sus pasos
NP = len(VU['orden']); NC = len(VU['cuadros']); VUELTA = ('%gs' % (NP * VU['cuadro_ms'] / 1000)).lstrip('0')
def fk(k):
    on = [i for i, o in enumerate(VU['orden']) if o == k]
    st = [f"{round(i / NP * 100, 3)}%{{opacity:{1 if i in on else 0}}}" for i in range(NP)]
    return f"@keyframes bzF{k + 1}{{{''.join(st)}100%{{opacity:{1 if NP - 1 in on else 0}}}}}"
# la pasada: solo transform (translate en % de la escena: .bz-vuelo mide lo mismo que la escena), en un arco de seno
pas = VU['pasada_s'] / VU['ciclo_s'] * 100
cam = [f"{round(q * pas, 3)}%{{transform:translate({round(VU['sale'] + q * (VU['llega'] - VU['sale']), 3)}%,calc(var(--y) - var(--s) * {round(math.sin(math.pi * q), 4)}))}}"
       for q in (0, .125, .25, .375, .5, .625, .75, .875, 1)]
U = I['umbral']
CSS = ('/* v7.72 · nubes, yigüirros y luces (tanda única 1A, 2A, 6B, 7A; «Cielo si cabe»). Todo va dentro de la cámara, en % de la escena. Solo se animan transform y opacity. */\n'
  '.bz-frente{left:0;top:0;width:100%;height:auto}\n'
  + ('@media (prefers-reduced-motion:no-preference){.bz-kb.bz-arriba .bz-camara{transform-origin:0 0}} /* bz-arriba: ver PARA-APP §4 */\n' if ARRIBA else '') +
  '.bz-pz{height:auto}\n'
  '.onb-barrio .bz-g-cielo,.onb-barrio .bz-g-techo,.onb-barrio .bz-g-antepecho,.onb-barrio .bz-g-bajo{display:none} /* más fuerte que .bz-capa img */\n'
  '.onb-barrio.bz-cielo .bz-g-cielo,.onb-barrio.bz-techo .bz-g-techo,.onb-barrio.bz-antepecho .bz-g-antepecho,.onb-barrio.bz-techo .bz-g-bajo,.onb-barrio.bz-antepecho .bz-g-bajo{display:block}\n'
  '.onb-barrio .bz-no-cabe{display:none!important} /* un yigüirro que no cabe entero no sale */\n'
  '.bz-fin .bz-nube{animation:bzNube var(--dur) ease-in-out infinite}\n'
  '@keyframes bzNube{0%,100%{transform:translateX(0)}25%{transform:translateX(calc(var(--d) * -1))}75%{transform:translateX(var(--d))}} /* arranca en su sitio: sin salto al entrar */\n'
  '.bz-estrellas.bz-arte{position:absolute;height:auto}\n'
  '.bz-luces{position:absolute;height:auto}\n'
  '.bz-prende:not(.bz-listo) .bz-luces{opacity:0}.bz-prende.bz-listo .bz-luces{animation:bzLuz 1.2s ease-in-out .9s both} /* se encienden cuando la escena ya entra, aunque las capas tarden */\n'
  '@keyframes bzLuz{from{opacity:0}to{opacity:1}}\n'
  '.bz-vuelo{position:absolute;left:0;top:0;width:100%;height:100%;transform:translate(-20%,var(--y))}\n'
  '.bz-ave{position:absolute;left:0;top:0}\n'
  '.bz-vuelo img{position:absolute;top:0;max-width:none;height:auto;opacity:0}\n'
  '.bz-vuelo .bz-f1{opacity:1}\n'
  f'.bz-fin .bz-vuelo{{animation:bzVuela {VU["ciclo_s"]}s linear 1.5s infinite}} /* espera fuera de la escena y entra por la izquierda */\n'
  + ''.join(f'.bz-fin .bz-vuelo .bz-f{k + 1}{{animation:bzF{k + 1} {VUELTA} step-end infinite}}' for k in range(NC)) + '\n'
  + (f'.bz-ave{{aspect-ratio:1}}.bz-fin .bz-ave{{animation:bzOla {VUELTA} ease-in-out infinite}} /* la ráfaga sube un poco y la pausa baja: el ancho manda en el alto */\n'
     f'@keyframes bzOla{{0%,100%{{transform:translateY(0)}}{round(100 * VU["orden"].index(NC - 1) / NP, 3)}%{{transform:translateY(-{VU["ola"]}%)}}}}\n' if VU.get('ola') else '') +
  f"@keyframes bzVuela{{{''.join(cam)}100%{{transform:translate({VU['llega']}%,var(--y))}}}}\n"
  + ''.join(fk(k) + '\n' for k in range(NC)) +
  '@media (prefers-reduced-motion:reduce){.bz-nube,.bz-vuelo,.bz-vuelo img,' + ('.bz-ave,' if VU.get('ola') else '') + '.bz-luces,.bz-estrellas.bz-arte{animation:none!important}.bz-luces{opacity:1!important}'
  '.bz-vuelo{transform:translate(var(--qx),var(--qy))}.bz-v-bajo{display:none!important}.bz-vuelo .bz-f1{opacity:1}}\n')
# la colita (VIVA-17): solo si piezas-app.json la trae (con el de antes, la copia sale igual byte por byte). Va encima del perro y gira
# sobre donde sale del cuerpo; solo transform. Con reducir movimiento, quieta en su sitio.
if 'cola' in I:
    CO = I['cola']
    def cola(m):
        d = CO[m]
        return (f'<img class="bz-pz bz-cola" src="stk/{d["src"]}" alt="" style="left:{d["left"]}%;top:{d["top"]}%;width:{d["width"]}%;'
                f'transform-origin:{d["origen"][0]}% {d["origen"][1]}%">')
    for m, pe in (('dia', '<img class="bz-perro" src="stk/barrio-perro-dia.png" alt="" width="136" height="111">'),
                  ('noche', '<img class="bz-perro bz-n" src="stk/barrio-perro-noche.png" alt="" width="141" height="114">')):
        R(pe, pe + cola(m))
    CSS += ('/* VIVA-17 · la colita: de vez en cuando la levanta un poco y la baja, una vez por vuelta (Wilmer, 17 oct 22:19Z) */\n'
            f'.bz-fin .bz-cola{{animation:bzCola {CO["ciclo_s"]}s ease-in-out {CO["espera_s"]}s infinite}}\n'
            '@keyframes bzCola{' + ''.join(f'{g[0]}%{{transform:rotate({g[1]}deg)}}' for g in CO['giro']) + '}\n'
            '@media (prefers-reduced-motion:reduce){.bz-cola{animation:none!important}}\n')
if 'carro' in I:
    CSS += ('/* VIVA-17 · el carrito que cae en el hueco: lo arma viva-wil/carro_anim.py (fotogramas calculados; solo transform y opacity) */\n'
            + CARRO_CSS + '@media (prefers-reduced-motion:reduce){.bz-carro,.bz-salpica{display:none!important}}\n')
if 'calle' in C:
    CSS += '.bz-parche{height:auto} /* VIVA-17 · la calle con el hueco: encima del fondo, quieta (bz-calle ya es el texto de la Q) */\n'
R('.bz-dia{opacity:0}', CSS + '.bz-dia{opacity:0}')
# la cámara quieta (Wilmer, 19 oct 21:37Z: «es mejor que se deje de mover las casas y lo que se vaya moviendo sea el cielo»): sin la deriva de 70 s
# ni el Ken Burns de 20 s; queda donde reducir movimiento ya la dejaba, al centro, y con el acercamiento de 1,1 si estaba puesto (7A), al centro también.
# Lo que se mueve es el cielo: las nubes (más recorrido, capas.py), los yigüirros, la colita y el carro. CAMARA=mueve deja la de antes.
if os.environ.get('CAMARA', 'quieta') == 'quieta':
    R('.bz-fin .bz-camara{animation:bzDeriva 70s ease-in-out infinite alternate}',
      '.bz-camara{transform:translateX(calc((var(--bz-vis) - var(--bz-ancho))/2))} /* VIVA-17 · la cámara quieta, al centro */')
    R('@media (prefers-reduced-motion:no-preference){.bz-kb .bz-camara{transform-origin:0 100%;transform:scale(1.1)}.bz-kb.bz-fin .bz-camara{animation:bzKB 20s cubic-bezier(.37,0,.63,1) infinite alternate}}',
      '@media (prefers-reduced-motion:no-preference){.bz-kb .bz-camara{transform-origin:0 100%;transform:translateX(calc(var(--bz-kbx) / 2)) scale(1.1)}} /* VIVA-17 · el acercamiento de 7A, quieto y al centro */')
elif os.environ.get('CAMARA') != 'mueve':
    sys.exit('CAMARA tiene que ser quieta o mueve')

# 3 · cuánto cielo se ve: f es la fracción de arriba de la escena que la cámara no muestra (con el acercamiento de 1,1 si está puesto)
mc = -.15 if ROMPER else .01
JS = (f"const BZU={{c:{round(U['cielo'] - mc, 4)},t:{round(U['techo'] - (-.2 if ROMPER else .01), 4)},a:{AMODO if AMODO == 2 else (1 if ARRIBA else 0)}}};"
      " /* v7.72: umbrales del cielo (yigüirros del cable) y del techo, de piezas-app.json, con 1 % de margen; a: bz-arriba puesto o no" + (" (2: también cuando así sale el yigüirro del techo en vez del del antepecho)" if AMODO == 2 else "") + " */\n")
R('let bzOyen=false;', JS + 'let bzOyen=false;')
cabe = ("" if ROMPER else
        "  s.querySelectorAll('[data-t]').forEach(e=>e.classList.toggle('bz-no-cabe',+e.dataset.t<f+.01||+e.dataset.b>fb-.01)); /* cada yigüirro sin cielo sale solo si cabe entero */\n")
R("s.style.setProperty('--bz-kbx',(vis-1.1*C*1400/1045)+'px'); /* Q · 17 · Ken Burns donde no hay para dónde deslizarse */",
  "s.style.setProperty('--bz-kbx',(vis-1.1*C*1400/1045)+'px'); /* Q · 17 · Ken Burns donde no hay para dónde deslizarse */\n"
  "  /* v7.72 · «Cielo si cabe». f: lo de arriba de la escena que no se ve; fb: hasta dónde se ve abajo. Con el acercamiento de 7A (origen abajo) se pierde arriba;\n"
  "     con bz-arriba (origen arriba, solo si así el cielo cabe" + (", o con a:2 si así sale un grupo mejor: cielo antes que techo, techo antes que antepecho" if AMODO == 2 else "") + ") se pierde abajo, en la calle que se funde. */\n"
  "  const zoom=kb&&!matchMedia('(prefers-reduced-motion:reduce)').matches," + ("bzG=x=>x<=BZU.c?0:x<=BZU.t?1:2,cieloArriba=!!BZU.a&&zoom&&bzG((C-E)/(1.1*C))<bzG(1-E/(1.1*C))," if AMODO == 2 else "cieloArriba=!!BZU.a&&zoom&&(C-E)/(1.1*C)<=BZU.c,") + "f=Math.max(0,zoom?(cieloArriba?(C-E)/(1.1*C):1-E/(1.1*C)):(C-E)/C),fb=cieloArriba?1/1.1:1;\n"
  "  s.classList.toggle('bz-arriba',cieloArriba);s.style.setProperty('--bz-f',f.toFixed(4));\n"
  "  s.classList.toggle('bz-cielo',f<=BZU.c);s.classList.toggle('bz-techo',f>BZU.c&&f<=BZU.t);s.classList.toggle('bz-antepecho',f>BZU.c&&f>BZU.t);\n" + cabe.rstrip('\n'))
# 4 · las luces se encienden una vez, al entrar (2A)
R("if(entra){bzYa=true;s.classList.add('bz-entra');", "if(entra){bzYa=true;s.classList.add('bz-entra'" + ("" if ROMPER else ",'bz-prende'") + ");")
open(p, 'w', encoding='utf-8').write(s)
print('listo', len(s), 'ROMPER' if ROMPER else '')
