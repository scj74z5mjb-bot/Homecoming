"""flechita_q51b.py · v7.116, spec 116-Q51 b (6m.9, L32 5c-a): en «Pagos de este mes» (la hoja de las deudas del mes, #payList) la flechita
de cada fila va pegada al final del último renglón del nombre, sin cambiar los saltos de renglón ni el alto de la fila. Usa assert.

Regla 12: la escribió el agente de pruebas, que no escribe el código, desde 116-Q51 b. Reloj fijo (13 nov 2026). De la app se usa lo que ya
existía en la v7.115: el estado en localStorage, shMonth() para abrir la hoja (la abre la fila «Tus deudas» de Tu plata) y el DOM para medir.
Lo que se compara viene de la v7.115 congelada (4aacf93d, app/ sacada con git archive; V115_FLECHA=carpeta para usar otra). En la unión se usa
V115_FLECHA=.runs/v7115-v8/app (o V115), la v7.115 con las capas de la v8, para no medir como regresión los cambios visuales aprobados.

Medida, por fila, con la letra que haya en la máquina (fc-match sans-serif), a 320, 375 y 390 px:
  · renglones del nombre: el texto de cada renglón (cada letra con su Range; se agrupan por la altura de la letra);
  · flechita: el botón .mp-open (44 × 44). dx = borde izquierdo del botón − final de la última letra; dy = centro del botón − centro del
    último renglón. «Pegada» (116-Q51 b: 6 px o menos): |dx| ≤ 6 y |dy| ≤ 6;
  · alto de la fila (.mp-row) y su borde de abajo relativo a la lista.
Casos (SOLO=caso):
  pegada_320, pegada_375, pegada_390   la flechita pegada en TODAS las filas (falla con la v7.115: con dos renglones queda lejos), y hay al
                                       menos una fila con dos renglones exactos (si no, el caso no mide lo que pide el spec).
  igual_320, igual_375, igual_390      los renglones de cada nombre (texto) y el alto de cada fila iguales a la v7.115 (±0.5 px), el botón de
                                       44 × 44, y ninguna flechita sale de la pantalla. Controles: pasan con la v7.115 contra sí misma.
Los nombres son genéricos (sin marcas, P130). Solo Chromium; no comprobado en iPhone ni con la letra de Apple.
Medido el 16 nov (Inter y la letra angosta, FONTCONFIG_FILE=$PWD/letra-angosta.conf): con 40c3cf89 pasan los 6; con 4aacf93d (APPDIR)
fallan los tres pegada_* (con dos o tres renglones dx de 34 a 154 px y dy de −12 a −25) y pasan los igual_*; con 8cb6716c (el primer
arreglo, que acortaba la fila) pasan los pegada_* y fallan los igual_* (los tres con Inter; 320 y 375 con la angosta).
Uso (desde pruebas/):  CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome python v7116/flechita_q51b.py   (APPDIR=copia; SOLO=caso)
"""
import os, shutil, subprocess, sys, tempfile, atexit

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _c116 as C  # noqa: E402

REF = '4aacf93d'
NOMBRES = ['Tarjeta', 'Préstamo del banco', 'Tarjeta de crédito de la tienda grande',   # los largos, de 40 letras o menos (el tope del nombre)
           'Préstamo para el techo de la casa vieja', 'Carro']


def estado():
    ds = [C.deuda(f'd{i}', n, 'card' if i % 2 == 0 else 'loan', 300000 + 100000 * i, 15000 + 1000 * i, 5 + 3 * i, apr=30)
          for i, n in enumerate(NOMBRES)]
    return C.estado(ds, [], budget=200000, salary=1500000)


_REF = {}


def ref():
    if 'p' in _REF:
        return _REF['p']
    p = os.environ.get('V115_FLECHA') or os.environ.get('V115')
    if not p:
        armada = os.path.join(C.RAIZ, '.runs', 'v7115-v8', 'app')
        if os.path.exists(armada):
            p = armada
    if p:
        _REF['p'] = os.path.abspath(p); return _REF['p']
    tmp = tempfile.mkdtemp(prefix='v7116-flecha-')
    try:
        a = subprocess.run(['git', '-C', C.RAIZ, 'archive', REF, 'app'], capture_output=True, check=True).stdout
        subprocess.run(['tar', '-x', '-C', tmp], input=a, check=True)
        _REF['p'] = os.path.join(tmp, 'app')
    except subprocess.CalledProcessError:
        _REF['p'] = os.path.join(C.RAIZ, 'tanda4', 'refs-app', 'a6787f8f', 'app')
    atexit.register(shutil.rmtree, tmp, True)
    return _REF['p']


MEDIR = r"""()=>{const L=document.getElementById('payList');if(!L)return null;const lt=L.getBoundingClientRect().top,out=[];
 for(const row of L.querySelectorAll('.mp-row')){const s=row.querySelector('.mp-n>span'),b=row.querySelector('.mp-open');if(!s||!b)continue;
  const tn=s.firstChild,txt=tn?tn.textContent:'',g=document.createRange(),ch=[];
  for(let i=0;i<txt.length;i++){g.setStart(tn,i);g.setEnd(tn,i+1);const r=[...g.getClientRects()].filter(x=>x.width>0)[0];if(r)ch.push({c:txt[i],top:r.top,bottom:r.bottom,right:r.right});}
  const lines=[];for(const c of ch){let l=lines.find(x=>Math.abs(x.top-c.top)<3);if(!l){l={top:c.top,bottom:c.bottom,t:'',right:c.right};lines.push(l);}l.t+=c.c;l.right=Math.max(l.right,c.right);l.bottom=Math.max(l.bottom,c.bottom);}
  lines.sort((a,b)=>a.top-b.top);const u=lines[lines.length-1],br=b.getBoundingClientRect(),rr=row.getBoundingClientRect();
  out.push({nombre:txt,renglones:lines.map(l=>l.t.trim()),dx:Math.round((br.left-u.right)*10)/10,dy:Math.round(((br.top+br.height/2)-(u.top+u.bottom)/2)*10)/10,
   w:Math.round(br.width*10)/10,h:Math.round(br.height*10)/10,fila_h:Math.round(rr.height*10)/10,fila_abajo:Math.round((rr.bottom-lt)*10)/10,
   der:Math.round(br.right*10)/10,vw:innerWidth});}
 return out}"""


async def medir(b, carpeta, W):
    ctx, pg, errs = await C.abrir(b, estado(), W=W, H=800, carpeta=carpeta, portapapeles=False)
    await pg.evaluate("()=>{closeSheet(true);shMonth()}"); await C.esperar(pg, 800)
    m = await pg.evaluate(MEDIR)
    await ctx.close()
    return m, errs


def pegada(W):
    async def fn(b):
        R = {}
        m, errs = await medir(b, None, W)
        R['filas'] = m
        C.ok(R, 'control_hay_filas', bool(m) and len(m) == len(NOMBRES), m)
        m = m or []
        C.ok(R, 'control_hay_un_nombre_de_dos_renglones', any(len(f['renglones']) == 2 for f in m), [len(f['renglones']) for f in m])
        lejos = [f for f in m if not (abs(f['dx']) <= 6 and abs(f['dy']) <= 6)]
        C.ok(R, 'flechita_pegada_al_ultimo_renglon', not lejos, [{k: f[k] for k in ('nombre', 'renglones', 'dx', 'dy')} for f in lejos])
        R['errores'] = errs
        return R
    return fn


def igual(W):
    async def fn(b):
        R = {}
        m, e1 = await medir(b, None, W)
        r, e2 = await medir(b, ref(), W)
        C.ok(R, 'control_hay_filas', bool(m) and bool(r) and len(m) == len(r) == len(NOMBRES), {'app': len(m or []), 'v7115': len(r or [])})
        dif = []
        for a, v in zip(m or [], r or []):
            d = {}
            if a['renglones'] != v['renglones']:
                d['renglones'] = {'app': a['renglones'], 'v7115': v['renglones']}
            if abs(a['fila_h'] - v['fila_h']) > .5:
                d['fila_h'] = {'app': a['fila_h'], 'v7115': v['fila_h']}
            if abs(a['fila_abajo'] - v['fila_abajo']) > .5:
                d['fila_abajo'] = {'app': a['fila_abajo'], 'v7115': v['fila_abajo']}
            if d:
                dif.append(dict(nombre=a['nombre'], **d))
        C.ok(R, 'control_renglones_y_alto_iguales_a_la_v7115', not dif, dif)
        C.ok(R, 'control_boton_44x44', all(f['w'] == 44 and f['h'] == 44 for f in m or []), [(f['w'], f['h']) for f in m or []])
        C.ok(R, 'control_flechita_dentro_de_la_pantalla', all(f['der'] <= f['vw'] for f in m or []), [(f['der'], f['vw']) for f in m or []])
        R['info'] = {'app': [(f['renglones'], f['fila_h']) for f in m or []], 'v7115': [(f['renglones'], f['fila_h']) for f in r or []]}
        R['errores'] = e1 + e2
        return R
    return fn


CASOS = [(f'pegada_{W}', pegada(W)) for W in (320, 375, 390)] + [(f'igual_{W}', igual(W)) for W in (320, 375, 390)]

if __name__ == '__main__':
    C.correr(CASOS, 'v7116/flechita_q51b.py (spec 116-Q51 b)')
